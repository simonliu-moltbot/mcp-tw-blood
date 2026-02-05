import sys
import os
import asyncio
from typing import Any
from mcp.server.models import InitializationOptions
from mcp.server import Notification, Server
from mcp.server.stdio import stdio_server
import mcp.types as types

# Import Hack
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from logic import fetch_blood_inventory, fetch_latest_news
except ImportError as e:
    sys.stderr.write(f"Error importing logic: {e}\n")
    def fetch_blood_inventory(): return {"error": "Logic module not found"}
    def fetch_latest_news(): return [{"error": "Logic module not found"}]

server = Server("mcp-tw-blood")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available blood inventory tools."""
    return [
        types.Tool(
            name="get_blood_inventory",
            description="查詢全台各捐血中心各血型的即時庫存狀態 (台北、新竹、台中、台南、高雄、花蓮)。",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        types.Tool(
            name="get_blood_news",
            description="獲取台灣血液基金會的最新消息、活動公告及新聞稿。",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
    ]

@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """Handle tool calls for blood inventory and news."""
    try:
        if name == "get_blood_inventory":
            data = fetch_blood_inventory()
            return [types.TextContent(type="text", text=str(data))]
        elif name == "get_blood_news":
            data = fetch_latest_news()
            return [types.TextContent(type="text", text=str(data))]
        else:
            raise ValueError(f"Unknown tool: {name}")
    except Exception as e:
        sys.stderr.write(f"Tool execution error: {e}\n")
        return [types.TextContent(type="text", text=f"Error: {str(e)}")]

async def main():
    # Run the server using stdin/stdout streams
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="mcp-tw-blood",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=Notification(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        sys.stderr.write(f"Fatal error: {e}\n")
        sys.exit(1)
