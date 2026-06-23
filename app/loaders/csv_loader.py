# this code is responsible for loading CSV files and converting them into a format suitable for vectorization and storage in the ChromaDB vector database. It uses pandas to read the CSV file, processes the data, and prepares it for embedding generation.

import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_csv(file_path):

    # Load the CSV file into a pandas DataFrame
    try:
        df = pd.read_csv(file_path)

        text = df.to_string(index=False)  
        return text
    
    except Exception as e:
        logger.error(f"Error loading CSV file: {e}")
        return None
