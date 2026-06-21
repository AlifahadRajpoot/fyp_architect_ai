from sqlmodel import SQLModel, Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.design_run import DesignRun

class APISpec(SQLModel, table=True):
    __tablename__ = "api_specs"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_run_id: UUID = Field(foreign_key="design_runs.id", index=True)

    api_content: str
    api_type: str

    created_at: datetime = Field(default_factory=datetime.utcnow)



