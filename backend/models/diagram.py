
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional,TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

if TYPE_CHECKING:
    from models.design_run import DesignRun

class Diagram(SQLModel, table=True):
    __tablename__ = "diagrams"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_run_id: UUID = Field(foreign_key="design_runs.id", index=True)

    diagram_type: str
    mermaid_content: str
    image_url: str | None = None

    created_at: datetime = Field(default_factory=datetime.utcnow)


