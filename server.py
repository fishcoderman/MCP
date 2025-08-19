# server.py
from fastmcp import FastMCP

mcp = FastMCP(name="My First MCP Server")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Adds two integers."""
    return a + b

@mcp.resource("resource://config")
def config() -> dict:
    """返回配置数据字典。"""
    return {"version": "1.0", "author": "MyTeam"}

@mcp.tool()
def greet(name: str) -> str:
    """为指定名字生成问候语"""
    return f"Hello, {name}! Welcome to the MCP server."

if __name__ == "__main__":
    mcp.run()
