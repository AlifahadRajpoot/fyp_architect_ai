
from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.design_run import DesignRun

class ScalingReport(SQLModel, table=True):
    __tablename__ = "scaling_reports"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_run_id: UUID = Field(foreign_key="design_runs.id", index=True)

    report_content: str

    created_at: datetime = Field(default_factory=datetime.utcnow)

