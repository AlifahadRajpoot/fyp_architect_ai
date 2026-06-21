from pydantic import BaseModel


class MermaidValidationInput(BaseModel):
    diagram: str


class MermaidValidationOutput(BaseModel):
    valid: bool
    errors: list[str]


class MermaidFixInput(BaseModel):
    diagram: str


class MermaidFixOutput(BaseModel):
    fixed_diagram: str




