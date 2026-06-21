import json


def normalize_architecture(architecture_str: str):
    """
    Convert raw architecture JSON string → dict safely
    """
    try:
        if isinstance(architecture_str, dict):
            return architecture_str

        return json.loads(architecture_str)
    except Exception:
        return {}


def build_diagram_context(arch: dict, db: dict):
    """
    Extract clean graph-ready structure from architecture + DB schema
    """

    services = [
        s.get("name", "").replace(" ", "")
        for s in arch.get("services", [])
    ]

    databases = [
        t.get("name", "").replace(" ", "")
        for t in db.get("tables", [])
    ]

    queues = [
        q.get("name", "").replace(" ", "")
        for q in arch.get("queues", [])
    ]

    caches = [
        c.get("name", "").replace(" ", "")
        for c in arch.get("caches", [])
    ]

    return {
        "services": services,
        "databases": databases,
        "queues": queues,
        "caches": caches
    }