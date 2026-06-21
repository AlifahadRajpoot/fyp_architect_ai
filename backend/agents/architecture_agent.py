import json
import re

from agents.base_agent import invoke_llm
from prompts.architecture_prompt import ARCHITECTURE_SYSTEM_PROMPT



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



async def run_architecture_agent(requirements: str):

   
    if isinstance(requirements, dict):
        requirements = json.dumps(requirements, indent=2, ensure_ascii=False)

   
    response = await invoke_llm(
        agent_name="architecture",
        system_prompt=ARCHITECTURE_SYSTEM_PROMPT,
        user_prompt=requirements
    )

    content = (response.get("content") or "").strip()

   
    parsed = extract_json(content)

   
    if parsed:
        return {
            "architecture": parsed
        }

   
    return {
        "architecture": {
            "error": "INVALID_ARCHITECTURE_JSON",
            "raw_output": content
        }
    }

