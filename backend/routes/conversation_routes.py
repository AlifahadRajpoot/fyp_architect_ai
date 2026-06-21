from fastapi import APIRouter

from api.conversations import (
    create_new_conversation,
    get_all_conversations,
    get_conversation,
    update_existing_conversation,
    remove_conversation
)

conversation_routes = APIRouter()

conversation_routes.add_api_route(
    "/create",
    create_new_conversation,
    methods=["POST"]
)

conversation_routes.add_api_route(
    "/all",
    get_all_conversations,
    methods=["GET"]
)

conversation_routes.add_api_route(
    "/{conversation_id}",
    get_conversation,
    methods=["GET"]
)

conversation_routes.add_api_route(
    "/{conversation_id}/update",
    update_existing_conversation,
    methods=["PUT"]
)

conversation_routes.add_api_route(
    "/{conversation_id}/delete",
    remove_conversation,
    methods=["DELETE"]
)