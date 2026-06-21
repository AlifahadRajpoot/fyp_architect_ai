import re
from typing import Tuple, List



def validate_mermaid_syntax(diagram: str) -> Tuple[bool, List[str]]:

    errors = []

    if not diagram or not isinstance(diagram, str):
        return False, ["Diagram is empty or invalid type"]

    diagram = diagram.strip()

    if not diagram:
        return False, ["Diagram is empty"]

    valid_starts = (
        "flowchart",
        "graph",
        "sequenceDiagram",
        "classDiagram",
        "erDiagram",
        "stateDiagram"
    )

    first_line = diagram.splitlines()[0].strip().lower()

    if not any(first_line.startswith(v.lower()) for v in valid_starts):
        errors.append("Unknown Mermaid diagram type")

    if diagram.count("[") != diagram.count("]"):
        errors.append("Unbalanced square brackets")

    if diagram.count("(") != diagram.count(")"):
        errors.append("Unbalanced parentheses")

    if "-->" not in diagram and "->" in diagram:
        errors.append("Invalid arrow format detected")

    if not re.search(r"\w+\s*-->\s*\w+", diagram):
        errors.append("No valid node relationships found")

    return len(errors) == 0, errors



def fix_mermaid_syntax(diagram: str) -> str:

    if not diagram or not isinstance(diagram, str):
        return "flowchart TD\nError[Empty Diagram]"

    fixed = diagram.strip()


    fixed = re.sub(r"(?i)^flowchart", "flowchart", fixed)
    fixed = re.sub(r"(?i)^graph", "graph", fixed)
    fixed = re.sub(r"(?i)^sequenceDiagram", "sequenceDiagram", fixed)


    fixed = re.sub(r"-{3,}>", "-->", fixed)
    fixed = fixed.replace("->", "-->")
    fixed = fixed.replace("—>", "-->")
    fixed = fixed.replace("→", "-->")


    lines = [line.strip() for line in fixed.splitlines() if line.strip()]

    cleaned_lines = []

    node_pattern = re.compile(r"^([A-Za-z0-9_\-\s]+)\[(.+)\]$")

    for line in lines:

        if line.startswith(("flowchart", "graph", "sequenceDiagram", "erDiagram")):
            cleaned_lines.append(line)
            continue

        
        match = node_pattern.match(line)

        if match:
            node_id = re.sub(r"[^A-Za-z0-9_]", "", match.group(1))
            label = match.group(2).strip()

            if node_id:
                cleaned_lines.append(f"{node_id}[{label}]")
            continue

        if "-->" in line or "[" in line:
            cleaned_lines.append(line)


    if not cleaned_lines or not cleaned_lines[0].startswith(
        ("flowchart", "graph", "sequenceDiagram", "erDiagram")
    ):
        cleaned_lines.insert(0, "flowchart TD")

    return "\n".join(cleaned_lines)



