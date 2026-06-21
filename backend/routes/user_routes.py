from fastapi import APIRouter

from api.users import (
    profile,
    get_user,
    remove_user
)

user_routes = APIRouter()

user_routes.add_api_route(
    "/profile",
    profile,
    methods=["GET"]
)

user_routes.add_api_route(
    "/{user_id}",
    get_user,
    methods=["GET"]
)

user_routes.add_api_route(
    "/{user_id}",
    remove_user,
    methods=["DELETE"]
)