
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional,TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

if TYPE_CHECKING:
    from models.user import User
    from models.conversation import Conversation
    from models.design_run import DesignRun

class MentorSession(SQLModel, table=True):
    __tablename__ = "mentor_sessions"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    user_id: UUID = Field(foreign_key="users.id", index=True)
    conversation_id: UUID = Field(foreign_key="conversations.id", index=True)

    design_run_id: UUID | None = Field(default=None, foreign_key="design_runs.id", index=True)

    question: str
    answer: str | None = None

    created_at: datetime = Field(default_factory=datetime.utcnow)


