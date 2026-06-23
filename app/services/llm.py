# app/services/llm.py

from dotenv import load_dotenv
from google import genai
import logging
import os

load_dotenv()

logger = logging.getLogger(__name__)

# create a client for the Google Gemini API using the API key from the environment variables. This client will be used to interact with the Gemini model for generating answers based on the provided context and user questions.
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_answer(question, context):

    prompt = f"""
You are a helpful assistant.

Answer the user's question using only the context provided below.

If the answer cannot be found in the context, say:
"I could not find that information in the provided documents."

Context:
{context}

Question:
{question}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        logger.exception(f"Error generating answer: {e}")
        raise