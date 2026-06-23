#this function Stores/searches vectors in ChromaDB, a vector database that allows for efficient storage and retrieval of high-dimensional vectors. It provides methods to add new vectors to the database and search for similar vectors based on cosine similarity.
    
import chromadb
import logging 

logger = logging.getLogger(__name__)

def open_or_create_vector_store(
        collection_name: str = "enterprise_knowledge_base",
        persist_directory: str = "chroma_db",
        embedding_function=None
    ):
    # Create a ChromaDB client and collection for storing vectors

    try:
        client = chromadb.PersistentClient(path=persist_directory)
        collection = client.get_or_create_collection(name=collection_name, embedding_function=embedding_function)

        logger.info(
            f"Connected to ChromaDB collection: {collection_name}"
        )

        return collection
    except Exception as e:
        logger.exception(f"Error creating vector store: {e}")
        raise