import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException

from rag_pipeline import ingest_file_to_vector_store, ask_question
from app.models.schemas import QuestionRequest, QuestionResponse, IngestResponse

from app.agents.agent_orchestrator import run_agent

router = APIRouter()

UPLOAD_DIR = "uploaded_docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.post("/ingest", response_model=IngestResponse)
async def ingest_file(file: UploadFile = File(...)):
    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        ingest_file_to_vector_store(file_path)

        return {
            "message": "File ingested successfully",
            "file_name": file.filename
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ask", response_model=QuestionResponse)
def ask(request: QuestionRequest):
    try:
        response = ask_question(
            query=request.question,
            top_k=request.top_k
        )

        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@router.post("/agent/ask", response_model=QuestionResponse)
def agent_ask(request: QuestionRequest):
    return run_agent(
        user_input=request.question,
        top_k=request.top_k

    )