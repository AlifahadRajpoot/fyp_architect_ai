from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional


class MentorQuestionRequest(BaseModel):
    run_id: UUID
    thread_id: UUID
    question: str


class MentorResponse(BaseModel):
    id: UUID
    question: str
    answer: Optional[str] = None
    created_at: Optional[datetime] = None