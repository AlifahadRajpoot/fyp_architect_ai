from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlmodel.ext.asyncio.session import AsyncSession

from api.deps import get_current_user, get_session

from models.user import User

from schemas.mentor import MentorQuestionRequest

from services.mentor_service import (
    stream_mentor_answer,
    get_mentor_history
)

mentor_router = APIRouter()


@mentor_router.post("/ask")
async def ask_mentor(
    request: MentorQuestionRequest,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    return StreamingResponse(
        stream_mentor_answer(
            request,
            current_user,
            session
        ),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


@mentor_router.get("/history/{run_id}")
async def mentor_history(
    run_id: str,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    data = await get_mentor_history(
        run_id,
        current_user,
        session
    )

    return {
        "message": "success",
        "data": data
    }



