import time
from src.ingestion.pdf_parser import parse_pdf
from src.retrieval.vector_store import store_chunks

def ingest_pdf(file_path: str, filename: str):
    start = time.time()
    chunks = parse_pdf(file_path)

    store_chunks(chunks, filename)

    return {
        "filename": filename,
        "chunks": len(chunks),
        "time_seconds": round(time.time() - start, 2)
    }