from typing import List
from pydantic import BaseModel
from typing import Optional
from uuid import UUID


class DesignOptions(BaseModel):
    include_diagrams: bool = True
    include_scaling: bool = True
    diagram_style: str = "flowchart"


class DesignSubmit(BaseModel):
    conversation_id: UUID
    prompt: str
    options: Optional[DesignOptions] = None


class DesignRefine(BaseModel):
    conversation_id: UUID
    design_request_id: UUID   
    prompt: str
    refine_section: str | None = None 


class DesignRegenerate(BaseModel):
    conversation_id: UUID
    design_request_id: UUID   
    section: str | None = None
    prompt: str
    additional_notes: Optional[str] = None

class ExamplePrompt(BaseModel):
    id: str
    label: str
    tagline: str
    full_prompt: str

class ExamplePromptResponse(BaseModel):
    examples: List[ExamplePrompt]