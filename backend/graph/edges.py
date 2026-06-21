from langgraph.graph import END


MAX_RETRIES = 2



def route_after_orchestrator(state):

    execution_plan = state.get(
        "execution_plan",
        []
    )

    if not execution_plan:
        return END

    return execution_plan[0]




def route_after_requirements(state):

    if state.get("run_status") == "failed":
        return END

    return "architecture_node"



def route_after_architecture(state):

    if state.get("run_status") == "failed":
        return END

    return "database_node"



def route_after_database(state):

    if state.get("run_status") == "failed":
        return END

    return "api_node"



def route_after_api(state):

    if state.get("run_status") == "failed":
        return END

    return "diagram_node"



def route_after_diagram(state):

    if state.get("run_status") == "failed":
        return END

    return "scaling_node"


def route_after_scaling(state):

    if state.get("run_status") == "failed":
        return END

    return "compress_state_node"



def route_after_reviewer(state):

    review_passed = state.get(
        "review_passed",
        False
    )

    retry_count = state.get(
        "retry_count",
        0
    )

    failed_node = state.get(
        "failed_node",
        ""
    )



    if review_passed:
        return "cleanup_node"

    

    if retry_count >= MAX_RETRIES:

        return "cleanup_node"



    retry_routes = {

        "requirements_node":
            "requirements_node",

        "architecture_node":
            "architecture_node",

        "database_node":
            "database_node",

        "api_node":
            "api_node",

        "diagram_node":
            "diagram_node",

        "scaling_node":
            "scaling_node",
    }

    return retry_routes.get(
        failed_node,
        "cleanup_node"
    )


