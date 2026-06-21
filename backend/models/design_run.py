
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

if TYPE_CHECKING:
    from models.design_request import DesignRequest
    from models.conversation import Conversation
    from models.export import Export
    from models.agent_run import AgentRun
    from models.mentor_session import MentorSession
    from models.scaling_report import ScalingReport
    from models.diagram import Diagram
    from models.api_spec import APISpec
    from models.database_schema import DatabaseSchema
    from models.architecture_blueprint import ArchitectureBlueprint
    from models.requirement_extraction import RequirementExtraction


class DesignRun(SQLModel, table=True):
    __tablename__ = "design_runs"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_request_id: UUID = Field(foreign_key="design_requests.id", index=True)
    conversation_id: UUID = Field(foreign_key="conversations.id", index=True)

    thread_id: UUID = Field(default_factory=uuid4, index=True)

    status: str
    current_node: str | None = None
    progress_percentage: int = 0

    error_message: str | None = None

    started_at: datetime | None = None
    completed_at: datetime | None = None



