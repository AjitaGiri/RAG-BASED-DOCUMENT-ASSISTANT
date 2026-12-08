
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    conversation_id: str = Field(min_length=1)
    message: str = Field(min_length=1)
    document_id: str | None = None


class ChatResponse(BaseModel):
    conversation_id: str
    answer: str
