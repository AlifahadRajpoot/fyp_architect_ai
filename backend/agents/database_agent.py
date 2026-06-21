import json
import re

from agents.base_agent import invoke_llm
from prompts.database_prompt import DATABASE_SYSTEM_PROMPT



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



async def run_database_agent(architecture: str):


    if isinstance(architecture, dict):
        architecture = json.dumps(architecture, indent=2, ensure_ascii=False)

   
    response = await invoke_llm(
        agent_name="database",
        system_prompt=DATABASE_SYSTEM_PROMPT,
        user_prompt=architecture
    )

    content = (response.get("content") or "").strip()

   
    parsed = extract_json(content)


    if parsed:
        return {
            "database_schema": parsed
        }


    return {
        "database_schema": {
            "error": "INVALID_DATABASE_SCHEMA",
            "raw_output": content
        }
    }


