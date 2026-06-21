from sqlalchemy import JSON
from typing import Any
from typing import Dict
from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy.dialects.postgresql import JSONB
from typing import Optional, List, TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

if TYPE_CHECKING:
    from models.design_run import DesignRun
    from models.user import User
    from models.conversation import Conversation


class DesignRequest(SQLModel, table=True):
    __tablename__ = "design_requests"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    conversation_id: UUID = Field(foreign_key="conversations.id", index=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)

    prompt: str
    normalized_prompt: Optional[str] = None

    request_type: str
    refine_section: Optional[str] = None

    options: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))

    created_at: datetime = Field(default_factory=datetime.utcnow)


