# this code is responsible for loading PDF files and converting them into a format suitable for vectorization and storage in the ChromaDB vector database. It uses the PyPDF2 library to read the PDF file, extract text from each page, and prepare it for embedding generation.

import pdfplumber
import logging

logger = logging.getLogger(__name__)

def load_pdf(file_path):

    # Load the PDF file and extract text from each page
    # add try-except block to handle errors in case the PDF file is corrupted or cannot be read

    try:
        text = ""

        with pdfplumber.open(file_path) as pdf:
            
            for page in pdf.pages:
                
                page_text = page.extract_text()

                # handle in case the page has no text (e.g., images or scanned pages)
                if page_text:
                    text += page_text + "\n"
        
        if not text.strip():

            raise ValueError(
                "No text extracted from PDF"
            )

        return text
    
    except Exception as e:
        logger.exception(f"Error loading PDF file: {e}")
        return None