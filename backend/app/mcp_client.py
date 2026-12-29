import sys
import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER_PATH = (
    Path(__file__).resolve().parent
    / "mcp_server"
    / "server.py"
)


async def connect_to_server():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.mcp_server.server"],
        env=None
    )

    return server_params


async def run_agent_session(user_query, system_prompt, client):

    server_params = await connect_to_server()

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Discover available MCP tools
            available_tools = await session.list_tools()

            # Send tools to the agent
            return await client(
                session,
                available_tools,
                user_query,
                system_prompt
            )