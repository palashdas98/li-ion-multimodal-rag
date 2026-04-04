import os
import logging
from langchain_community.vectorstores import FAISS
from src.ingestion.embedder import get_embedder

logger = logging.getLogger(__name__)
VECTORSTORE = None
VECTORSTORE_DIR = "vector_store"
VECTORSTORE_INDEX_NAME = "index"
_LOADED = False

def load_vector_store():
    global VECTORSTORE, _LOADED
    if _LOADED or VECTORSTORE is not None:
        return
    _LOADED = True
    
    if not os.path.exists(VECTORSTORE_DIR):
        return
    try:
        embedder = get_embedder()
        VECTORSTORE = FAISS.load_local(
            VECTORSTORE_DIR,
            embedder,
            index_name=VECTORSTORE_INDEX_NAME,
            allow_dangerous_deserialization=True,
        )
        logger.info("Loaded persisted vector store")
    except Exception as exc:
        logger.warning(f"Failed to load persisted vector store: {exc}")
        VECTORSTORE = None

def save_vector_store():
    if VECTORSTORE is None:
        return
    os.makedirs(VECTORSTORE_DIR, exist_ok=True)
    VECTORSTORE.save_local(VECTORSTORE_DIR, index_name=VECTORSTORE_INDEX_NAME)
    logger.info("Persisted vector store to disk")

def store_chunks(chunks, filename):
    global VECTORSTORE
    # Lazy load on first use
    load_vector_store()
    
    if not chunks:
        raise ValueError("No text chunks to store")
    
    texts = []
    metadatas = []
    for c in chunks:
        text = c.get("text", "") or ""
        if text.strip():
            texts.append(text)
            metadatas.append({
                "source": filename,
                "type": c.get("type"),
                "page": c.get("metadata", {}).get("page_number")
            })
    
    if not texts:
        raise ValueError("No valid text chunks found")
    
    embedder = get_embedder()
    
    if VECTORSTORE is None:
        VECTORSTORE = FAISS.from_texts(texts, embedder, metadatas)
    else:
        VECTORSTORE.add_texts(texts, metadatas)
    
    save_vector_store()