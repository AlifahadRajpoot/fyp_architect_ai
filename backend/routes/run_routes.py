from fastapi import APIRouter

from api.runs import (
    get_run,get_status
)

run_routes = APIRouter()

run_routes.add_api_route(
    "/{run_id}",
    get_run,
    methods=["GET"]
)
run_routes.add_api_route(
    "/{run_id}/status",
    get_status,
    methods=["GET"]
)