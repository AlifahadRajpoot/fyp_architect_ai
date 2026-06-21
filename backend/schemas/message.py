from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional, List

class MessageResponse(BaseModel):
    id: UUID
    role: str
    content: str
    design_run_id: Optional[UUID] = None
    created_at: datetime

class MessageListResponse(BaseModel):
    items: List[MessageResponse]
    has_more: bool