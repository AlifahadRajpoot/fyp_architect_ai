
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List,TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import EmailStr

if TYPE_CHECKING:
    from models.conversation import Conversation
    from models.design_request import DesignRequest
    from models.mentor_session import MentorSession
    from models.export import Export


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    email: str = Field(unique=True, index=True)
    username: str = Field(unique=True, index=True)

    hashed_password: str

    bio: str | None = None

    is_active: bool = True
    is_deleted: bool = False

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_login_at: datetime | None = None



