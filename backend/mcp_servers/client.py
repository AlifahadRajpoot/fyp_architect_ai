from langchain_mcp_adapters.client import MultiServerMCPClient
from mcp_servers.tool_registry import MCP_SERVERS
import logging

logger = logging.getLogger(__name__)

client = None
tools = None


async def connect_servers():
    global client, tools

    if tools is not None:
        return tools

    try:
        print("CONNECTING MCP CLOUD...")

        client = MultiServerMCPClient(MCP_SERVERS)

        all_tools = await client.get_tools()

        if all_tools:
            tools = [t for t in all_tools if hasattr(t, "name")]
            print("MCP LOADED:", [t.name for t in tools])
        else:
            logger.warning("MCP returned no tools, continuing without MCP")
            tools = []

    except Exception as e:
        logger.exception("FULL MCP ERROR")
        tools = []          
        client = None       
        raise e           


async def get_tools():
    global tools

    if tools is None:
        await connect_servers()

    return tools


async def get_client():
    global client

    if client is None:
        await connect_servers()

    return client




