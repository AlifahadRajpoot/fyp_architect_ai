def trim_tool_result(result: dict) -> dict:
    """
    Keep only lightweight tool metadata
    """
    if not result:
        return {}

    return {
        "tool": result.get("tool") or result.get("name"),
        "success": result.get("success", True),
        "summary": str(result.get("output") or result.get("content") or "")[:300]
    }


def limit_list_size(data: list, max_items: int = 10):
    """
    Prevent state explosion
    """
    if not isinstance(data, list):
        return []

    return data[-max_items:]

def trim_state(state: dict) -> dict:
    """
    Keep only critical state fields
    """

    allowed_keys = {
        "requirements",
        "architecture_decisions",
        "db_design",
        "api_design",
        "diagram_code",
        "scaling_notes",
        "review_notes",
        "review_passed",
        "retry_count",
        "retry_target",
        "run_status",
        "current_node",
        "error_log"
    }

    return {
        k: v
        for k, v in (state or {}).items()
        if k in allowed_keys and v is not None
    }

