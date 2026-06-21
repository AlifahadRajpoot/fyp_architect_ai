from fastapi import APIRouter

from api.health import (
    health_check
)

health_routes = APIRouter()

health_routes.add_api_route(
    "/",
    health_check,
    methods=["GET"]
)