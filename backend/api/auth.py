from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from schemas.auth import UserRegister
from services.auth_service import register_user, login_user
from core.security import get_current_user
from models.user import User

auth_router = APIRouter()


@auth_router.post("/register")
async def register(
    user_data: UserRegister,
    session: AsyncSession = Depends(get_session)
):

    try:
        user = await register_user(user_data, session)

        return {
            "message": "User Registered Successfully",
            "status": "success",
            "data": {
                "id": str(user.id),
                "email": user.email,
                "username": user.username
            }
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@auth_router.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: AsyncSession = Depends(get_session)
):

    try:
        token_data = await login_user(
            email=form_data.username,
            password=form_data.password,
            session=session
        )

        return {
            "access_token": token_data["access_token"],
            "token_type": token_data["token_type"],
            "expires_in": token_data.get("expires_in")
        }

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )


@auth_router.get("/me")
async def get_me(
    current_user: User = Depends(get_current_user)
):

    return {
        "message": "Current user retrieved successfully",
        "status": "success",
        "data": {
            "id": str(current_user.id),
            "email": current_user.email,
            "username": current_user.username,
        }
    }


