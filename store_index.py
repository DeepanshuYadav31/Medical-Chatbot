
from pathlib import Path

from src.helper import load_pdf_files, filter_to_minimal_docs, text_split, download_embeddings

from langchain_chroma import Chroma

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data"
DB_PATH = BASE_DIR / "chroma_db"

# Load embedding model
embeddings = download_embeddings()

# Connect to ChromaDB
vector_store = Chroma(
    collection_name="medical_documents",
    embedding_function=embeddings,
    persist_directory=str(DB_PATH)
)

# Insert documents only if the collection is empty
if vector_store._collection.count() == 0:

    print("ChromaDB is empty. Processing PDF files...")

    extracted_data = load_pdf_files(str(DATA_PATH))
    filter_data = filter_to_minimal_docs(extracted_data)
    text_chunks = text_split(filter_data)

    vector_store.add_documents(documents=text_chunks)

    print("Documents successfully added to ChromaDB!")

else:
    print("Existing ChromaDB found. Skipping document insertion.")
