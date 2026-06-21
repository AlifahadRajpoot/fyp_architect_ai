from fastapi import status, HTTPException
from datetime import timedelta
from sqlalchemy import select

from models.user import User
from schemas.auth import UserRegister
from core.security import (
    get_password_hash,
    verify_password,
    create_access_token
)
from core.config import settings



async def register_user(user_data: UserRegister, session):

    query = select(User).where(
        (User.email == user_data.email) |
        (User.username == user_data.username)
    )

    result = await session.execute(query)
    exist_user = result.scalar_one_or_none()

    if exist_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists"
        )

    hashed_password = get_password_hash(user_data.password)

    new_user = User(
        email=user_data.email.strip().lower(),
        username=user_data.username.strip(),
        hashed_password=hashed_password
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)

    return new_user



async def login_user(email: str, password: str, session):

    query = select(User).where(
        User.email == email.strip().lower()
    )

    result = await session.execute(query)
    user = result.scalar_one_or_none()

    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    token = create_access_token(
        data={"sub": user.email},
        expires_delta=timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES
    }

