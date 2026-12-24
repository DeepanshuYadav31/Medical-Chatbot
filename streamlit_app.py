
import os
import uuid
from pathlib import Path
import logging
import streamlit as st
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.chains import create_retrieval_chain, create_history_aware_retriever
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from langchain_chroma import Chroma
from langchain_groq import ChatGroq

from src.helper import (
    download_embeddings,
    load_pdf_files,
    filter_to_minimal_docs,
    text_split
)
from src.prompt import system_prompt



# 1. Page Configuration

st.set_page_config(
    page_title="Medical Chatbot",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 Medical Chatbot")
st.caption("Ask questions about medical information from the knowledge base.")

st.info(
    "This chatbot provides educational information only. "
    "It is not a substitute for professional medical advice."
)

 
# 2. Load Environment Variables

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("GROQ_API_KEY is missing. Please configure your environment.")
    st.stop()



# 3. Initialize RAG Pipeline

@st.cache_resource
def load_rag_pipeline():

    BASE_DIR = Path(__file__).resolve().parent
    DB_PATH = BASE_DIR / "chroma_db"
    DATA_PATH = BASE_DIR / "data"

    embeddings = download_embeddings()

    vector_store = Chroma(
        collection_name="medical_documents",
        embedding_function=embeddings,
        persist_directory=str(DB_PATH)
    )

    if vector_store._collection.count() == 0:
        print("ChromaDB is empty. Processing PDF files...")

        extracted_data = load_pdf_files(str(DATA_PATH))

        if not extracted_data:
            raise RuntimeError("No PDF documents found in the data folder.")

        filter_data = filter_to_minimal_docs(extracted_data)
        text_chunks = text_split(filter_data)

        if not text_chunks:
            raise RuntimeError("No text chunks were generated from the PDF.")

        batch_size = 500

        for i in range(0, len(text_chunks), batch_size):
            batch = text_chunks[i:i + batch_size]

            vector_store.add_documents(documents=batch)

            print(
                f"Added {min(i + batch_size, len(text_chunks))}"
                f" / {len(text_chunks)} chunks"
            )

        print("Documents successfully added to ChromaDB!")

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3}
    )

    # Load Groq LLM
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=groq_api_key,
        temperature=0.3,
        max_tokens=500
    )

    # History-aware retriever prompt
    contextualize_q_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Given the conversation history and the latest "
                "user question, rewrite the latest question as a "
                "standalone question that can be understood "
                "without the conversation history. "
                "Do not answer the question."
            ),
            MessagesPlaceholder("chat_history"),
            ("human", "{input}")
        ]
    )

    history_aware_retriever = create_history_aware_retriever(
        llm,
        retriever,
        contextualize_q_prompt
    )

    # Question-answer prompt
    qa_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            MessagesPlaceholder("chat_history"),
            ("human", "{input}")
        ]
    )

    question_answer_chain = create_stuff_documents_chain(
        llm,
        qa_prompt
    )

    # Complete RAG chain
    rag_chain = create_retrieval_chain(
        history_aware_retriever,
        question_answer_chain
    )

    # Conversation memory
    store = {}

    def get_session_history(session_id: str):

        if session_id not in store:
            store[session_id] = InMemoryChatMessageHistory()

        return store[session_id]

    rag_chain_with_memory = RunnableWithMessageHistory(
        rag_chain,
        get_session_history,
        input_messages_key="input",
        history_messages_key="chat_history",
        output_messages_key="answer"
    )

    return rag_chain_with_memory, store


# 4. Initialize Session State

if "chat_session_id" not in st.session_state:
    st.session_state.chat_session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# 5. Clear Chat

if st.button("🗑️ Clear Chat"):

    if "rag_store" in st.session_state:
        st.session_state.rag_store.pop(
            st.session_state.chat_session_id,
            None
        )

    st.session_state.chat_session_id = str(uuid.uuid4())
    st.session_state.messages = []

    st.rerun()


# 6. Load Chatbot

try:

    with st.spinner("Loading medical chatbot..."):
        rag_chain_with_memory, store = load_rag_pipeline()

    # Keep reference to the shared conversation store
    st.session_state.rag_store = store

except Exception:
    logging.exception("Error while initializing the chatbot")
    st.error(
        "Unable to initialize the chatbot. "
        "Please check the application logs for details."
    )
    st.stop()


# 7. Display Chat History

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# 8. User Chat Input

user_input = st.chat_input("Ask your medical question...")

if user_input:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate chatbot response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = rag_chain_with_memory.invoke(
                    {"input": user_input},
                    config={
                        "configurable": {
                            "session_id": st.session_state.chat_session_id
                        }
                    }
                )

                answer = response["answer"]

            except Exception:

                answer = (
                    "Sorry, something went wrong while generating "
                    "your response. Please try again."
                )

            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
