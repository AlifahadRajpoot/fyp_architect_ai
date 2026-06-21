from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class ArtifactResponse(BaseModel):
    id: UUID
    artifact_type: str
    content: str
    created_at: datetime