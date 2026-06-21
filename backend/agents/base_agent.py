import asyncio
import json
import logging
import os

from typing import Any

from dotenv import load_dotenv


from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq

from mcp_servers.client import get_tools

load_dotenv()

logger = logging.getLogger(__name__)


MODEL_REGISTRY = {
    "requirements": "llama-3.1-8b-instant",
    "database": "llama-3.1-8b-instant",
    "api": "llama-3.1-8b-instant",
    "scaling": "llama-3.1-8b-instant",
    "reviewer": "llama-3.1-8b-instant",
    "orchestrator": "llama-3.1-8b-instant",
    "architecture": "llama-3.3-70b-versatile",
    "diagram": "llama-3.3-70b-versatile",
    "mentor": "llama-3.3-70b-versatile",
}

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY missing")


MAX_SYSTEM_PROMPT_CHARS = 3000
MAX_USER_PROMPT_CHARS = 5000
MAX_OUTPUT_TOKENS = 2000



def truncate_text(text: Any, max_chars: int) -> str:
    if text is None:
        return ""
    text = str(text).strip()
    return text if len(text) <= max_chars else text[:max_chars] + "\n\n[TRUNCATED]"


def normalize_response_content(content: Any) -> str:
    if content is None:
        return ""

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        return "".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in content
        ).strip()

    return str(content).strip()


def extract_json(content: str):
    if not content:
        return {}

    content = content.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(content)
    except Exception:
        pass

    start = content.find("{")
    end = content.rfind("}")

    if start == -1 or end == -1:
        return {"error": "INVALID_JSON", "raw_content": content}

    try:
        return json.loads(content[start:end + 1])
    except Exception:
        return {"error": "INVALID_JSON", "raw_content": content}


def ensure_json_string(content: str):
    return json.dumps(extract_json(content), ensure_ascii=False)


def optimize_prompt(text: Any, max_chars: int) -> str:
    text = truncate_text(text, max_chars)
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())



def get_llm(agent_name: str, temperature: float = 0):
    return ChatGroq(
        model=MODEL_REGISTRY.get(agent_name, "llama-3.1-8b-instant"),
        api_key=GROQ_API_KEY,
        temperature=temperature,
        timeout=120,
        max_retries=2,
        max_tokens=MAX_OUTPUT_TOKENS,
    )


async def _safe_invoke(llm, system_prompt: str, user_prompt: str):
    return await llm.ainvoke([
        SystemMessage(content=optimize_prompt(system_prompt, MAX_SYSTEM_PROMPT_CHARS)),
        HumanMessage(content=optimize_prompt(user_prompt, MAX_USER_PROMPT_CHARS))
    ])



def build_tool_payload(tool, input_data: Any):
    """
    STRICT FIX:
    MCP tools MUST receive correct schema type:
    - validate_mermaid -> diagram
    - fix_mermaid -> diagram
    """

    schema = getattr(tool, "args_schema", None)


    if schema and hasattr(schema, "model_fields"):
        fields = schema.model_fields

        if "diagram" in fields:
            return {"diagram": str(input_data)}

        if "data" in fields:
            return {"data": str(input_data)}

    return {"diagram": str(input_data)}



async def invoke_mermaid_validation(mermaid: str):
    try:
        tools = await get_tools()

        tool = next((t for t in tools if t.name == "validate_mermaid"), None)

        if not tool:
            return {"success": False, "error": "Validator tool not found"}

        payload = build_tool_payload(tool, mermaid)

        result = await asyncio.wait_for(tool.ainvoke(payload), timeout=30)

        valid = getattr(result, "valid", None)

        if valid is None and isinstance(result, dict):
            valid = result.get("valid", False)

        return {
            "success": bool(valid),
            "valid": valid,
            "result": result
        }

    except Exception as e:
        logger.exception("Mermaid validation failed")
        return {"success": False, "error": str(e)}


async def invoke_mermaid_fix(mermaid: str):
    try:
        tools = await get_tools()

        tool = next((t for t in tools if t.name == "fix_mermaid"), None)

        if not tool:
            return {"success": False, "error": "Fix tool not found"}

        payload = build_tool_payload(tool, mermaid)

        result = await asyncio.wait_for(tool.ainvoke(payload), timeout=30)

        fixed = getattr(result, "fixed_diagram", None)

        if not fixed and isinstance(result, dict):
            fixed = result.get("fixed_diagram")

        if not fixed:
            return {"success": False, "error": "Empty fix result"}

        return {"success": True, "diagram": fixed}

    except Exception as e:
        logger.exception("Mermaid fix failed")
        return {"success": False, "error": str(e)}


async def invoke_llm(agent_name: str, system_prompt: str, user_prompt: str):
    llm = get_llm(agent_name)

    try:
        response = await _safe_invoke(llm, system_prompt, user_prompt)
        content = normalize_response_content(response.content)

        if agent_name == "diagram":
            return {"success": True, "content": content, "raw_response": response}

        return {
            "success": True,
            "content": ensure_json_string(content),
            "raw_response": response
        }

    except Exception as e:
        logger.exception("LLM error")
        return {"success": False, "content": str(e)}


async def invoke_tool_llm(agent_name: str, system_prompt: str, user_prompt: str):
    llm = get_llm(agent_name)

    try:
        if agent_name == "diagram":
            response = await _safe_invoke(llm, system_prompt, user_prompt)
            return {
                "success": True,
                "content": response.content or "",
                "tool_calls": [],
                "raw_response": response
            }

        tools = await get_tools()

        if not tools:
            return {"success": False, "content": "No MCP tools"}

        tool_llm = llm.bind_tools(tools)

        response = await _safe_invoke(tool_llm, system_prompt, user_prompt)

        return {
            "success": True,
            "content": response.content or "",
            "tool_calls": getattr(response, "tool_calls", []),
            "raw_response": response
        }

    except Exception as e:
        logger.exception("Tool LLM error")
        return {"success": False, "content": str(e)}



async def stream_llm(agent_name: str, system_prompt: str, user_prompt: str):

    llm = get_llm(agent_name)

    buffer = ""

    try:
        async for chunk in llm.astream([
            SystemMessage(content=optimize_prompt(system_prompt, MAX_SYSTEM_PROMPT_CHARS)),
            HumanMessage(content=optimize_prompt(user_prompt, MAX_USER_PROMPT_CHARS))
        ]):

            token = normalize_response_content(getattr(chunk, "content", ""))

            if not token:
                continue

            buffer += token

            if len(buffer) >= 200:
                yield buffer
                buffer = ""

        if buffer:
            yield buffer

    except Exception as e:
        logger.exception("Streaming error")
        yield f"STREAM_ERROR: {str(e)}"


