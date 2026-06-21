from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

from core.config import settings


checkpointer_persist = None

checkpointer_cm = None


async def init_checkpointer():

    """
    Initialize AsyncPostgresSaver correctly.
    """

    global checkpointer_persist
    global checkpointer_cm

    checkpointer_cm = (
        AsyncPostgresSaver.from_conn_string(
            settings.CHECKPOINTER_DB_URI
        )
    )

    checkpointer_persist = (
        await checkpointer_cm.__aenter__()
    )

    return checkpointer_persist


async def close_checkpointer():

    """
    Graceful shutdown.
    """

    global checkpointer_cm

    if checkpointer_cm is not None:

        await checkpointer_cm.__aexit__(
            None,
            None,
            None
        )


def get_checkpointer():

    """
    Return active runtime checkpointer.
    """

    if checkpointer_persist is None:

        raise RuntimeError(
            "Checkpointer has not been initialized."
        )

    return checkpointer_persist


