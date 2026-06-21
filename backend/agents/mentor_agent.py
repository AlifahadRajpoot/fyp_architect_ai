import json

from agents.base_agent import stream_llm
from prompts.mentor_prompt import MENTOR_SYSTEM_PROMPT


def safe_text(value):
    if value is None:
        return ""
    if isinstance(value, dict):
        return json.dumps(value, indent=2, ensure_ascii=False)
    return str(value)


async def run_mentor_agent(
    context: str,
    question: str
):

    
    context = safe_text(context)
    question = safe_text(question)

    if not question.strip():
        yield "Error: Empty question provided"
        return

    
    prompt = f"""
You are an expert system architecture mentor.

Use the following context:

{context}

User Question:
{question}

Provide a clear, structured explanation.
"""

    
    try:
        async for token in stream_llm(
            agent_name="mentor",
            system_prompt=MENTOR_SYSTEM_PROMPT,
            user_prompt=prompt
        ):
            yield token

    except Exception as e:
        yield f"\n[MENTOR ERROR]: {str(e)}"


