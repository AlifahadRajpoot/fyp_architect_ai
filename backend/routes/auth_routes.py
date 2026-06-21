from fastapi import APIRouter

from api.auth import (
    register,
    login,
    get_me
)

auth_routes = APIRouter()

auth_routes.add_api_route(
    "/register",
    register,
    methods=["POST"]
)

auth_routes.add_api_route(
    "/login",
    login,
    methods=["POST"]
)

auth_routes.add_api_route(
    "/me",
    get_me,
    methods=["GET"]
)