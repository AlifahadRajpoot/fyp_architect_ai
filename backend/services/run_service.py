from datetime import datetime
from fastapi import HTTPException

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from models.design_run import DesignRun
from models.agent_run import AgentRun



async def get_run_by_id(run_id: str, session: AsyncSession):

    stmt = select(DesignRun).where(DesignRun.id == run_id)
    result = await session.execute(stmt)

    run = result.scalar_one_or_none()

    if not run:
        raise HTTPException(404, "Run not found")

    return run



async def get_run_status(run_id: str, session: AsyncSession):

    stmt = select(DesignRun).where(DesignRun.id == run_id)
    result = await session.execute(stmt)
    run = result.scalar_one_or_none()

    if not run:
        raise HTTPException(404, "Run not found")

    agent_stmt = select(AgentRun).where(
        AgentRun.design_run_id == run_id
    )

    agent_result = await session.execute(agent_stmt)
    agents = agent_result.scalars().all()

    completed = [a.agent_definition_id for a in agents if a.status == "completed"]
    current = next((a.agent_definition_id for a in agents if a.status == "in_progress"), None)

    total = len(agents) or 1

    return {
        "run_id": str(run.id),
        "status": run.status,
        "progress": {
            "current_node": str(current),
            "completed_nodes": [str(x) for x in completed],
            "percentage": int((len(completed) / total) * 100)
        },
        "started_at": run.started_at,
        "completed_at": run.completed_at,
        "error": run.error_message
    }


async def update_run_progress(
    run_id: str,
    current_node: str,
    progress_percentage: int,
    session: AsyncSession
):

    run = await session.get(DesignRun, run_id)

    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    run.current_node = current_node
    run.progress_percentage = progress_percentage

    session.add(run)
    await session.commit()
    await session.refresh(run)

    return run


async def complete_run(run_id: str, session: AsyncSession):

    run = await session.get(DesignRun, run_id)

    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    run.status = "completed"
    run.progress_percentage = 100
    run.completed_at = datetime.utcnow()

    session.add(run)
    await session.commit()
    await session.refresh(run)

    return run


async def fail_run(run_id: str, error_message: str, session: AsyncSession):

    run = await session.get(DesignRun, run_id)

    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    run.status = "failed"
    run.error_message = error_message
    run.completed_at = datetime.utcnow()

    session.add(run)
    await session.commit()
    await session.refresh(run)

    return run