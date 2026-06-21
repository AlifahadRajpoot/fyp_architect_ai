from typing import Optional, List, TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from models.design_run import DesignRun
    from models.agent_definition import AgentDefinition
    from models.tool_call import ToolCall



class AgentRun(SQLModel, table=True):
    __tablename__ = "agent_runs"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_run_id: UUID = Field(foreign_key="design_runs.id", index=True)
    agent_definition_id: UUID = Field(foreign_key="agent_definitions.id", index=True)

    status: str

    started_at: datetime | None = None
    completed_at: datetime | None = None

    error_message: str | None = None

