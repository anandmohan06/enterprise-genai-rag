from pydantic import BaseModel


class QuestionRequest(BaseModel):
    question: str
    top_k: int = 5


class SourceMetadata(BaseModel):
    source: str
    chunk_index: int


class QuestionResponse(BaseModel):
    answer: str
    sources: list[SourceMetadata]


class IngestResponse(BaseModel):
    message: str
    file_name: str