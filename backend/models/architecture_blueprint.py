from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime


class ArchitectureBlueprint(SQLModel, table=True):
    __tablename__ = "architecture_blueprints"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    design_run_id: UUID = Field(foreign_key="design_runs.id")

    title: str
    architecture_content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)