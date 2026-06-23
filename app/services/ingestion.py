# ingestion service to handle raw data ingestion and processing for vector database storage. This service will utilize the various loaders to read different file formats, extract content, and prepare it for embedding generation and storage in the ChromaDB vector database.

import os

from app.loaders.csv_loader import load_csv
from app.loaders.excel_loader import load_excel
from app.loaders.pdf_loader import load_pdf
from app.loaders.text_loader import load_txt
import logging 

logger = logging.getLogger(__name__)

def ingest_data(full_file_path):
    
    # Determine the file type based on the file extension
    file_ext = os.path.splitext(full_file_path)[1] 

    # Ingest data based on the file type and return the extracted content
    if file_ext == '.csv':
        return load_csv(full_file_path)
    elif file_ext == '.xlsx' or file_ext == '.xls':
        return load_excel(full_file_path)
    elif file_ext == '.pdf':
        return load_pdf(full_file_path)
    elif file_ext == '.txt':
        return load_txt(full_file_path)
    else:
        logger.error(f"Unsupported file type: {file_ext}")
        return None
