from graph.builder import builder
from checkpointer.pg_checkpointer import get_checkpointer

import logging

logger = logging.getLogger(__name__)


_graph = None


def get_graph():

    global _graph

    if _graph is not None:
        return _graph

    try:
        checkpointer = get_checkpointer()

        logger.info(f"CHECKPOINTER TYPE: {type(checkpointer)}")

        _graph = builder.compile(
            checkpointer=checkpointer
        )

        return _graph

    except Exception as e:
        logger.exception("Graph Compile Error")
        raise


async def run_graph(
    initial_state: dict,
    thread_id: str
):

    graph = get_graph()

    run_id = initial_state.get("run_id")

    if not run_id:
        raise ValueError("run_id is required in initial_state")

    try:
        async for event in graph.astream(
            initial_state,
            config={
                "configurable": {
                    "thread_id": thread_id,
                    "run_id": run_id
                }
            },
            stream_mode="updates"
        ):
            yield {
                "run_id": run_id,
                "event": event,
                "status": "running"
            }

        yield {
            "run_id": run_id,
            "event": {},
            "status": "completed"
        }

    except Exception as e:

        logger.exception("Graph execution failed")

        yield {
            "run_id": run_id,
            "event": {
                "error": str(e)
            },
            "status": "failed"
        }




