from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from core.security import get_current_user
from models.user import User
from services.conversation_service import get_conversation_messages

messages_router = APIRouter()


@messages_router.get("/{conversation_id}/messages")
async def get_messages(
    conversation_id: str,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    messages = await get_conversation_messages(
        conversation_id,
        current_user,
        session
    )

    return {
        "message": "Messages retrieved successfully",
        "status": "success",
        "data": messages
    }