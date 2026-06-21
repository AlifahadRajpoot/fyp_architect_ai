from typing import Optional, Dict, Any, TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

from sqlmodel import (
    SQLModel,
    Field,
    Relationship
)

from sqlalchemy import Column
from sqlalchemy import JSON

if TYPE_CHECKING:
    from models.conversation import Conversation


class Message(SQLModel, table=True):
    __tablename__ = "messages"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    conversation_id: UUID = Field(foreign_key="conversations.id")

    role: str
    content: str

    design_run_id: UUID | None = Field(default=None, foreign_key="design_runs.id")

    message_metadata: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))

    created_at: datetime = Field(default_factory=datetime.utcnow)



