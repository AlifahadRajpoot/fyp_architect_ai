from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from core.security import get_current_user

from schemas.conversation import ConversationCreate, ConversationUpdate
from services.conversation_service import (
    create_conversation,
    get_user_conversations,
    get_conversation_by_id,
    update_conversation,
    delete_conversation
)

conversation_router = APIRouter()


@conversation_router.post("/create")
async def create_new_conversation(
    conversation_data: ConversationCreate,
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    conversation = await create_conversation(conversation_data, current_user, session)

    return {"message": "Conversation created", "data": conversation}


@conversation_router.get("/all")
async def get_all_conversations(
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    data = await get_user_conversations(current_user, session)
    return {"message": "Conversations fetched", "data": data}


@conversation_router.get("/{conversation_id}")
async def get_conversation(
    conversation_id: str,
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    data = await get_conversation_by_id(conversation_id, current_user, session)
    return {"message": "Conversation fetched", "data": data}


@conversation_router.put("/{conversation_id}")
async def update_existing_conversation(
    conversation_id: str,
    conversation_data: ConversationUpdate,
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    data = await update_conversation(conversation_id, conversation_data, current_user, session)
    return {"message": "Conversation updated", "data": data}


@conversation_router.delete("/{conversation_id}")
async def remove_conversation_endpoint(
    conversation_id: str,
    current_user=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    data = await delete_conversation(conversation_id, current_user, session)
    return {"message": "Conversation deleted", "data": data}