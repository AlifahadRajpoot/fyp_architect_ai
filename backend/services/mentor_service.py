import json
from uuid import uuid4

from fastapi import HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from agents.mentor_agent import run_mentor_agent
from memory.thread_memory import build_mentor_context

from models.design_run import DesignRun
from models.mentor_session import MentorSession


async def stream_mentor_answer(
    request,
    current_user,
    session: AsyncSession
):

    mentor_response_id = str(uuid4())

    run = await session.get(
        DesignRun,
        request.run_id
    )

    if not run:
        raise HTTPException(
            status_code=404,
            detail="Design run not found"
        )

    yield (
        f"event: mentor_started\n"
        f"data: {json.dumps({'mentor_response_id': mentor_response_id})}\n\n"
    )

    try:
        context = await build_mentor_context(
            request.thread_id
        )
    except Exception:
        context = ""

    answer = ""
    idx = 0

    try:

        async for token in run_mentor_agent(
            context=context,
            question=request.question
        ):

            answer += token

            yield (
                f"event: mentor_chunk\n"
                f"data: {json.dumps({'chunk': token, 'index': idx})}\n\n"
            )

            idx += 1

    except Exception as e:

        yield (
            f"event: mentor_error\n"
            f"data: {json.dumps({'error': str(e)})}\n\n"
        )

        return


    try:

        mentor_record = MentorSession(
            user_id=current_user.id,
            conversation_id=run.conversation_id,
            design_run_id=run.id,
            question=request.question,
            answer=answer
        )

        session.add(mentor_record)

        await session.commit()

    except Exception as e:

        await session.rollback()

        print("Mentor DB error:", str(e))

    yield (
        f"event: mentor_completed\n"
        f"data: {json.dumps({'answer': answer})}\n\n"
    )

async def get_mentor_history(
    run_id: str,
    current_user,
    session: AsyncSession
):

    run = await session.get(
        DesignRun,
        run_id
    )

    if not run:
        raise HTTPException(
            status_code=404,
            detail="Run not found"
        )

    stmt = (
        select(MentorSession)
        .where(
            MentorSession.design_run_id == run.id
        )
        .order_by(
            MentorSession.created_at.desc()
        )
    )

    result = await session.execute(stmt)

    history = result.scalars().all()

    return {
        "run_id": str(run.id),
        "conversation_id": str(run.conversation_id),
        "history": [
            {
                "id": str(item.id),
                "question": item.question,
                "answer": item.answer,
                "created_at": item.created_at
            }
            for item in history
        ]
    }


