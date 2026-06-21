from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from memory.artifact_store import get_artifacts_by_run

artifacts_router = APIRouter()


def parse_uuid(run_id: str) -> UUID:
    try:
        return UUID(run_id)
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=400,
            detail="Invalid run_id format"
        )


@artifacts_router.get("/{run_id}")
async def get_all_artifacts(
    run_id: str,
    session: AsyncSession = Depends(get_session)
):

    run_uuid = parse_uuid(run_id)

    try:
        data = await get_artifacts_by_run(session, run_uuid)

        return {
            "message": "Artifacts retrieved successfully",
            "data": data
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch artifacts: {str(e)}"
        )


@artifacts_router.get("/{run_id}/type/{artifact_type}")
async def get_by_type(
    run_id: str,
    artifact_type: str,
    session: AsyncSession = Depends(get_session)
):

    run_uuid = parse_uuid(run_id)

    try:
        data = await get_artifacts_by_run(
            session,
            run_uuid,
            artifact_type
        )

        return {
            "message": f"{artifact_type} retrieved successfully",
            "data": data
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch {artifact_type}: {str(e)}"
        )

        