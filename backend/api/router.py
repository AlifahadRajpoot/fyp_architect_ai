from fastapi import APIRouter

from api.auth import auth_router
from api.users import users_router
from api.conversations import conversation_router
from api.messages import messages_router
from api.design import design_router
from api.runs import runs_router
from api.artifacts import artifacts_router
from api.mentor import mentor_router
from api.exports import exports_router
from api.health import health_router

api_router = APIRouter()

api_router.include_router(
    auth_router,
    prefix="/auth",
    tags=["Auth"]
)

api_router.include_router(
    users_router,
    prefix="/users",
    tags=["Users"]
)

api_router.include_router(
    conversation_router,
    prefix="/conversations",
    tags=["Conversations"]
)

api_router.include_router(
    messages_router,
    prefix="/messages",
    tags=["Messages"]
)

api_router.include_router(
    design_router,
    prefix="/design",
    tags=["Design"]
)

api_router.include_router(
    runs_router,
    prefix="/runs",
    tags=["Runs"]
)

api_router.include_router(
    artifacts_router,
    prefix="/artifacts",
    tags=["Artifacts"]
)

api_router.include_router(
    mentor_router,
    prefix="/mentor",
    tags=["Mentor"]
)

api_router.include_router(
    exports_router,
    prefix="/exports",
    tags=["Exports"]
)

api_router.include_router(
    health_router,
    prefix="/health",
    tags=["Health"]
)