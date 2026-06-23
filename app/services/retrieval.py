#this function is responsible for retrieving relevant documents from the vector database based on the user's query. It uses the ChromaDB client to perform a similarity search and returns the retrieved documents for further processing by the LLM.

import logging

logger = logging.getLogger(__name__)

def retrieve_documents(collection, query, top_k=5):
    # Perform a similarity search in the ChromaDB collection based on the user's query
    try:
        results = collection.query(
            query_texts=[query],
            n_results=top_k
        )
        return results
    except Exception as e:
        logger.exception(f"Error retrieving documents: {e}")
        raise