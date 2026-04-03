from pydantic import BaseModel
from src.retrieval.rag_chain import answer_query

class QueryRequest(BaseModel):
    question: str

def query(req: QueryRequest):
    answer, sources = answer_query(req.question)
    return {
        "answer": answer,
        "sources": sources
    }