from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from db.session import get_session
from core.security import get_current_user
from models.user import User



def get_db(session: AsyncSession = Depends(get_session)) -> AsyncSession:
    return session



def get_authenticated_user(
    current_user: User = Depends(get_current_user)
) -> User:
    return current_user