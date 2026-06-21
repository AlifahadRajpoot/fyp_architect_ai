
from uuid import UUID, uuid4
from datetime import datetime

from sqlmodel import SQLModel, Field


class Export(SQLModel, table=True):
    __tablename__ = "exports"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)

    user_id: UUID = Field(
        foreign_key="users.id",
        index=True
    )

    design_run_id: UUID = Field(
        foreign_key="design_runs.id",
        index=True
    )

    export_type: str
    status: str

    file_path: str | None = None
    download_url: str | None = None

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )

    completed_at: datetime | None = None

    expires_at: datetime | None = None



