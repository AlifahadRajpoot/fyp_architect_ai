from fastapi import APIRouter

from api.exports import (
    export_artifact,
    export_pdf,export_markdown,get_export,download_export
)

export_routes = APIRouter()

export_routes.add_api_route(
    "/pdf",
    export_pdf,
    methods=["POST"]
)

export_routes.add_api_route(
    "/markdown",
    export_markdown,
    methods=["POST"]
)

export_routes.add_api_route(
    "/{export_id}",
    get_export,
    methods=["GET"]
)

export_routes.add_api_route(
    "/{export_id}/download",
    download_export,
    methods=["GET"]
)
