from datetime import datetime, timedelta
from pathlib import Path

from fastapi import HTTPException
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from models.design_run import DesignRun
from models.requirement_extraction import RequirementExtraction
from models.architecture_blueprint import ArchitectureBlueprint
from models.database_schema import DatabaseSchema
from models.api_spec import APISpec
from models.diagram import Diagram
from models.scaling_report import ScalingReport
from models.mentor_session import MentorSession
from models.export import Export
from models.design_request import DesignRequest

from schemas.export import ExportPDFRequest, ExportMarkdownRequest
from memory.artifact_store import get_artifacts_by_run
from artifacts.exports.export_manager import (
    create_markdown_export,
    create_pdf_export
)

EXPORTS_DIRECTORY = Path("artifacts/exports")
EXPORTS_DIRECTORY.mkdir(parents=True, exist_ok=True)



async def _fetch(session: AsyncSession, model, run_id: str):
    result = await session.execute(
        select(model).where(model.design_run_id == run_id)
    )
    return result.scalar_one_or_none()


def _section(title: str, content: str | None):
    if not content:
        return None
    return f"\n# {title}\n\n{content}\n"



async def build_export_content(run_id: str, sections: list, session: AsyncSession):

    run = await session.get(DesignRun, run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    output = []

    if "requirements" in sections:
        req = await _fetch(session, RequirementExtraction, run_id)
        sec = _section("Requirements", getattr(req, "content", None))
        if sec:
            output.append(sec)

    if "architecture" in sections:
        arch = await _fetch(session, ArchitectureBlueprint, run_id)
        sec = _section("Architecture", getattr(arch, "content", None))
        if sec:
            output.append(sec)

    if "database_schema" in sections:
        db = await _fetch(session, DatabaseSchema, run_id)
        sec = _section("Database Schema", getattr(db, "content", None))
        if sec:
            output.append(sec)

    if "api_spec" in sections:
        api = await _fetch(session, APISpec, run_id)
        sec = _section("API Specification", getattr(api, "content", None))
        if sec:
            output.append(sec)

    if "diagram" in sections:
        diag = await _fetch(session, Diagram, run_id)
        sec = _section("Diagram", getattr(diag, "content", None))
        if sec:
            output.append(sec)

    if "scaling" in sections:
        scale = await _fetch(session, ScalingReport, run_id)
        sec = _section("Scaling", getattr(scale, "content", None))
        if sec:
            output.append(sec)

    if "mentor" in sections:
        result = await session.execute(
            select(MentorSession).where(MentorSession.design_run_id == run_id)
        )
        mentors = result.scalars().all()

        if mentors:
            text = "# Mentor Q&A\n"
            for m in mentors:
                text += f"\nQuestion:\n{m.question or ''}\n\nAnswer:\n{m.answer or ''}\n"
            output.append(text)

    return "\n".join(output)


async def generate_pdf_export(export_data: ExportPDFRequest, session: AsyncSession):

    run = await session.get(DesignRun, export_data.run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    design_request = await session.get(DesignRequest,run.design_request_id)

    if not design_request:
        raise HTTPException(status_code=404,detail="Design request not found")

    export_record = Export(
        user_id=design_request.user_id,
        design_run_id=run.id,
        export_type="pdf",
        status="generating",
        created_at=datetime.utcnow()
)

    session.add(export_record)
    await session.commit()
    await session.refresh(export_record)

    content = await build_export_content(
        export_data.run_id,
        export_data.sections,
        session
    )

    pdf_path = create_pdf_export(
        title=f"Architect AI Export {run.id}",
        graph_response={"content": content}
    )

    export_record.status = "completed"
    export_record.file_path = str(pdf_path)
    export_record.download_url = (f"/exports/{export_record.id}/download")
    export_record.completed_at = datetime.utcnow()

    session.add(export_record)
    await session.commit()
    await session.refresh(export_record)

    return {
        "export_id": export_record.id,
        "status": export_record.status,
        "download_url": export_record.download_url
    }


async def generate_markdown_export(export_data: ExportMarkdownRequest, session: AsyncSession):

    run = await session.get(
    DesignRun,
    export_data.run_id
)

    if not run:
        raise HTTPException(
            status_code=404,
            detail="Run not found")

    design_request = await session.get(
    DesignRequest,
    run.design_request_id)

    if not design_request:
        raise HTTPException(status_code=404,detail="Design request not found")

    export_record = Export(
        user_id=design_request.user_id,
        design_run_id=run.id,
        export_type="markdown",
        status="generating",
        expires_at=datetime.utcnow() + timedelta(days=1),
        created_at=datetime.utcnow())

    session.add(export_record)
    await session.commit()
    await session.refresh(export_record)

    content = await build_export_content(
        export_data.run_id,
        export_data.sections,
        session
    )

    md_path = create_markdown_export(
        title=f"Architect AI Export {export_data.run_id}",
        graph_response={"content": content}
    )

    export_record.status = "ready"
    export_record.file_path = str(md_path)
    export_record.download_url = (f"/exports/{export_record.id}/download")
    export_record.completed_at = datetime.utcnow()

    session.add(export_record)
    await session.commit()
    await session.refresh(export_record)

    return {
        "export_id": export_record.id,
        "status": export_record.status,
        "download_url": export_record.download_url,
        "markdown_content": content
    }


async def get_export_status(
    export_id: str,
    session: AsyncSession
):

    export_record = await session.get(
        Export,
        export_id
    )

    if not export_record:
        raise HTTPException(
            status_code=404,
            detail="Export not found"
        )

    return {
        "export_id": export_record.id,
        "status": export_record.status,
        "file_path": export_record.file_path,
        "download_url": export_record.download_url,
        "created_at": export_record.created_at,
        "completed_at": export_record.completed_at,
        "expires_at": export_record.expires_at
    }


def export_run_artifacts(run_id: str, export_type: str):

    artifacts = get_artifacts_by_run(run_id)

    graph_response = {a.artifact_type: a.content for a in artifacts}

    title = f"Architect AI Export {run_id}"

    if export_type == "md":
        file_path = create_markdown_export(title, graph_response)
    else:
        file_path = create_pdf_export(title, graph_response)

    return {
        "run_id": run_id,
        "export_type": export_type,
        "file_path": str(file_path)
    }