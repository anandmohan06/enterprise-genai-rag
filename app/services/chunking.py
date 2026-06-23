# code for chunking text data into smaller pieces to optimize embedding generation and improve the performance of the ChromaDB vector database. It uses the NLTK library to split text into sentences and then groups those sentences into chunks of a specified size.

from langchain_text_splitters import RecursiveCharacterTextSplitter
import logging

logger = logging.getLogger(__name__)

def create_chunks(text, chunk_size=1000, chunk_overlap=200):

    # Use RecursiveCharacterTextSplitter to split the text into chunks
    try:
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        chunks = text_splitter.split_text(text)
        return chunks
    except Exception as e:
        logger.exception(f"Error during text chunking: {e}")
        return None