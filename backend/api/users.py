from fastapi import APIRouter, Depends, HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from core.security import get_current_user
from models.user import User

from services.user_service import (
    get_user_profile,
    get_user_by_id,
    delete_user
)

users_router = APIRouter()


@users_router.get("/profile")
async def profile(
    current_user: User = Depends(get_current_user)
):

    user = get_user_profile(current_user)

    return {
        "message": "User profile retrieved successfully",
        "status": "success",
        "data": {
            "id": str(user.id),
            "email": user.email,
            "username": user.username
        }
    }


@users_router.get("/{user_id}")
async def get_user(
    user_id: str,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    if current_user.id != user_id:
        raise HTTPException(
            status_code=403,
            detail="Not allowed to access this user"
        )

    user = await get_user_by_id(user_id, session)

    return {
        "message": "User retrieved successfully",
        "status": "success",
        "data": {
            "id": str(user.id),
            "email": user.email,
            "username": user.username
        }
    }


@users_router.delete("/{user_id}")
async def remove_user(
    user_id: str,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    if current_user.id != user_id:
        raise HTTPException(
            status_code=403,
            detail="Not allowed to delete this user"
        )

    user = await delete_user(user_id, session)

    return {
        "message": "User deleted successfully",
        "status": "success",
        "data": {
            "id": str(user.id),
            "deleted": True
        }
    }