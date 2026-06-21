from uuid import uuid4
from datetime import datetime
from pathlib import Path

from utils.pdf import generate_pdf

EXPORT_ROOT = Path("artifacts/exports")


def ensure_exports_directory():
    EXPORT_ROOT.mkdir(parents=True, exist_ok=True)


def generate_export_filename(export_type: str) -> str:
    timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    return f"{timestamp}_{uuid4()}.{export_type.lower().replace('.', '')}"


def build_export_path(export_type: str) -> Path:
    ensure_exports_directory()
    return EXPORT_ROOT / generate_export_filename(export_type)


def build_export_sections(graph_response: dict):

    key_map = {
        "requirements": "Requirements",
        "architecture": "Architecture",
        "architecture_decisions": "Architecture",
        "db_design": "Database Design",
        "database_schema": "Database Design",
        "api_design": "API Specification",
        "api_spec": "API Specification",
        "diagram": "Diagrams",
        "diagram_code": "Diagrams",
        "scaling": "Scaling Review",
        "scaling_notes": "Scaling Review",
        "content": "Content"
    }

    sections = []

    for key, heading in key_map.items():
        value = graph_response.get(key)

        if value:
            sections.append({
                "heading": heading,
                "content": str(value)
            })

    return sections


def create_markdown_export(title: str, graph_response: dict) -> Path:

    file_path = build_export_path("md")
    sections = build_export_sections(graph_response)

    content = f"# {title}\n\n"

    for s in sections:
        content += f"## {s['heading']}\n\n{s['content']}\n\n"

    file_path.write_text(content, encoding="utf-8")
    return file_path


def create_pdf_export(title: str, graph_response: dict) -> Path:

    file_path = build_export_path("pdf")
    sections = build_export_sections(graph_response)

    generate_pdf(
        file_path=str(file_path),
        title=title,
        sections=sections
    )

    return file_path