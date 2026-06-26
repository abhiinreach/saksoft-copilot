import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

CHROMA_DB_DIR = "chroma_db"

def get_chroma_db():
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return Chroma(persist_directory=CHROMA_DB_DIR, embedding_function=embeddings)

def get_all_indexed_files():
    """Queries ChromaDB metadata to find a unique list of all loaded system files."""
    db = get_chroma_db()
    # Pull collection records raw content dictionaries
    data = db.get(include=["metadatas"])
    if not data or not data["metadatas"]:
        return []
    
    unique_sources = set()
    for meta in data["metadatas"]:
        if "source" in meta:
            unique_sources.add(meta["source"])
    return sorted(list(unique_sources))

def purge_single_file_vectors(file_path):
    """Deletes all vector chunks linked to a targeted source path."""
    db = get_chroma_db()
    records = db.get(where={"source": file_path})
    if records and len(records["ids"]) > 0:
        db.delete(ids=records["ids"])
        return True, len(records["ids"])
    return False, 0