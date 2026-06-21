from typing import Annotated, TypedDict, Optional, List, Dict, Any
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage


class ArchitectState(TypedDict, total=False):

    
    messages: Annotated[list[BaseMessage], add_messages]

    prompt: str
    request_type: str
    refine_section: Optional[str]

    execution_plan: List[str]
    execution_index: int

    run_id: str
    thread_id: str

    run_status: str

    started_at: str
    updated_at: str

    error_message: Optional[str]


    requirements: Dict[str, Any]
    architecture: str
    database_schema: str
    api_spec: str
    diagram: str
    scaling: str

    artifacts: Dict[str, Any]

    compressed_artifacts: Dict[str, Any]


    review: str
    review_passed: bool
    reviewer_feedback: str

    failed_node: str
    missing_fields: List[str]

    retry_count: int
    max_retries: int


    tool_calls: List[Dict[str, Any]]
    diagram_tool_result: Dict[str, Any]

    node_history: List[str]

