from sqlalchemy import JSON
from typing import Optional, TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

from sqlmodel import (
    SQLModel,
    Field,
    Relationship,
    Column
)

from sqlalchemy.dialects.postgresql import JSONB

if TYPE_CHECKING:
    from models.agent_run import AgentRun


class ToolCall(SQLModel, table=True):
    __tablename__ = "tool_calls"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    agent_run_id: UUID = Field(foreign_key="agent_runs.id", index=True)

    tool_name: str
    server_name: str

    input_payload: dict | None = Field(default=None, sa_column=Column(JSON))
    output_payload: dict | None = Field(default=None, sa_column=Column(JSON))

    status: str

    created_at: datetime = Field(default_factory=datetime.utcnow)



