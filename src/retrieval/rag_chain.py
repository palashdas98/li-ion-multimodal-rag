from src.models.llm import get_llm
import logging
import src.retrieval.vector_store as vector_store

logger = logging.getLogger(__name__)

def answer_query(question: str):
    vector_store.load_vector_store()
    
    if vector_store.VECTORSTORE is None:
        raise ValueError("No documents have been ingested yet. Upload a PDF via /ingest before querying.")
    
    retriever = vector_store.VECTORSTORE.as_retriever(search_kwargs={"k": 5})
    docs = retriever.get_relevant_documents(question)

    if not docs:
        raise ValueError("No relevant documents were found for that query. Try ingesting more PDF content.")

    context = "\n\n".join([d.page_content for d in docs])

    prompt = (
        "You are a Li-ion battery engineering assistant.\n\n"
        "Answer ONLY from the context below and cite page numbers and chunk types.\n\n"
        f"Context:\n{context}\n\nQuestion:\n{question}"
    )

    llm = get_llm()
    answer = llm.invoke(prompt).content

    sources = [
        {
            "page": d.metadata.get("page"),
            "type": d.metadata.get("type")
        }
        for d in docs
    ]

    return answer, sources