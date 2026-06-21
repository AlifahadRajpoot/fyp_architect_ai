from fastapi import HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from models.user import User


def get_user_profile(current_user: User):
    return current_user



async def get_user_by_id(
    user_id: str,
    session: AsyncSession
):

    user = await session.get(User, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


async def delete_user(
    user_id: str,
    session: AsyncSession
):

    user = await session.get(User, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if hasattr(user, "is_deleted"):
        user.is_deleted = True
    else:
        raise HTTPException(
            status_code=400,
            detail="Soft delete not supported on this model"
        )

    session.add(user)
    await session.commit()
    await session.refresh(user)

    return user