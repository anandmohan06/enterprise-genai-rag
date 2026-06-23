# Enterprise GenAI Platform

## Solution Design Document

**Version:** 1.0  
**Author:** Sinha, Anand Mohan (SAM) 
**Document Type:** Solution Design Document  
**Last Updated:** June 2026  

---

# Table of Contents

- [Enterprise GenAI Platform](#enterprise-genai-platform)
  - [Solution Design Document](#solution-design-document)
- [Table of Contents](#table-of-contents)
- [1. Executive Summary](#1-executive-summary)
- [2. Business Problem](#2-business-problem)
- [3. Solution Objectives](#3-solution-objectives)
  - [3.1 Functional Objectives](#31-functional-objectives)
  - [3.2 Technical Objectives](#32-technical-objectives)
- [4. Solution Overview](#4-solution-overview)
- [5. System Architecture](#5-system-architecture)
  - [5.1 High-Level Architecture](#51-high-level-architecture)

---

# 1. Executive Summary

The Enterprise GenAI Platform is an Agentic Retrieval-Augmented Generation, or RAG, solution that allows users to upload enterprise documents and interact with them using natural language.

The platform supports document ingestion, semantic search, agent orchestration, source citations, API-based access, and a Streamlit-based user interface.

The solution uses FastAPI for backend APIs, Streamlit for the user interface, ChromaDB as the vector database, Sentence Transformers for embeddings, and Gemini 2.5 Flash as the Large Language Model.

---

# 2. Business Problem

Organizations store large amounts of information across PDF files, Excel sheets, CSV files, and text documents. Users often spend significant time searching through these documents manually.

Traditional keyword search may not understand the meaning or intent behind a user’s question. This makes it difficult to retrieve relevant information quickly.

This solution addresses that problem by enabling semantic search and natural language question answering over uploaded enterprise documents.

---

# 3. Solution Objectives

## 3.1 Functional Objectives

- Upload and ingest PDF, Excel, CSV, and text documents.
- Convert document content into searchable chunks.
- Store document chunks in a vector database.
- Retrieve relevant content using semantic search.
- Generate natural language answers using Gemini 2.5 Flash.
- Return source citations with answers.
- Provide REST APIs through FastAPI.
- Provide a web UI using Streamlit.

## 3.2 Technical Objectives

- Implement Retrieval-Augmented Generation.
- Implement an agent-based orchestration layer.
- Use modular Python services.
- Support local execution.
- Support Docker-based deployment.
- Keep API keys outside source code using environment variables.

---

# 4. Solution Overview

The solution has the following major layers:

| Layer            | Purpose                                                       |
| ---------------- | ------------------------------------------------------------- |
| Streamlit UI     | Allows users to upload documents and ask questions            |
| FastAPI Layer    | Exposes REST APIs                                             |
| Agent Layer      | Routes and orchestrates user requests                         |
| RAG Pipeline     | Handles ingestion, chunking, retrieval, and answer generation |
| ChromaDB         | Stores vector embeddings and metadata                         |
| Gemini 2.5 Flash | Generates final answers                                       |

---

# 5. System Architecture

## 5.1 High-Level Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit UI]
    B --> C[FastAPI API Layer]
    C --> D[Agent Orchestrator]
    D --> E[Router Agent]
    D --> F[Retrieval Agent]
    D --> G[Answer Agent]
    F --> H[ChromaDB Vector Store]
    G --> I[Gemini 2.5 Flash]
    H --> G
    G --> J[Answer + Citations]
    J --> C
    C --> B
    B --> A
```
---

# 6. Component Design

This section describes the major components that make up the Enterprise GenAI Platform and their responsibilities.

## 6.1 Streamlit UI

The Streamlit UI provides the primary user interaction layer.

### Responsibilities

- Upload documents
- Trigger document ingestion
- Submit questions
- Display generated answers
- Display source citations
- Allow users to choose between standard RAG and agentic RAG workflows

### Key Technologies

| Component         | Technology       |
| ----------------- | ---------------- |
| UI Framework      | Streamlit        |
| API Communication | Requests         |
| Browser Interface | Streamlit Web UI |

### User Interaction Flow

```text
User
  ↓
Streamlit UI
  ↓
FastAPI API
```

---

## 6.2 FastAPI Layer

FastAPI serves as the backend API layer.

### Responsibilities

- Expose REST APIs
- Validate incoming requests
- Route requests to services
- Return structured JSON responses
- Handle file uploads

### API Endpoints

| Endpoint       | Method | Purpose            |
| -------------- | ------ | ------------------ |
| /api/health    | GET    | Health check       |
| /api/ingest    | POST   | Document ingestion |
| /api/ask       | POST   | Standard RAG query |
| /api/agent/ask | POST   | Agentic RAG query  |

### Request Validation

Pydantic models are used for:

- Request validation
- Response validation
- API documentation generation

---

## 6.3 Agent Layer

The Agent Layer introduces orchestration and decision-making capabilities.

### Agent Components

| Agent              | Responsibility            |
| ------------------ | ------------------------- |
| Router Agent       | Determine user intent     |
| Retrieval Agent    | Retrieve relevant content |
| Answer Agent       | Generate responses        |
| Agent Orchestrator | Coordinate workflow       |

### Benefits

- Separation of responsibilities
- Easier future expansion
- Improved maintainability
- Support for specialized agents

---

## 6.4 RAG Pipeline

The Retrieval-Augmented Generation pipeline performs ingestion and retrieval operations.

### Major Components

```text
ingestion.py
chunking.py
embedding.py
vector_store.py
retrieval.py
llm.py
rag_pipeline.py
```

### Responsibilities

| Component       | Responsibility              |
| --------------- | --------------------------- |
| ingestion.py    | Load document content       |
| chunking.py     | Create document chunks      |
| embedding.py    | Generate embeddings         |
| vector_store.py | Manage ChromaDB collections |
| retrieval.py    | Perform similarity search   |
| llm.py          | Interact with Gemini        |
| rag_pipeline.py | Orchestrate RAG workflow    |

---

## 6.5 ChromaDB Vector Store

ChromaDB serves as the vector database.

### Responsibilities

- Store vector embeddings
- Store chunk metadata
- Support similarity search
- Persist vector collections

### Stored Information

Each chunk stores:

```json
{
  "id": "sample_chunk_1",
  "document": "chunk text",
  "metadata": {
      "source": "sample.pdf",
      "chunk_index": 1
  }
}
```

### Similarity Search

Questions are converted into embeddings and compared against stored vectors using semantic similarity.

---

## 6.6 Gemini 2.5 Flash

Gemini 2.5 Flash is the Large Language Model used for answer generation.

### Responsibilities

- Process prompts
- Generate answers
- Summarize content
- Compare retrieved information
- Produce natural language responses

### Input

```text
Question
+
Retrieved Context
```

### Output

```text
Grounded Answer
```

### Why Gemini

- Fast response times
- Strong reasoning capabilities
- Good context handling
- Cost-effective for experimentation

---

# 7. Agent Workflow

The platform implements an Agentic RAG architecture.

## 7.1 Agent Architecture

```mermaid
flowchart TD

A[User Question]

A --> B[Agent Orchestrator]

B --> C[Router Agent]

C --> D[Retrieval Agent]

D --> E[ChromaDB]

E --> D

D --> F[Answer Agent]

F --> G[Gemini 2.5 Flash]

G --> F

F --> B

B --> H[Answer + Sources]
```

---

## 7.2 Router Agent

### Purpose

Determine how a user request should be processed.

### Supported Intents

| Intent             | Example                  |
| ------------------ | ------------------------ |
| Question Answering | What is the deductible?  |
| Summarization      | Summarize this document  |
| Comparison         | Compare the two policies |

### Future Expansion

Future intent types may include:

- Classification
- Extraction
- Recommendation
- Workflow execution

---

## 7.3 Retrieval Agent

### Responsibilities

- Query ChromaDB
- Retrieve top-k chunks
- Return context
- Return metadata

### Output

```json
{
  "context": "...",
  "sources": [
      {
          "source": "policy.pdf",
          "chunk_index": 4
      }
  ]
}
```

---

## 7.4 Answer Agent

### Responsibilities

- Build prompt
- Send prompt to Gemini
- Receive response
- Return answer

### Example Prompt

```text
Context:
[Retrieved Chunks]

Question:
What is the deductible amount?

Answer using only the context above.
```

---

## 7.5 Agent Orchestrator

### Responsibilities

- Coordinate all agents
- Manage execution flow
- Aggregate results
- Return answer and citations

### Final Output

```json
{
  "answer": "...",
  "sources": [...]
}
```

---

## 7.6 Agent Sequence Diagram

```mermaid
sequenceDiagram

participant User
participant Orchestrator
participant Router
participant Retrieval
participant Chroma
participant Answer
participant Gemini

User->>Orchestrator: Question

Orchestrator->>Router: Classify Intent

Router-->>Orchestrator: Intent

Orchestrator->>Retrieval: Retrieve Context

Retrieval->>Chroma: Similarity Search

Chroma-->>Retrieval: Results

Retrieval-->>Orchestrator: Context + Sources

Orchestrator->>Answer: Generate Answer

Answer->>Gemini: Prompt

Gemini-->>Answer: Response

Answer-->>Orchestrator: Final Answer

Orchestrator-->>User: Answer + Sources
```

---

# 8. Retrieval-Augmented Generation (RAG) Workflow

The RAG workflow provides grounded responses by combining retrieval and generation.

## 8.1 Ingestion Workflow

```mermaid
flowchart TD

A[Document Upload]

A --> B[Loader]

B --> C[Extract Text]

C --> D[Chunking]

D --> E[Embedding Generation]

E --> F[ChromaDB Storage]
```

---

## 8.2 Chunking

### Purpose

Split large documents into smaller pieces.

### Benefits

- Better retrieval accuracy
- Reduced prompt size
- Improved context relevance

### Current Configuration

```python
chunk_size=1000
chunk_overlap=200
```

---

## 8.3 Embedding Generation

Embedding model:

```text
all-MiniLM-L6-v2
```

### Purpose

Convert text into vectors for semantic search.

---

## 8.4 Vector Storage

Embeddings are stored in ChromaDB collections.

Example:

```text
enterprise_knowledge_base
```

---

## 8.5 Retrieval Workflow

```mermaid
flowchart TD

A[Question]

A --> B[Embedding Function]

B --> C[Vector Search]

C --> D[Top K Chunks]

D --> E[Context Construction]

E --> F[Gemini]
```

---

## 8.6 Source Citation Design

Each chunk stores metadata.

Example:

```json
{
  "source": "insurance_policy.pdf",
  "chunk_index": 4
}
```

This enables:

- Explainability
- Traceability
- User trust

---

# 9. API Design

The application exposes REST APIs using FastAPI.

## 9.1 Health Endpoint

### Request

```http
GET /api/health
```

### Response

```json
{
  "status": "ok"
}
```

---

## 9.2 Document Ingestion Endpoint

### Request

```http
POST /api/ingest
```

### Purpose

Upload and ingest documents into ChromaDB.

### Response

```json
{
  "message": "File ingested successfully",
  "file_name": "sample.pdf"
}
```

---

## 9.3 Standard RAG Endpoint

### Request

```http
POST /api/ask
```

### Request Body

```json
{
  "question": "What is the deductible amount?",
  "top_k": 5
}
```

### Response

```json
{
  "answer": "The deductible amount is $500."
}
```

---

## 9.4 Agentic RAG Endpoint

### Request

```http
POST /api/agent/ask
```

### Response

```json
{
  "answer": "The deductible amount is $500.",
  "sources": [
      {
          "source": "insurance_policy.pdf",
          "chunk_index": 4
      }
  ]
}
```

---

# 10. User Interface Design

The Streamlit UI provides an intuitive interface for interacting with the platform.

## 10.1 Main Features

### Document Upload

Users can upload:

- PDF files
- Excel files
- CSV files
- Text files

### Document Ingestion

Users can trigger ingestion from the UI.

### Question Answering

Users can ask natural language questions.

### Source Citation Display

Users can review the origin of answers.

---

## 10.2 User Workflow

```mermaid
flowchart TD

A[Open Streamlit]

A --> B[Upload Document]

B --> C[Ingest Document]

C --> D[Ask Question]

D --> E[Choose Agentic or Standard RAG]

E --> F[Submit Question]

F --> G[View Answer]

G --> H[Review Citations]
```

---

## 10.3 UI Design Goals

### Simplicity

Minimize learning curve.

### Transparency

Show answer sources.

### Explainability

Allow users to verify generated answers.

### Extensibility

Support future features without redesign.

# 11. Data Flow

This section describes how data moves through the Enterprise GenAI Platform.

## 11.1 Document Ingestion Data Flow

The ingestion workflow transforms uploaded documents into searchable vector embeddings.

### Workflow

```text
Document Upload
    ↓
Document Loader
    ↓
Text Extraction
    ↓
Chunking
    ↓
Embedding Generation
    ↓
ChromaDB Storage
```

### Detailed Flow

1. User uploads a document.
2. FastAPI receives the file.
3. Appropriate loader is selected.
4. Text is extracted.
5. Text is split into chunks.
6. Embeddings are generated.
7. Chunks and metadata are stored in ChromaDB.

---

## 11.2 Question Answering Data Flow

The question-answering workflow retrieves relevant content and generates a contextual response.

### Workflow

```text
User Question
    ↓
Agent Orchestrator
    ↓
Retrieval Agent
    ↓
ChromaDB Similarity Search
    ↓
Retrieved Context
    ↓
Answer Agent
    ↓
Gemini 2.5 Flash
    ↓
Answer + Citations
```

---

## 11.3 End-to-End Data Flow Diagram

```mermaid
flowchart TD

A[User]

A --> B[Streamlit UI]

B --> C[FastAPI]

C --> D[Document Ingestion]

D --> E[Chunking]

E --> F[Embedding Generation]

F --> G[ChromaDB]

A --> H[Question]

H --> C

C --> I[Agent Orchestrator]

I --> J[Retrieval Agent]

J --> G

G --> J

J --> K[Answer Agent]

K --> L[Gemini 2.5 Flash]

L --> K

K --> C

C --> B

B --> A
```

---

# 12. Security Considerations

This section describes current security controls and recommended enhancements.

## 12.1 Current Security Controls

### Environment Variables

Secrets are stored outside source code.

Example:

```text
GEMINI_API_KEY=<api_key>
```

### Container Isolation

FastAPI and Streamlit run in separate Docker containers.

### Request Validation

Pydantic models validate request payloads.

### Source Code Separation

Application layers are separated into:

- UI
- API
- Agents
- Services
- Data Layer

---

## 12.2 Security Risks

### Unauthorized Access

Current implementation does not include authentication.

### Prompt Injection

Users may attempt to manipulate prompts.

### Malicious File Uploads

Uploaded files are not currently scanned.

### Data Leakage

Sensitive information could be exposed through prompts.

---

## 12.3 Recommended Security Enhancements

### Authentication

Implement:

- OAuth2
- OpenID Connect
- Enterprise SSO

### Authorization

Implement:

- Role-Based Access Control (RBAC)
- User-level permissions

### Secrets Management

Use:

- Azure Key Vault
- AWS Secrets Manager
- HashiCorp Vault

### Network Security

Use:

- HTTPS
- TLS Encryption
- Private Networking

### Audit Logging

Capture:

- User actions
- Uploaded files
- API activity
- Security events

---

## 12.4 Security Architecture

```mermaid
flowchart TD

A[User]

A --> B[Authentication Layer]

B --> C[FastAPI]

C --> D[Agent Layer]

D --> E[ChromaDB]

D --> F[Gemini]

C --> G[Audit Logs]

C --> H[Secrets Manager]
```

---

# 13. Assumptions

The following assumptions were made during design and implementation.

## 13.1 Business Assumptions

- Users have valid access to uploaded documents.
- Documents are trusted.
- Documents contain useful business information.

---

## 13.2 Technical Assumptions

- Gemini API is available.
- Internet connectivity exists.
- ChromaDB persistence is available.
- Uploaded files contain extractable text.
- The embedding model remains available.

---

## 13.3 Deployment Assumptions

- Docker is available.
- Python 3.12 is available.
- Sufficient local storage exists.
- Users have permissions to run containers.

---

# 14. Limitations

The current implementation contains several limitations.

## 14.1 Functional Limitations

| Limitation        | Description                 |
| ----------------- | --------------------------- |
| No Authentication | Users are not authenticated |
| No Authorization  | No access control           |
| No Chat History   | Conversations are stateless |
| No OCR            | Scanned PDFs may not work   |
| No Feedback Loop  | Users cannot rate answers   |

---

## 14.2 Technical Limitations

| Limitation             | Description                   |
| ---------------------- | ----------------------------- |
| Local ChromaDB         | Vector store runs locally     |
| Single Embedding Model | One embedding model supported |
| Single LLM             | Gemini only                   |
| No Hybrid Search       | Vector search only            |
| Limited Metadata       | Source and chunk index only   |

---

## 14.3 Operational Limitations

| Limitation         | Description                 |
| ------------------ | --------------------------- |
| No Monitoring      | No centralized monitoring   |
| No Alerting        | No operational alerts       |
| No Autoscaling     | Manual scaling only         |
| No Backup Strategy | No automated backup process |

---

# 15. Deployment Architecture

The platform supports local and containerized deployment.

## 15.1 Local Deployment

### Components

- FastAPI
- Streamlit
- ChromaDB
- Gemini API

### Architecture

```text
MacBook
    ├── FastAPI
    ├── Streamlit
    ├── ChromaDB
    └── Gemini API
```

---

## 15.2 Docker Deployment

### Components

- API Container
- UI Container

### Architecture

```mermaid
flowchart TD

A[Docker Compose]

A --> B[FastAPI Container]

A --> C[Streamlit Container]

B --> D[ChromaDB]

B --> E[Gemini API]

C --> B
```

---

## 15.3 Future Cloud Deployment

Future deployment target:

```text
Azure Container Apps
       or
Azure Kubernetes Service
```

Potential architecture:

```text
User
  ↓
API Management
  ↓
Container Apps
  ↓
Agent Layer
  ↓
Vector Store
  ↓
Gemini
```

---

# 16. Docker Implementation

Docker provides environment consistency and deployment portability.

## 16.1 Dockerfile

Purpose:

- Create application image
- Install dependencies
- Package application code

### Build Process

```text
Python Base Image
       ↓
Install Dependencies
       ↓
Copy Application Code
       ↓
Create Image
```

---

## 16.2 Docker Compose

Purpose:

- Run multiple containers
- Manage networking
- Configure startup order

### Services

| Service | Purpose            | Port |
| ------- | ------------------ | ---- |
| api     | FastAPI Backend    | 8000 |
| ui      | Streamlit Frontend | 8501 |

---

## 16.3 Common Commands

### Build Images

```bash
docker compose build
```

### Start Containers

```bash
docker compose up
```

### Start in Background

```bash
docker compose up -d
```

### Stop Containers

```bash
docker compose down
```

### View Logs

```bash
docker compose logs
```

### List Running Containers

```bash
docker ps
```

---

# 17. Design Decisions

### Why ChromaDB?

For this capstone project, ChromaDB was selected because it is lightweight, easy to run locally, and integrates well with Sentence Transformers. While enterprise deployments may use Azure AI Search, Pinecone, or Weaviate, ChromaDB allowed rapid experimentation without requiring cloud infrastructure.

### Why Gemini 2.5 Flash?

Gemini 2.5 Flash was selected due to its response speed and cost effectiveness. The project architecture isolates the LLM layer, allowing future replacement with OpenAI, Claude, or Azure OpenAI.

---

# 18. Future Enhancements

Several enhancements are planned for future versions.

## 18.1 Agent Enhancements

### Citation Agent

Responsibilities:

- Format citations
- Validate sources
- Attach evidence

### Evaluation Agent

Responsibilities:

- Score answers
- Measure quality
- Detect hallucinations

### Feedback Agent

Responsibilities:

- Capture user feedback
- Improve responses

### Comparison Agent

Responsibilities:

- Compare multiple documents
- Identify differences

---

## 18.2 Search Enhancements

Planned improvements:

- Hybrid Search
- Metadata Filtering
- Re-ranking
- Semantic Caching
- Page-Level Citations

---

## 18.3 Platform Enhancements

Planned improvements:

- Authentication
- Authorization
- Chat History
- Conversation Memory
- Multi-User Support

---

## 18.4 Cloud Enhancements

Potential Azure architecture:

```mermaid
flowchart TD

A[User]

A --> B[API Management]

B --> C[Container Apps]

C --> D[Agent Layer]

D --> E[Azure AI Search]

D --> F[Gemini]

C --> G[Application Insights]

C --> H[Key Vault]
```

---

## 18.5 DevOps Enhancements

Planned capabilities:

- GitHub Actions
- CI/CD Pipelines
- Automated Testing
- Security Scanning
- Infrastructure as Code

---

# 19. Conclusion

The Enterprise GenAI Platform demonstrates an enterprise-grade implementation of an Agentic Retrieval-Augmented Generation solution.

The platform combines:

- Document Ingestion
- Semantic Search
- Agent Orchestration
- Vector Databases
- Large Language Models
- Source Citations
- REST APIs
- Streamlit UI
- Docker Deployment

The architecture provides a scalable and extensible foundation for enterprise knowledge discovery and conversational AI solutions.

Future enhancements such as authentication, cloud deployment, advanced agents, hybrid search, monitoring, and CI/CD pipelines can further evolve the platform into a production-ready enterprise solution.