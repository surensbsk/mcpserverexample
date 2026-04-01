#server.py
from mcp.server.fastmcp import FastMCP

#create an MCP server

mcp = FastMCP("Demo")

# add math tool

@mcp.tool()
def add(a: int, b:int) ->int:
    """
    Add two numbers
    """
    return a + b

@mcp.tool()
def multiplication(a:int, b:int) ->int:
    """
    Multiply two numbers
    """
    return a * b

