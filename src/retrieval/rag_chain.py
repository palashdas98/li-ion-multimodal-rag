from src.models.llm import get_llm
from src.retrieval.vectorstore import VECTORSTORE

def answer_query(question: str):
    retriever = VECTORSTORE.as_retriever(search_kwargs={"k": 5})
    docs = retriever.get_relevant_documents(question)

    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
You are a Li-ion battery engineering assistant.

Answer ONLY from the context below.
Cite page numbers and chunk types.

Context:
{context}

Question:
{question}
"""

    llm = get_llm()
    answer = llm.invoke(prompt).content

    sources = [
        {
            "page": d.metadata.get("page"),
            "type": d.metadata.get("type")
        } for d in docs
    ]

    return answer, sources