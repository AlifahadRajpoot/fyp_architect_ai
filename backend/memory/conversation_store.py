from sqlalchemy import select
from sqlmodel.ext.asyncio.session import AsyncSession
from models.conversation import Conversation


async def create_conversation(conversation: Conversation, session: AsyncSession):
    session.add(conversation)
    await session.commit()
    await session.refresh(conversation)
    return conversation


async def get_user_conversations(user_id: str, session: AsyncSession):

    result = await session.execute(
        select(Conversation).where(
            Conversation.user_id == user_id,
            Conversation.is_deleted == False
        )
    )
    return result.scalars().all()


async def get_conversation_by_id(conversation_id: str, session: AsyncSession):

    result = await session.execute(
        select(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.is_deleted == False
        )
    )
    return result.scalars().first()


async def delete_conversation(conversation: Conversation, session: AsyncSession):

    conversation.is_deleted = True
    session.add(conversation)

    await session.commit()
    await session.refresh(conversation)

    return conversation