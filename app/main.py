from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Enterprise RAG API",
    description="API for document ingestion and RAG-based question answering",
    version="1.0.0"
)

app.include_router(router, prefix="/api")