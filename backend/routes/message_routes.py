from fastapi import APIRouter

from api.messages import (
    get_messages
)

message_routes = APIRouter()

message_routes.add_api_route(
    "/{conversation_id}/messages",
    get_messages,
    methods=["GET"]
)