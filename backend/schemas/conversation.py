from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional, List

class ConversationCreate(BaseModel):
    title: str

class ConversationUpdate(BaseModel):
    title: str

class ConversationResponse(BaseModel):
    id: UUID
    title: str
    thread_id: UUID
    created_at: datetime

class ConversationListItem(BaseModel):
    id: UUID
    title: str
    created_at: datetime
    updated_at: datetime
    message_count: int
    last_message_preview: Optional[str] = None

class ConversationListResponse(BaseModel):
    items: List[ConversationListItem]
    total: int
    limit: int
    offset: int