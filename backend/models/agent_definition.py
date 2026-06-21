from typing import List, TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime
from sqlmodel import SQLModel, Field

if TYPE_CHECKING:
    from models.agent_run import AgentRun


class AgentDefinition(SQLModel, table=True):
    __tablename__ = "agent_definitions"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    name: str = Field(unique=True, index=True)
    description: str
    system_prompt: str
    llm_model: str

    is_active: bool = True

    created_at: datetime = Field(default_factory=datetime.utcnow)


