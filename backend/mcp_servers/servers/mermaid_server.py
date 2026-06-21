from fastmcp import FastMCP
import traceback

from utils.mermaid import validate_mermaid_syntax, fix_mermaid_syntax

mcp = FastMCP(name="Mermaid MCP Server")


@mcp.tool()
def validate_mermaid(diagram: str):
    try:
        valid, errors = validate_mermaid_syntax(diagram)

        return {
            "valid": valid,
            "errors": errors
        }

    except Exception as e:
        return {"valid": False, "errors": [str(e)]}


@mcp.tool()
def fix_mermaid(diagram: str):
    try:
        fixed = fix_mermaid_syntax(diagram)
        return {"fixed_diagram": fixed}

    except Exception as e:
        return {"fixed_diagram": "", "error": str(e)}


if __name__ == "__main__":
    try:
        mcp.run(transport="stdio")
    except Exception as error:
        print("MCP SERVER ERROR:", str(error))
        traceback.print_exc()




