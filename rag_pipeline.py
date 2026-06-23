import logging
import os
from app.services.ingestion import ingest_data
from app.services.chunking import create_chunks
from app.services.embedding import create_embedding_function
from app.services.vector_store import open_or_create_vector_store
from app.services.retrieval import retrieve_documents
from app.services.llm import generate_answer

logger = logging.getLogger(__name__)


def ingest_file_to_vector_store(file_path):
    # 1. Load file content by calling the ingestion service and passing the file path to it. The ingestion service will determine the file type and use the appropriate loader to extract content from the file.
    content = ingest_data(file_path)

    if not content:
        raise ValueError("No content extracted from file")

    # 2. Create chunks based on the content extracted from the file. The chunking service will split the content into smaller, manageable pieces for embedding generation and storage in the vector database.
    chunks = create_chunks(content)

    if not chunks:
        raise ValueError("No chunks created from content")

    # 3. Create embedding function. This function will be used to generate embeddings for the chunks of text, which will then be stored in the ChromaDB vector database.
    embedding_function = create_embedding_function()

    # 4. Create/connect to Chroma collection. This collection will be used to store the embeddings of the chunks, allowing for efficient retrieval of similar documents based on vector similarity.
    collection = open_or_create_vector_store(
        embedding_function=embedding_function
    )

    # 5. Store chunks in Chroma. The chunks of text, along with their corresponding metadata, will be added to the ChromaDB collection for future retrieval and similarity searches.
    ids = [
        f"{os.path.basename(file_path)}_chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "source": file_path,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        metadatas=metadatas
    )

    logger.info(f"Stored {len(chunks)} chunks in vector store")

    return collection

# this function queries the vector store for relevant documents based on the user's query. It retrieves the top_k most similar documents from the ChromaDB collection using the same embedding function that was used during ingestion. The results are then returned for further processing or answer generation.
def query_vector_store(query, top_k=5):
    
    # Same embedding function must be used while querying
    embedding_function = create_embedding_function()

    collection = open_or_create_vector_store(
        embedding_function=embedding_function
    )

    results = retrieve_documents(
        collection=collection,
        query=query,
        top_k=top_k
    )

    return results

# this function is responsible for handling the user's query, retrieving relevant documents from the vector store, and generating an answer using the LLM. It first queries the vector store to get the top_k relevant documents, then combines their content to create a context for the LLM to generate an answer based on the user's question.
def ask_question(query, top_k=5):

    results = query_vector_store(query, top_k)

    documents = results["documents"][0]

    metadata = results["metadatas"][0]

    context = "\n\n".join(documents)

    answer = generate_answer(
        question=query,
        context=context
    )

    return {
        "answer": answer,
        "sources": metadata
    }