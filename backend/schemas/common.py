from pydantic import BaseModel
from typing import Optional, Any

class APIResponse(BaseModel):
    message: str
    status: str
    data: Optional[Any] = None