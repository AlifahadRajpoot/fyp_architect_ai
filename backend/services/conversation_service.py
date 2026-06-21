from uuid import uuid4
from datetime import datetime

from fastapi import HTTPException
from sqlalchemy import select
from sqlmodel.ext.asyncio.session import AsyncSession

from models.user import User
from models.conversation import Conversation
from models.message import Message

from memory.conversation_store import (
    create_conversation as store_conversation,
    get_user_conversations as retrieve_user_conversations,
    get_conversation_by_id as retrieve_conversation,
    delete_conversation as remove_conversation
)

from schemas.conversation import (
    ConversationCreate,
    ConversationUpdate
)


async def create_conversation(
    conversation_data: ConversationCreate,
    current_user: User,
    session: AsyncSession
):

    new_conversation = Conversation(
        user_id=current_user.id,
        thread_id=uuid4(),   
        title=conversation_data.title,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )

    conversation = await store_conversation(new_conversation, session)
    return conversation


async def get_user_conversations(current_user: User, session: AsyncSession):
    return await retrieve_user_conversations(current_user.id, session)


async def get_conversation_by_id(
    conversation_id: str,
    current_user: User,
    session: AsyncSession
):

    conversation = await retrieve_conversation(conversation_id, session)

    if not conversation:
        raise HTTPException(404, "Conversation not found")

    if str(conversation.user_id) != str(current_user.id):
        raise HTTPException(403, "Access denied")

    return conversation


async def update_conversation(
    conversation_id: str,
    conversation_data: ConversationUpdate,
    current_user: User,
    session: AsyncSession
):

    conversation = await retrieve_conversation(conversation_id, session)

    if not conversation:
        raise HTTPException(404, "Conversation not found")

    if str(conversation.user_id) != str(current_user.id):
        raise HTTPException(403, "Access denied")

    conversation.title = conversation_data.title
    conversation.updated_at = datetime.utcnow()   

    session.add(conversation)
    await session.commit()
    await session.refresh(conversation)

    return conversation


async def delete_conversation(
    conversation_id: str,
    current_user: User,
    session: AsyncSession
):

    conversation = await retrieve_conversation(conversation_id, session)

    if not conversation:
        raise HTTPException(404, "Conversation not found")

    if str(conversation.user_id) != str(current_user.id):
        raise HTTPException(403, "Access denied")

    conversation.updated_at = datetime.utcnow()  

    deleted = await remove_conversation(conversation, session)
    return deleted


async def get_conversation_messages(
    conversation_id: str,
    current_user: User,
    session: AsyncSession
):

    conversation = await retrieve_conversation(conversation_id, session)

    if not conversation:
        raise HTTPException(404, "Conversation not found")

    if str(conversation.user_id) != str(current_user.id):
        raise HTTPException(403, "Access denied")

    result = await session.execute(
        select(Message)
        .where(Message.conversation_id == conversation.id)
        .order_by(Message.created_at.asc())   
    )

    messages = result.scalars().all()
    return messages