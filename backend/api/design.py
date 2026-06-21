from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlmodel.ext.asyncio.session import AsyncSession

from api.deps import get_current_user, get_session
from models.user import User

from schemas.design import DesignSubmit, DesignRefine, DesignRegenerate
from services.design_service import (
    stream_design_run,
    create_design_run,
    get_example_prompts
)

design_router = APIRouter()


@design_router.get("/example-prompts")
async def get_design_examples():
    return {"data": get_example_prompts()}



@design_router.post("/submit")
async def submit_design(
    request: DesignSubmit,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    db_run = await create_design_run(
        session,
        current_user.id,
        request,
        "initial"
    )

    return StreamingResponse(
        stream_design_run(request, current_user, session, db_run),
        media_type="text/event-stream"
    )

@design_router.post("/refine")
async def refine_design(
    request: DesignRefine,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    db_run = await create_design_run(
        session,
        current_user.id,
        request,
        "refine"
    )

    return StreamingResponse(
        stream_design_run(request, current_user, session, db_run),
        media_type="text/event-stream"
    )



@design_router.post("/regenerate")
async def regenerate_design(
    request: DesignRegenerate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    db_run = await create_design_run(
        session,
        current_user.id,
        request,
        "regenerate"
    )

    return StreamingResponse(
        stream_design_run(request, current_user, session, db_run),
        media_type="text/event-stream"
    )


