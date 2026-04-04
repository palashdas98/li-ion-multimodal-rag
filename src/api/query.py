from fastapi import HTTPException
from pydantic import BaseModel
import logging
from src.retrieval.rag_chain import answer_query

logger = logging.getLogger(__name__)

class QueryRequest(BaseModel):
    question: str

def query(req: QueryRequest):
    try:
        answer, sources = answer_query(req.question)
        return {
            "answer": answer,
            "sources": sources
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        error_msg = str(exc)
        if "insufficient_quota" in error_msg or "quota" in error_msg:
            raise HTTPException(status_code=402, detail="OpenAI API quota exceeded. Check your billing.")
        raise HTTPException(status_code=500, detail=f"Internal server error: {error_msg}")