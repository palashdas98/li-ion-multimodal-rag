from fastapi import FastAPI, UploadFile
from src.api.health import health_status
from src.api.ingest import ingest
from src.api.query import query, QueryRequest

app = FastAPI(title="Li-ion Multimodal RAG")

@app.get("/health")
def health():
    return health_status()

@app.post("/ingest")
def ingest_pdf(file: UploadFile):
    return ingest(file)

@app.post("/query")
def ask(req: QueryRequest):
    return query(req)