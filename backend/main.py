
from api.health import health_router
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from db.session import create_db_and_tables
from db.base import *

from api.auth import auth_router
from api.users import users_router
from api.conversations import conversation_router
from api.design import design_router
from api.runs import runs_router
from api.artifacts import artifacts_router
from api.mentor import mentor_router
from api.exports import exports_router
from api.messages import messages_router

from checkpointer.pg_checkpointer import (
    init_checkpointer,close_checkpointer
)

@asynccontextmanager
async def lifespan(app: FastAPI):

    await create_db_and_tables()  

    await init_checkpointer()

    yield

    await close_checkpointer()

app = FastAPI(
    title="Architect AI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)

app.include_router(
    users_router,
    prefix="/users",
    tags=["Users"]
)

app.include_router(
    conversation_router,
    prefix="/conversations",
    tags=["Conversations"]
)

app.include_router(
    messages_router,
    prefix="/conversations",
    tags=["Messages"]
)

app.include_router(
    design_router,
    prefix="/design",
    tags=["Design"]
)

app.include_router(
    runs_router,
    prefix="/runs",
    tags=["Runs"]
)

app.include_router(
    artifacts_router,
    prefix="/artifacts",
    tags=["Artifacts"]
)

app.include_router(
    mentor_router,
    prefix="/mentor",
    tags=["Mentor"]
)

app.include_router(
    exports_router,
    prefix="/exports",
    tags=["Exports"]
)

@app.get("/")
def root():

    """
    Health check endpoint.
    """

    return {
        "message": "Architect AI API running"
    }