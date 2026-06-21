from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from core.security import get_current_user
from models.export import Export
from schemas.export import ExportPDFRequest, ExportMarkdownRequest
from services.export_service import (
    generate_markdown_export,
    generate_pdf_export,
    get_export_status
)

exports_router = APIRouter()

EXPORT_DIR = Path("artifacts/exports")


@exports_router.post("/pdf")
async def export_pdf(
    export_data: ExportPDFRequest,
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    result = await generate_pdf_export(export_data, session)

    return {
        "message": "PDF export started",
        "data": result
    }


@exports_router.post("/markdown")
async def export_markdown(
    export_data: ExportMarkdownRequest,
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    result = await generate_markdown_export(export_data, session)

    return {
        "message": "Markdown export created",
        "data": result
    }


@exports_router.get("/{export_id}")
async def get_export(
    export_id: str,
    session: AsyncSession = Depends(get_session)
):

    return await get_export_status(
        export_id,
        session
    )


@exports_router.get("/{export_id}/download")
async def download_export(
    export_id: str,
    session: AsyncSession = Depends(get_session)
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

    if not export_record.file_path:
        raise HTTPException(
            status_code=404,
            detail="No exported file"
        )

    file_path = Path(export_record.file_path)

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Export file not found"
        )

    return FileResponse(
        path=str(file_path),
        filename=file_path.name
    )