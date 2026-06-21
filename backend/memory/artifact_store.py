from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from models.artifacts import Artifact



async def upsert_artifact(
    run_id: UUID,
    artifact_type: str,
    content: dict,
    session: AsyncSession
):

    content = content or {}

    result = await session.execute(
        select(Artifact).where(
            Artifact.design_run_id == run_id,
            Artifact.artifact_type == artifact_type
        )
    )

    existing = result.scalars().first()

    if existing:
        existing.content = content
        existing.version += 1

        session.add(existing)
        await session.commit()
        await session.refresh(existing)
        return existing

    artifact = Artifact(
        design_run_id=run_id,
        artifact_type=artifact_type,
        content=content
    )

    session.add(artifact)
    await session.commit()
    await session.refresh(artifact)

    return artifact


async def store_requirement_artifact(run_id: UUID, content: dict, session: AsyncSession):
    return await upsert_artifact(run_id, "requirements", content, session)


async def store_architecture_artifact(run_id: UUID, content: dict, session: AsyncSession):
    return await upsert_artifact(run_id, "architecture", content, session)


async def store_database_artifact(run_id: UUID, content: dict, session: AsyncSession):
    return await upsert_artifact(run_id, "database", content, session)


async def store_api_artifact(run_id: UUID, content: dict, session: AsyncSession):
    return await upsert_artifact(run_id, "api", content, session)


async def store_diagram_artifact(run_id: UUID, content: str, session: AsyncSession):
    return await upsert_artifact(
        run_id,
        "diagram",
        {"diagram": str(content or "")},
        session
    )


async def store_scaling_artifact(run_id: UUID, content: dict, session: AsyncSession):
    return await upsert_artifact(run_id, "scaling", content, session)



async def get_artifacts_by_run(
    session: AsyncSession,
    run_id: UUID,
    artifact_type: str | None = None
):

    stmt = select(Artifact).where(
        Artifact.design_run_id == run_id
    )

    if artifact_type:
        stmt = stmt.where(Artifact.artifact_type == artifact_type)

    result = await session.execute(stmt)
    return result.scalars().all()


async def delete_artifact(
    session: AsyncSession,
    artifact_id: UUID
):

    artifact = await session.get(Artifact, artifact_id)

    if artifact:
        await session.delete(artifact)
        await session.commit()

    return artifact