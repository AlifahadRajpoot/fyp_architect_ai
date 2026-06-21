import json
from agents.base_agent import invoke_llm
from prompts.scaling_prompt import SCALING_SYSTEM_PROMPT


async def run_scaling_agent(architecture: str):

    
    if isinstance(architecture, dict):
        architecture = json.dumps(architecture, indent=2, ensure_ascii=False)

    if architecture is None:
        architecture = ""


    response = await invoke_llm(
        agent_name="scaling",
        system_prompt=SCALING_SYSTEM_PROMPT,
        user_prompt=architecture
    )

    content = response.get("content")

   
    if not content:
        return {
            "scaling": "No scaling output generated"
        }

    content = str(content).strip()

    return {
        "scaling": content
    }


