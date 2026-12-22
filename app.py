from flask import Flask, render_template, request, session, jsonify
import uuid
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.chains import create_retrieval_chain, create_history_aware_retriever
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

from src.helper import download_embeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from src.prompt import system_prompt
import os
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from pathlib import Path

app = Flask(__name__)

# Project directory
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "chroma_db"

# Load environment variables
load_dotenv()

app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise ValueError("FLASK_SECRET_KEY is missing")

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY is missing")


# =====================================
# 1. Load Embeddings
# =====================================

embeddings = download_embeddings()


# =====================================
# 2. Connect ChromaDB
# =====================================

vector_store = Chroma(
    collection_name="medical_documents",
    embedding_function=embeddings,
    persist_directory=str(DB_PATH)
)

if vector_store._collection.count() == 0:
    raise RuntimeError(
        "ChromaDB is empty. Please build the vector database first."
    )

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)


# =====================================
# 3. Load Groq LLM
# =====================================

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=groq_api_key,
    temperature=0.3,
    max_tokens=500
)


# =====================================
# 4. Create History-Aware Retriever
# =====================================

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


# =====================================
# 5. Create Question Answer Chain
# =====================================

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


# =====================================
# 6. Create RAG Chain
# =====================================

rag_chain = create_retrieval_chain(
    history_aware_retriever,
    question_answer_chain
)


# =====================================
# 7. Conversation Memory
# =====================================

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


# =====================================
# 8. Flask Routes
# =====================================

@app.route("/")
def index():

    # Create a unique session ID for each browser session
    if "chat_session_id" not in session:
        session["chat_session_id"] = str(uuid.uuid4())

    return render_template("chat.html")


@app.route("/get", methods=["POST"])
def chat():

    try:

        msg = request.form.get("msg", "").strip()

        if not msg:
            return "Please enter a question.", 400

        # Ensure session ID exists
        if "chat_session_id" not in session:
            session["chat_session_id"] = str(uuid.uuid4())

        chat_session_id = session["chat_session_id"]

        print("User:", msg)

        # Invoke RAG chain with conversation memory
        response = rag_chain_with_memory.invoke(
            {"input": msg},
            config={
                "configurable": {
                    "session_id": chat_session_id
                }
            }
        )

        answer = response["answer"]

        print("Response:", answer)

        return answer

    except Exception:

        app.logger.exception("Error while generating response")

        return "Sorry, something went wrong. Please try again.", 500

@app.route("/clear", methods=["POST"])
def clear_chat():

    try:
        # Get the current conversation ID
        old_session_id = session.get("chat_session_id")

        # Delete previous conversation memory
        if old_session_id:
            store.pop(old_session_id, None)

        # Generate a new conversation ID
        session["chat_session_id"] = str(uuid.uuid4())

        return jsonify({
            "success": True,
            "message": "Chat cleared successfully."
        })

    except Exception:
        app.logger.exception("Error while clearing chat")

        return jsonify({
            "success": False,
            "message": "Unable to clear chat."
        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8080,
        debug=True
    )
