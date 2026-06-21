from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional


class ExportResponse(BaseModel):

    export_id: UUID

    status: str

    file_path: Optional[str] = None

    download_url: Optional[str] = None

    created_at: Optional[datetime] = None


class ExportPDFRequest(BaseModel):

    run_id: UUID

    sections: list[str]


class ExportMarkdownRequest(BaseModel):

    run_id: UUID

    sections: list[str]