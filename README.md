# Enterprise GenAI Platform

## Overview

Enterprise GenAI Platform is an Agentic Retrieval-Augmented Generation (RAG) application that enables users to upload enterprise documents and interact with them using natural language.

The platform supports ingestion of PDF, Excel, CSV, and Text documents, converts them into vector embeddings, stores them in ChromaDB, and uses Google's Gemini 2.5 Flash model to generate contextual responses based on retrieved document content.

The solution is built using FastAPI, Streamlit, ChromaDB, Sentence Transformers, Gemini, Docker, and an Agent-Oriented Architecture.

---

## Key Features

### Document Ingestion

Supports multiple file formats:

- PDF
- Excel
- CSV
- Text

### Retrieval-Augmented Generation (RAG)

- Semantic Search
- Context Retrieval
- Context-Aware Response Generation

### Agent-Based Architecture

- Router Agent
- Retrieval Agent
- Answer Agent
- Agent Orchestrator

### Explainable AI

- Source Citations
- Chunk Metadata
- Retrieval Transparency

### API Layer

- FastAPI REST Endpoints
- OpenAPI / Swagger Support

### User Interface

- Streamlit Web Application
- File Upload
- Question Answering
- Citation Display

### Deployment

- Docker
- Docker Compose

---

## Solution Architecture

```text
User
  ↓
Streamlit UI
  ↓
FastAPI API Layer
  ↓
Agent Orchestrator
  ↓
Retrieval Agent
  ↓
ChromaDB
  ↓
Answer Agent
  ↓
Gemini 2.5 Flash
  ↓
Answer + Citations
```

---

## Technology Stack

| Layer                | Technology         |
| -------------------- | ------------------ |
| Frontend             | Streamlit          |
| API Layer            | FastAPI            |
| Agent Framework      | Custom Agent Layer |
| Vector Database      | ChromaDB           |
| Embedding Model      | all-MiniLM-L6-v2   |
| LLM                  | Gemini 2.5 Flash   |
| Containerization     | Docker             |
| Orchestration        | Docker Compose     |
| Programming Language | Python 3.12        |

---

## Repository Structure

```text
enterprise-genai-capstone/

├── app/
│   ├── agents/
│   ├── api/
│   ├── loaders/
│   ├── models/
│   └── services/
│
├── ui/
│   └── streamlit_app.py
│
├── docs/
│   └── Enterprise_GenAI_Solution_Design.md
│
├── rag_pipeline.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```