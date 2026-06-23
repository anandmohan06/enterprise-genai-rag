# this code is responsible for loading txt files and converting them into a format suitable for vectorization and storage in the ChromaDB vector database. It reads the text file, extracts the content, and prepares it for embedding generation.

import logging

logger = logging.getLogger(__name__)

def load_txt(file_path):

    # Load the text file and extract its content
    # try-except block to handle errors in case the text file is not found or cannot be read

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        return text
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        return None
    except UnicodeDecodeError as e:
        logger.error(f"Unicode decode error: {e}")
        return None
    except PermissionError as e:
        logger.error(f"Permission denied while loading the text file: {e}")
        return None