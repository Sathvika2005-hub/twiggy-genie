import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER_PATH = (
    Path(__file__).resolve().parent
    / "mcp_server"
    / "server.py"
)


async def call_mcp_tool(tool_name, arguments=None):
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments=arguments or {}
            )

            return [
                item.model_dump()
                for item in result.content
                if hasattr(item, "model_dump")
            ]