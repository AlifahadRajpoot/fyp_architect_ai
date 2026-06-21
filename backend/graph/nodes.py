from datetime import datetime
from uuid import UUID
import json
import re

from graph.state import ArchitectState

from db.session import AsyncSessionLocal

from agents.orchestrator import run_orchestrator_agent
from agents.requirements_agent import run_requirements_agent
from agents.architecture_agent import run_architecture_agent
from agents.database_agent import run_database_agent
from agents.api_agent import run_api_agent
from agents.diagram_agent import run_diagram_agent
from agents.scaling_agent import run_scaling_agent
from agents.reviewer_agent import run_reviewer_agent

from memory.artifact_store import (
    store_requirement_artifact,
    store_architecture_artifact,
    store_database_artifact,
    store_api_artifact,
    store_diagram_artifact,
    store_scaling_artifact
)


def safe_json(value):
    if isinstance(value, dict):
        return value
    if isinstance(value, str):
        try:
            return json.loads(value)
        except Exception:
            return {}
    return {}

def now():
    return datetime.utcnow().isoformat()

def extract_json_blocks(text: str):
    if not text:
        return None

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

def safe_uuid(value):
    try:
        return UUID(value)
    except Exception:
        return None


async def orchestrator_node(state: ArchitectState):

    response = await run_orchestrator_agent(
        prompt=state.get("prompt", ""),
        request_type=state.get("request_type", "initial"),
        refine_section=state.get("refine_section")
    )

    execution_plan = response.get("execution_plan") or []

    valid_nodes = {
        "requirements_node",
        "architecture_node",
        "database_node",
        "api_node",
        "diagram_node",
        "scaling_node",
        "reviewer_node"
    }

    execution_plan = [n for n in execution_plan if n in valid_nodes]

    if not execution_plan:
        execution_plan = ["requirements_node"]

    return {
        "run_id": state.get("run_id"),
        "execution_plan": execution_plan,
        "run_status": "in_progress",
        "retry_count": state.get("retry_count", 0),
        "updated_at": now()
    }



async def requirements_node(state: ArchitectState):

    response = await run_requirements_agent(state.get("prompt", ""))

    raw = response.get("requirements")
    parsed = raw if isinstance(raw, dict) else extract_json_blocks(raw)

    if not parsed:
        parsed = {"error": "INVALID_JSON", "raw": str(raw)}

    run_id = safe_uuid(state.get("run_id"))

    if run_id:
        async with AsyncSessionLocal() as session:
            await store_requirement_artifact(run_id, parsed, session)

    return {
        "requirements": parsed,
        "updated_at": now()
    }


async def architecture_node(state: ArchitectState):

    req = safe_json(state.get("requirements"))

    response = await run_architecture_agent(
        json.dumps(req, indent=2, ensure_ascii=False)
    )

    architecture = response.get("architecture", "")

    run_id = safe_uuid(state.get("run_id"))

    if run_id:
        async with AsyncSessionLocal() as session:
            await store_architecture_artifact(
                run_id,
                {"architecture": architecture},
                session
            )

    return {
        "architecture": architecture,
        "updated_at": now()
    }



async def database_node(state: ArchitectState):

    response = await run_database_agent(state.get("architecture", ""))

    db = response.get("database_schema", "")

    run_id = safe_uuid(state.get("run_id"))

    if run_id:
        async with AsyncSessionLocal() as session:
            await store_database_artifact(
                run_id,
                {"database_schema": db},
                session
            )

    return {
        "database_schema": db,
        "updated_at": now()
    }



async def api_node(state: ArchitectState):

    response = await run_api_agent(
        architecture=state.get("architecture", ""),
        database_schema=state.get("database_schema", "")
    )

    api_spec = response.get("api_spec", "")

    run_id = safe_uuid(state.get("run_id"))

    if run_id:
        async with AsyncSessionLocal() as session:
            await store_api_artifact(
                run_id,
                {"api_spec": api_spec},
                session
            )

    return {
        "api_spec": api_spec,
        "updated_at": now()
    }


async def diagram_node(state: ArchitectState):

    architecture = safe_json(state.get("architecture"))
    database = safe_json(state.get("database_schema"))

    response = await run_diagram_agent({
        "architecture": architecture,
        "database": database
    })

    diagram = response.get("diagram", "")

    run_id = safe_uuid(state.get("run_id"))

    if run_id:
        try:
            async with AsyncSessionLocal() as session:
                await store_diagram_artifact(run_id, diagram, session)
        except Exception:
            pass

    return {
        "diagram": diagram,
        "diagram_tool_result": response.get("tool_result"),
        "updated_at": now()
    }


async def scaling_node(state: ArchitectState):

    response = await run_scaling_agent(state.get("architecture", ""))

    scaling = response.get("scaling", "")

    run_id = safe_uuid(state.get("run_id"))

    if run_id:
        async with AsyncSessionLocal() as session:
            await store_scaling_artifact(
                run_id,
                {"scaling": scaling},
                session
            )

    return {
        "scaling": scaling,
        "updated_at": now()
    }



async def reviewer_node(state: ArchitectState):

    required = [
        "requirements",
        "architecture",
        "database_schema",
        "api_spec",
        "diagram",
        "scaling"
    ]

    def is_empty(v):
        if v is None:
            return True
        if isinstance(v, str) and not v.strip():
            return True
        if v == {}:
            return True
        if isinstance(v, list) and len(v) == 0:
            return True
        return False

    missing = [r for r in required if is_empty(state.get(r))]

    retry = state.get("retry_count", 0)

    if missing:
        return {
            "review_passed": False,
            "missing_fields": missing,
            "reviewer_feedback": f"Missing: {', '.join(missing)}",
            "failed_node": missing[0],
            "retry_count": retry + 1,
            "updated_at": now()
        }

    response = await run_reviewer_agent(
        requirements=state.get("requirements"),
        architecture=state.get("architecture"),
        database_schema=state.get("database_schema"),
        api_spec=state.get("api_spec"),
        diagram=state.get("diagram"),
        scaling=state.get("scaling")
    )

    passed = response.get("review_passed", False)

    return {
        "review_passed": passed,
        "review": response.get("review", ""),
        "reviewer_feedback": response.get("reviewer_feedback", ""),
        "failed_node": response.get("failed_node", ""),
        "retry_count": retry if passed else retry + 1,
        "updated_at": now()
    }


async def compress_state_node(state: ArchitectState):

    return {
        "artifacts": {
            "requirements": str(state.get("requirements", ""))[:3000],
            "architecture": str(state.get("architecture", ""))[:3000],
            "database_schema": str(state.get("database_schema", ""))[:3000],
            "api_spec": str(state.get("api_spec", ""))[:3000],
            "diagram": str(state.get("diagram", ""))[:3000],
            "scaling": str(state.get("scaling", ""))[:3000],
        }
    }


async def cleanup_node(state: ArchitectState):

    return {
        "artifacts": state.get("artifacts", {}),
        "review": state.get("review", ""),
        "review_passed": state.get("review_passed", False),
        "reviewer_feedback": state.get("reviewer_feedback", ""),
        "run_status": "completed",
        "updated_at": now()
    }


