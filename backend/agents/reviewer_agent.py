import json
import re

from agents.base_agent import invoke_llm
from prompts.reviewer_prompt import REVIEWER_SYSTEM_PROMPT



def safe_json(value):
    if isinstance(value, dict):
        return json.dumps(value, indent=2, ensure_ascii=False)
    if value is None:
        return ""
    return str(value)



def extract_json(text: str):
    if not text:
        return None

    text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except Exception:
        pass

    matches = re.findall(r"\{[\s\S]*?\}", text)

    for m in matches:
        try:
            return json.loads(m)
        except Exception:
            continue

    return None


async def run_reviewer_agent(
    requirements: str,
    architecture: str,
    database_schema: str,
    api_spec: str,
    diagram: str,
    scaling: str
):


    requirements = safe_json(requirements)
    architecture = safe_json(architecture)
    database_schema = safe_json(database_schema)
    api_spec = safe_json(api_spec)
    diagram = safe_json(diagram)
    scaling = safe_json(scaling)

   
    prompt = f"""
You are a strict system reviewer.

Analyze the full system:

Requirements:
{requirements}

Architecture:
{architecture}

Database Schema:
{database_schema}

API Specification:
{api_spec}

Diagram:
{diagram}

Scaling:
{scaling}

Return ONLY valid JSON:

{{
    "review_passed": true,
    "review": "detailed review",
    "reviewer_feedback": "",
    "failed_node": ""
}}
"""


    response = await invoke_llm(
        agent_name="reviewer",
        system_prompt=REVIEWER_SYSTEM_PROMPT,
        user_prompt=prompt
    )

    content = response.get("content", "")

    parsed = extract_json(content)

  
    if not parsed:
        return {
            "review_passed": False,
            "review": "Reviewer parsing failed",
            "reviewer_feedback": content[:1000],
            "failed_node": "reviewer_node"
        }

    return {
        "review_passed": parsed.get("review_passed", False),
        "review": parsed.get("review", ""),
        "reviewer_feedback": parsed.get("reviewer_feedback", ""),
        "failed_node": parsed.get("failed_node", "")
    }



