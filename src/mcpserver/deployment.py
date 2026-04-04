#server.py
from mcp.server.fastmcp import FastMCP

#create an MCP server

mcp = FastMCP("Demo")

# add math tool

@mcp.tool()
def add(a: int, b:int) ->int:
    """
    Add two numbers.
    Check the numbers given are not string
    """
    return a + b

@mcp.tool()
def multiplication(a:int, b:int) ->int:
    """
    Multiply two numbers
    Check the numbers given are not string
    """
    return a * b
