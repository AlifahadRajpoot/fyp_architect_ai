
from fastapi import HTTPException
from sqlalchemy import select
from sqlmodel.ext.asyncio.session import AsyncSession

from models.design_run import DesignRun
from models.mentor_session import MentorSession

from models.requirement_extraction import RequirementExtraction
from models.architecture_blueprint import ArchitectureBlueprint
from models.database_schema import DatabaseSchema
from models.api_spec import APISpec
from models.diagram import Diagram
from models.scaling_report import ScalingReport



async def get_requirements_by_run(run_id, session: AsyncSession):

    result = await session.execute(
        select(RequirementExtraction).where(
            RequirementExtraction.design_run_id == run_id
        )
    )

    return result.scalars().all()


async def get_architecture_by_run(run_id, session: AsyncSession):

    result = await session.execute(
        select(ArchitectureBlueprint).where(
            ArchitectureBlueprint.design_run_id == run_id
        )
    )

    return result.scalars().all()


async def get_database_schema_by_run(run_id, session: AsyncSession):

    result = await session.execute(
        select(DatabaseSchema).where(
            DatabaseSchema.design_run_id == run_id
        )
    )

    return result.scalars().all()


async def get_api_specs_by_run(run_id, session: AsyncSession):

    result = await session.execute(
        select(APISpec).where(
            APISpec.design_run_id == run_id
        )
    )

    return result.scalars().all()


async def get_diagrams_by_run(run_id, session: AsyncSession):

    result = await session.execute(
        select(Diagram).where(
            Diagram.design_run_id == run_id
        )
    )

    return result.scalars().all()


async def get_scaling_reports_by_run(run_id, session: AsyncSession):

    result = await session.execute(
        select(ScalingReport).where(
            ScalingReport.design_run_id == run_id
        )
    )

    return result.scalars().all()


async def get_mentor_artifact(run_id, session: AsyncSession):

    design_run = await session.get(DesignRun, run_id)

    if not design_run:
        raise HTTPException(status_code=404, detail="Run not found")

    result = await session.execute(
        select(MentorSession).where(
            MentorSession.design_run_id == design_run.id
        )
    )

    mentor_sessions = result.scalars().all()

    if not mentor_sessions:
        raise HTTPException(
            status_code=404,
            detail="Mentor explanation not found"
        )

    explanation = "\n\n".join(
        mentor.answer for mentor in mentor_sessions if mentor.answer
    )

    key_decisions = [
        mentor.question for mentor in mentor_sessions if mentor.question
    ]

    return {
        "run_id": str(design_run.id),
        "explanation": explanation,
        "key_decisions": key_decisions,
        "tradeoffs": [],
        "learning_resources": [],
        "version": 1
    }