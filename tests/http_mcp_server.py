"""Tiny streamable-HTTP MCP server used by test_http_transport.py. Usage: python tests/http_mcp_server.py <port>"""
import sys
from mcp.server.fastmcp import FastMCP

m = FastMCP("t", port=int(sys.argv[1]))


@m.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@m.tool()
def createThing(name: str) -> str:
    """Create a thing."""
    return name


m.run(transport="streamable-http")
