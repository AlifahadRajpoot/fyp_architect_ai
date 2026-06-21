
from sqlalchemy import JSON
from sqlmodel import SQLModel, Field, Relationship, Column
from sqlalchemy.dialects.postgresql import JSONB
from typing import Optional,TYPE_CHECKING
from uuid import UUID, uuid4
from datetime import datetime

if TYPE_CHECKING:
    from models.design_run import DesignRun


class RequirementExtraction(SQLModel, table=True):
    __tablename__ = "requirement_extractions"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_run_id: UUID = Field(foreign_key="design_runs.id", index=True)

    raw_requirements: str

    normalized_requirements: Optional[dict] = Field(default=None, sa_column=Column(JSON))
    extracted_features: Optional[dict] = Field(default=None, sa_column=Column(JSON))
    extracted_entities: Optional[dict] = Field(default=None, sa_column=Column(JSON))

    created_at: datetime = Field(default_factory=datetime.utcnow)


