from chromadb.utils import embedding_functions
import logging

logger = logging.getLogger(__name__)

def create_embedding_function():
    try:
        return embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
    except Exception as e:
        logger.exception(f"Error creating embedding function: {e}")
        raise