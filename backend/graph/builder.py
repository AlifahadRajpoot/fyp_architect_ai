from langgraph.graph import (
    StateGraph,
    START,
    END
)

from graph.state import ArchitectState

from graph.nodes import (
    orchestrator_node,
    requirements_node,
    architecture_node,
    database_node,
    api_node,
    diagram_node,
    scaling_node,
    reviewer_node,
    compress_state_node,
    cleanup_node
)

from graph.edges import (
    route_after_orchestrator,
    route_after_requirements,
    route_after_architecture,
    route_after_database,
    route_after_api,
    route_after_diagram,
    route_after_scaling,
    route_after_reviewer
)



builder = StateGraph(ArchitectState)



builder.add_node(
    "orchestrator_node",
    orchestrator_node
)

builder.add_node(
    "requirements_node",
    requirements_node
)

builder.add_node(
    "architecture_node",
    architecture_node
)

builder.add_node(
    "database_node",
    database_node
)

builder.add_node(
    "api_node",
    api_node
)

builder.add_node(
    "diagram_node",
    diagram_node
)

builder.add_node(
    "scaling_node",
    scaling_node
)

builder.add_node(
    "compress_state_node",
    compress_state_node
)

builder.add_node(
    "reviewer_node",
    reviewer_node
)

builder.add_node(
    "cleanup_node",
    cleanup_node
)


builder.add_edge(
    START,
    "orchestrator_node"
)


builder.add_conditional_edges(
    "orchestrator_node",
    route_after_orchestrator
)

builder.add_conditional_edges(
    "requirements_node",
    route_after_requirements
)

builder.add_conditional_edges(
    "architecture_node",
    route_after_architecture
)

builder.add_conditional_edges(
    "database_node",
    route_after_database
)

builder.add_conditional_edges(
    "api_node",
    route_after_api
)

builder.add_conditional_edges(
    "diagram_node",
    route_after_diagram
)

builder.add_conditional_edges(
    "scaling_node",
    route_after_scaling
)


builder.add_edge(
    "compress_state_node",
    "reviewer_node"
)


builder.add_conditional_edges(
    "reviewer_node",
    route_after_reviewer
)


builder.add_edge(
    "cleanup_node",
    END
)





