
from sqlalchemy import JSON
from sqlalchemy import Column
from uuid import uuid4
from sqlmodel import SQLModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime


class Artifact(SQLModel, table=True):
    __tablename__ = "artifacts"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    design_run_id: UUID = Field(foreign_key="design_runs.id", index=True)

    artifact_type: str  

    content: dict = Field(sa_column=Column(JSON))

    version: int = Field(default=1)

    created_at: datetime = Field(default_factory=datetime.utcnow)

