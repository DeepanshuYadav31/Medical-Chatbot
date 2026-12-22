from src.helper import load_pdf_files, filter_to_minimal_docs, text_split, download_embeddings
import chromadb
from langchain_chroma import Chroma

extracted_data = load_pdf_files("/Users/deepanshu10/Desktop/Medical-Chatbot/data")
filter_data = filter_to_minimal_docs(extracted_data)
text_chunks=text_split(filter_data)

embeddings = download_embeddings()


# Chromadb
client = chromadb.PersistentClient(
    path = "./chroma_db"
)
collection = client.get_or_create_collection(
    name="medical_documents"
)

vector_store = Chroma.from_documents(
    documents=text_chunks,
    embedding=embeddings,
    collection_name="medical_documents",
    persist_directory="./chroma_db"
)