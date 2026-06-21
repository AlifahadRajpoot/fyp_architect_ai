
from fastapi import APIRouter

from api.design import (
    submit_design,
    refine_design,
    regenerate_design,
    get_example_prompts
)

design_routes = APIRouter()

design_routes.add_api_route(
    "/submit",
    submit_design,
    methods=["POST"]
)

design_routes.add_api_route(
    "/refine",
    refine_design,
    methods=["POST"]
)

design_routes.add_api_route(
    "/regenerate",
    regenerate_design,
    methods=["POST"]
)

design_routes.add_api_route(
    "/example-prompts",
    get_example_prompts,
    methods=["GET"]
)