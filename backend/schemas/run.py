from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime

class DesignRunResponse(BaseModel):
    id: UUID
    status: str
    current_node: Optional[str] = None
    progress_percentage: int
    error_message: Optional[str] = None
    created_at: datetime