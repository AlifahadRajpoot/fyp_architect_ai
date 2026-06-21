from langgraph.graph.state import CompiledStateGraph


async def build_thread_config(
    thread_id: str
):

    return {
        "configurable": {
            "thread_id": thread_id
        }
    }


async def get_checkpoint_state(
    graph: CompiledStateGraph,
    thread_id: str
):

    state = await graph.aget_state(
        {
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    return state


async def get_checkpoint_values(
    graph: CompiledStateGraph,
    thread_id: str
):

    state = await get_checkpoint_state(
        graph,
        thread_id
    )

    if not state:
        return {}

    values = state.values

    return values


async def restore_graph_state(
    graph: CompiledStateGraph,
    thread_id: str
):

    values = await get_checkpoint_values(
        graph,
        thread_id
    )

    return {
        "thread_id": thread_id,
        "values": values
    }


async def extract_artifacts_from_state(
    graph: CompiledStateGraph,
    thread_id: str
):

    values = await get_checkpoint_values(
        graph,
        thread_id
    )

    return {
        "requirements": values.get("requirements", ""),
        "architecture": values.get("architecture", ""),
        "database_schema": values.get("database_schema", ""),
        "api_spec": values.get("api_spec", ""),
        "diagram": values.get("diagram", ""),
        "scaling": values.get("scaling", ""),
        "review": values.get("review", "")
    }




