from fastapi import APIRouter

from api.mentor import (
    ask_mentor,mentor_history
)

mentor_routes = APIRouter()

mentor_routes.add_api_route(
    "/ask",
    ask_mentor,
    methods=["POST"]
)

mentor_routes.add_api_route(
    "/history/{run_id}",
    mentor_history,
    methods=["GET"]
)