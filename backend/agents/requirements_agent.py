import json
import re

from agents.base_agent import invoke_llm
from prompts.requirements_prompt import REQUIREMENTS_SYSTEM_PROMPT



def extract_json(text: str):
    """
    Extract first valid JSON block from messy LLM output
    """

    if not text:
        return None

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




async def run_requirements_agent(prompt: str):

    response = await invoke_llm(
        agent_name="requirements",
        system_prompt=REQUIREMENTS_SYSTEM_PROMPT,
        user_prompt=prompt
    )

    content = (response.get("content") or "").strip()

    parsed = extract_json(content)


    if parsed:
        return {
            "requirements": parsed
        }


    return {
        "requirements": {
            "error": "INVALID_JSON",
            "raw_output": content
        }
    }



