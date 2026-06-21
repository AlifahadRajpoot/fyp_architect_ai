import json
import re

from agents.base_agent import invoke_llm
from prompts.api_prompt import API_SYSTEM_PROMPT


def extract_json(text: str):
    if not text:
        return None

    text = text.strip()


    text = (
        text.replace("```json", "")
            .replace("```", "")
            .strip()
    )


    try:
        return json.loads(text)
    except Exception:
        pass

    matches = re.findall(r"\{[\s\S]*?\}", text)

    for match in matches:
        try:
            return json.loads(match)
        except Exception:
            continue

    return None



async def run_api_agent(architecture: str, database_schema: str):


    if isinstance(architecture, dict):
        architecture = json.dumps(architecture, indent=2, ensure_ascii=False)

    if isinstance(database_schema, dict):
        database_schema = json.dumps(database_schema, indent=2, ensure_ascii=False)

    
    prompt = f"""
Architecture:
{architecture}

Database Schema:
{database_schema}
"""


    response = await invoke_llm(
        agent_name="api",
        system_prompt=API_SYSTEM_PROMPT,
        user_prompt=prompt
    )

    content = (response.get("content") or "").strip()

    
    parsed = extract_json(content)

    
    if parsed:
        return {
            "api_spec": parsed
        }

    
    return {
        "api_spec": {
            "error": "INVALID_API_SPEC",
            "raw_output": content
        }
    }


