import requests
import streamlit as st

API_BASE_URL = "http://api:8000/api"

st.set_page_config(
    page_title="Enterprise RAG Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("Enterprise RAG Assistant")

st.sidebar.header("Document Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload a document",
    type=["pdf", "txt", "csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    if st.sidebar.button("Ingest Document"):
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }

        response = requests.post(
            f"{API_BASE_URL}/ingest",
            files=files
        )

        if response.status_code == 200:
            st.sidebar.success("Document ingested successfully")
            st.sidebar.json(response.json())
        else:
            st.sidebar.error("Ingestion failed")
            st.sidebar.write(response.text)


st.header("Ask a Question")

question = st.text_input(
    "Enter your question"
)

top_k = st.slider(
    "Number of chunks to retrieve",
    min_value=1,
    max_value=10,
    value=5
)

use_agent = st.checkbox(
    "Use agentic RAG",
    value=True
)

if st.button("Ask"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        endpoint = "/agent/ask" if use_agent else "/ask"

        payload = {
            "question": question,
            "top_k": top_k
        }

        response = requests.post(
            f"{API_BASE_URL}{endpoint}",
            json=payload
        )

        if response.status_code == 200:
            data = response.json()

            st.subheader("Answer")
            st.write(data.get("answer"))

            if "sources" in data:
                st.subheader("Sources")
                st.json(data.get("sources"))

        else:
            st.error("Question failed")
            st.write(response.text)