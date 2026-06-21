from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from services.run_service import get_run_by_id, get_run_status

runs_router = APIRouter()


@runs_router.get("/{run_id}")
async def get_run(
    run_id: str,
    session: AsyncSession = Depends(get_session)
):

    run = await get_run_by_id(run_id, session)

    return {
        "message": "Run retrieved successfully",
        "status": "success",
        "data": run
    }


@runs_router.get("/{run_id}/status")
async def get_status(
    run_id: str,
    session: AsyncSession = Depends(get_session)
):

    run = await get_run_status(run_id, session)

    return {
        "message": "Status fetched successfully",
        "status": "success",
        "data": run
    }