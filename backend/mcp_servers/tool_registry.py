import sys


MCP_SERVERS = {
    "mermaid_server": {
        "command": sys.executable,
        "args": [
            "-m",
            "mcp_servers.servers.mermaid_server"
        ],
        "transport": "stdio"
    }
}


MCP_TOOLS = {
    "mermaid_server": [
        "validate_mermaid",
        "fix_mermaid"
    ]
}