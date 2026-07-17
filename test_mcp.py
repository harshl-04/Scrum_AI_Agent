import asyncio

from services.mcp_client import initialize_mcp


async def main():

    await initialize_mcp()


asyncio.run(main())