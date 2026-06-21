import json
import re

from agents.base_agent import (
    invoke_tool_llm,
    invoke_mermaid_validation,
    invoke_mermaid_fix
)

from prompts.diagram_prompt import DIAGRAM_SYSTEM_PROMPT



def safe_json(data):
    if isinstance(data, str):
        try:
            return json.loads(data)
        except Exception:
            return {}
    if isinstance(data, dict):
        return data
    return {}



def extract_mermaid(content: str):
    if not content:
        return None

    content = content.replace("```mermaid", "").replace("```", "")

    if "FLOW_MODE_TOOL_CALL" in content:
        return None

    lines = content.splitlines()

    buffer = []
    capture = False

    valid_starts = (
        "flowchart",
        "graph",
        "sequenceDiagram",
        "erDiagram"
    )

    for line in lines:
        stripped = line.strip()


        if not capture and stripped.startswith(valid_starts):
            capture = True

        if not capture:
            continue


        if stripped.startswith(("Note:", "Explanation:", "Final answer", "Here is", "This diagram")):
            break

        buffer.append(line)

    result = "\n".join(buffer).strip()
    return result or None



def format_input(arch, db):

    arch = safe_json(arch)
    db = safe_json(db)

    services = (arch.get("services") or [])[:8]
    queues = (arch.get("queues") or [])[:5]
    caches = (arch.get("caches") or [])[:5]

    tables_raw = db.get("tables") or []
    tables = tables_raw[:10] if isinstance(tables_raw, list) else []

    simplified_tables = []

    for table in tables:
        if not isinstance(table, dict):
            continue

        simplified_tables.append({
            "name": table.get("name", ""),
            "columns": [
                col.get("name", "") if isinstance(col, dict) else str(col)
                for col in (table.get("columns") or [])[:5]
            ]
        })

    return json.dumps({
        "services": services,
        "queues": queues,
        "caches": caches,
        "tables": simplified_tables,
    }, indent=2)



def remove_duplicate_lines(content: str) -> str:
    if not content:
        return ""

    seen = set()
    cleaned = []

    for line in content.splitlines():
        stripped = line.strip()

        if not stripped or stripped in seen:
            continue

        seen.add(stripped)
        cleaned.append(stripped)

    return "\n".join(cleaned)



def sanitize_mermaid(mermaid: str) -> str:
    if not mermaid:
        return ""

    lines = mermaid.splitlines()
    sanitized = []

    valid_headers = ("flowchart", "graph", "erDiagram", "sequenceDiagram")

    for line in lines:
        stripped = line.strip()

        if not stripped:
            continue

        if stripped.startswith(valid_headers):
            sanitized.append(stripped)
            continue

        line = stripped.replace("→", "-->").replace("—>", "-->").replace("->", "-->")

        sanitized.append(line)

    return "\n".join(sanitized)



def is_valid_structure(mermaid: str) -> bool:
    if not mermaid:
        return False

    valid_start = (
        "flowchart",
        "graph",
        "erDiagram",
        "sequenceDiagram"
    )

    first_line = mermaid.splitlines()[0].strip()

    if not first_line.startswith(valid_start):
        return False

    return "-->" in mermaid or "->" in mermaid



async def run_diagram_agent(context: dict):

    try:
        arch = safe_json(context.get("architecture"))
        db = safe_json(context.get("database"))

        user_prompt = format_input(arch, db)

        llm_response = await invoke_tool_llm(
            "diagram",
            DIAGRAM_SYSTEM_PROMPT,
            user_prompt
        )

        if not llm_response.get("success"):
            return {
                "diagram": "flowchart TD\nError[LLM Failed]",
                "fallback_mode": True
            }

        raw = llm_response.get("content", "")

        mermaid = extract_mermaid(raw)

        if not mermaid:
            return {
                "diagram": "flowchart TD\nError[No Mermaid Found]",
                "fallback_mode": True
            }

        mermaid = remove_duplicate_lines(mermaid)
        mermaid = sanitize_mermaid(mermaid)

        validation = await invoke_mermaid_validation(mermaid)

        if not validation.get("success") or not is_valid_structure(mermaid):

            fix = await invoke_mermaid_fix(mermaid)

            if fix.get("success"):
                mermaid = fix.get("diagram", mermaid)
                validation = await invoke_mermaid_validation(mermaid)

        if not is_valid_structure(mermaid):
            mermaid = "flowchart TD\nError[Invalid Diagram Rejected]"

        return {
            "diagram": mermaid,
            "tool_result": validation,
            "fallback_mode": not validation.get("success", False)
        }

    except Exception as e:
        return {
            "diagram": "flowchart TD\nError[Exception]",
            "fallback_mode": True,
            "error": str(e)
        }
