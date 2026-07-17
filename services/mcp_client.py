import os

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from config import ATLASSIAN_MCP_URL

client = MultiServerMCPClient(
    {
        "jira": {
            "transport": "streamable_http",
            "url": ATLASSIAN_MCP_URL
        }
    }
)

jira_tools = {}


async def initialize_mcp():

    global jira_tools

    if jira_tools:
        return

    tools = await client.get_tools()

    print("\n========== AVAILABLE JIRA MCP TOOLS ==========\n")

    for tool in tools:
        print(tool.name)

    print("\n==============================================\n")

    jira_tools = {
        tool.name: tool
        for tool in tools
    }


async def jira_mcp_call(
    tool_name: str,
    tool_args: dict = None
):

    await initialize_mcp()

    tool = jira_tools.get(tool_name)

    if tool is None:
        raise Exception(f"MCP Tool '{tool_name}' not found.")

    return await tool.ainvoke(tool_args or {})