import json
from uuid import uuid4, UUID
from datetime import datetime

from fastapi import HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select

from models.design_request import DesignRequest
from models.design_run import DesignRun
from models.conversation import Conversation
from models.message import Message

from graph.runner import run_graph


def now_utc_naive():
    return datetime.utcnow()


def safe_get(obj, key, default=None):
    return getattr(obj, key, default)


def ensure_uuid(value, field_name: str):
    if not value:
        raise HTTPException(400, f"{field_name} required")
    try:
        return UUID(str(value))
    except Exception:
        raise HTTPException(400, f"Invalid {field_name}")


async def create_design_run(session, user_id, request, request_type: str):

    conversation_id = safe_get(request, "conversation_id")
    design_request_id = safe_get(request, "design_request_id")
    prompt = safe_get(request, "prompt")

    if not prompt:
        raise HTTPException(400, "prompt required")

    if conversation_id:
        conv = await session.get(Conversation, conversation_id)
        if not conv:
            raise HTTPException(404, "Invalid conversation_id")

    design_request = None

    
    if request_type == "initial":

        design_request = DesignRequest(
            id=uuid4(),
            conversation_id=conversation_id,
            user_id=user_id,
            prompt=prompt,
            request_type="initial",
            created_at=now_utc_naive()
        )

        session.add(design_request)
        await session.flush()

        user_msg = Message(
            conversation_id=conversation_id,
            role="user",
            content=prompt,
            created_at=now_utc_naive()
        )
        session.add(user_msg)

    else:

        design_request_id = ensure_uuid(design_request_id, "design_request_id")

        design_request = await session.get(DesignRequest, design_request_id)

        if not design_request:
            raise HTTPException(404, "Design request not found")

    if not design_request.conversation_id:
        raise HTTPException(400, "Conversation missing in design_request")

    run = DesignRun(
        id=uuid4(),
        design_request_id=design_request.id,
        conversation_id=design_request.conversation_id,
        thread_id=uuid4(),
        status="running",
        current_node="orchestrator_node",
        progress_percentage=0,
        started_at=now_utc_naive()
    )

    session.add(run)
    await session.commit()
    await session.refresh(run)

    return run


async def stream_design_run(request, current_user, session: AsyncSession, db_run):

    run_id = str(db_run.id)
    thread_id = str(db_run.thread_id)

    yield f"event: run_started\ndata: {json.dumps({'run_id': run_id})}\n\n"

    state = {
        "prompt": safe_get(request, "prompt", ""),
        "thread_id": thread_id,
        "run_id": run_id,
        "request_type": safe_get(request, "request_type", "initial"),
        "retry_count": 0,
        "artifacts": {},
        "execution_index": 0
    }

    assistant_chunks = []

    try:

        async for event in run_graph(state, thread_id):

            if isinstance(event, dict):
                payload = event
            elif isinstance(event, list):
                payload = {"list": event}
            elif isinstance(event, tuple):
                payload = {"tuple": list(event)}
            else:
                payload = {"data": str(event)}

            assistant_chunks.append(json.dumps(payload, default=str))

            yield f"data: {json.dumps(payload)}\n\n"

    
        assistant_message = Message(
            conversation_id=db_run.conversation_id,
            design_run_id=db_run.id,
            role="assistant",
            content="\n".join(assistant_chunks),
            created_at=now_utc_naive()
        )

        session.add(assistant_message)

        db_run.status = "completed"
        db_run.progress_percentage = 100
        db_run.completed_at = now_utc_naive()

        session.add(db_run)
        await session.commit()

    except Exception as e:

        db_run.status = "failed"
        db_run.error_message = str(e)
        db_run.completed_at = now_utc_naive()

        session.add(db_run)
        await session.commit()

        yield f"event: run_error\ndata: {json.dumps({'error': str(e)})}\n\n"


def get_example_prompts():
    return [
        {
            "title": "E-commerce system",
            "prompt": "Design scalable ecommerce backend with payments, inventory, and analytics"
        },
        {
            "title": "Chat app",
            "prompt": "Realtime chat system architecture with WebSockets and scaling strategy"
        }
    ]


