from graph.runner import get_graph

from checkpointer.checkpoint_utils import (
    get_checkpoint_values,
    extract_artifacts_from_state
)


async def load_thread_memory(
    thread_id: str
):

    values = await get_checkpoint_values(
        get_graph,
        thread_id
    )

    return values


async def load_thread_artifacts(
    thread_id: str
):

    artifacts = await extract_artifacts_from_state(
        get_graph,
        thread_id
    )

    return artifacts


async def build_mentor_context(
    thread_id: str
):

    artifacts = await load_thread_artifacts(thread_id)

    context = f"""
    Requirements:
    {artifacts.get('requirements', '')}

    Architecture:
    {artifacts.get('architecture', '')}

    Database Schema:
    {artifacts.get('database_schema', '')}

    API Specification:
    {artifacts.get('api_spec', '')}

    Diagram:
    {artifacts.get('diagram', '')}

    Scaling:
    {artifacts.get('scaling', '')}

    Review:
    {artifacts.get('review', '')}
    """

    return context


