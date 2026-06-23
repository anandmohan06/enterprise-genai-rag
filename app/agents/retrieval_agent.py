# app/agents/retrieval_agent.py

from rag_pipeline import query_vector_store


def retrieve_context_with_sources(question: str, top_k: int = 5):
    results = query_vector_store(question, top_k)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    context = "\n\n".join(documents)

    return {
        "context": context,
        "sources": metadatas
    }