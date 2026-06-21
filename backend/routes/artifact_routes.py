from api.artifacts import get_by_type
from api.artifacts import get_all_artifacts
from api.artifacts import get_mentor_explanation
from fastapi import APIRouter

from api.artifacts import (
    get_all_artifacts,
    get_by_type
)

artifact_routes = APIRouter()

artifact_routes.add_api_route(
    "/{run_id}",
    get_all_artifacts,
    methods=["GET"]
)

artifact_routes.add_api_route(
    "/{run_id}/type/{artifact_type}",
    get_by_type,
    methods=["GET"]
)
