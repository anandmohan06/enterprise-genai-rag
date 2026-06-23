import logging

from rag_pipeline import ingest_file_to_vector_store, ask_question

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

if __name__ == "__main__":

    file_path = "sample_docs/sample.txt"

    ingest_file_to_vector_store(file_path)

    answer = ask_question(
        "WWhere does John live?"
    )

    print("\nAnswer:")
    print(answer)