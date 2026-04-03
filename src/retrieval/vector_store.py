import faiss
from langchain.vectorstores import FAISS
from src.ingestion.embedder import get_embedder

VECTORSTORE = None

def store_chunks(chunks, filename):
    global VECTORSTORE

    texts = [c["text"] for c in chunks]
    metadatas = [{
        "source": filename,
        "type": c["type"],
        "page": c["metadata"].get("page_number")
    } for c in chunks]

    embedder = get_embedder()

    if VECTORSTORE is None:
        VECTORSTORE = FAISS.from_texts(texts, embedder, metadatas)
    else:
        VECTORSTORE.add_texts(texts, metadatas)