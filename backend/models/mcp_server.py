from sqlmodel import (
    SQLModel,
    Field
)

from typing import Optional

from uuid import UUID, uuid4

from datetime import datetime

class MCPServer(SQLModel, table=True):

    __tablename__ = "mcp_servers"

    id: UUID = Field(
        default_factory=uuid4,
        primary_key=True,
        index=True
    )

    name: str = Field(
        unique=True,
        index=True
    )

    description: Optional[str] = None

    server_url: str

    transport_type: str

    is_active: bool = Field(
        default=True
    )

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )