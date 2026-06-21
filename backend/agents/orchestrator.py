
VALID_NODES = {
    "requirements_node",
    "architecture_node",
    "database_node",
    "api_node",
    "diagram_node",
    "scaling_node",
    "reviewer_node"
}


DEFAULT_FULL_FLOW = [
    "requirements_node",
    "architecture_node",
    "database_node",
    "api_node",
    "diagram_node",
    "scaling_node",
    "reviewer_node"
]


REFINE_MAP = {
    "requirements": DEFAULT_FULL_FLOW,

    "architecture": [
        "architecture_node",
        "database_node",
        "api_node",
        "diagram_node",
        "scaling_node",
        "reviewer_node"
    ],

    "database": [
        "database_node",
        "api_node",
        "reviewer_node"
    ],

    "api": [
        "api_node",
        "reviewer_node"
    ],

    "diagram": [
        "diagram_node",
        "reviewer_node"
    ],

    "scaling": [
        "scaling_node",
        "reviewer_node"
    ]
}


async def run_orchestrator_agent(
    prompt: str,
    request_type: str,
    refine_section: str | None = None
):

    execution_plan = []

    request_type = (request_type or "").lower()



    if request_type == "initial":
        execution_plan = DEFAULT_FULL_FLOW


    elif request_type == "refine":

        if refine_section in REFINE_MAP:
            execution_plan = REFINE_MAP[refine_section]
        else:
            execution_plan = ["reviewer_node"]


    elif request_type == "regenerate":

        if refine_section and f"{refine_section}_node" in VALID_NODES:
            execution_plan = [
                f"{refine_section}_node",
                "reviewer_node"
            ]
        else:
            execution_plan = ["reviewer_node"]


    else:
        execution_plan = DEFAULT_FULL_FLOW


    execution_plan = [
        node for node in execution_plan
        if node in VALID_NODES
    ]

    return {
        "execution_plan": execution_plan,
        "run_status": "in_progress"
    }



