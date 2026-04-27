from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Math")

@mcp.tool()
def add(a:int,b:int)->int:
    """_summary
    Addition of Two Numbers
    """
    return a+b

@mcp.tool()
def sub(a:int,b:int)->int:
    """_summary
    Subtraction of Two Numbers
    """
    return a-b

@mcp.tool()
def mul(a:int,b:int)->int:
    """_summary
    Multiplication of Two Numbers
    """
    return a*b

@mcp.tool()
def div(a:int,b:int)->int:
    """_summary
    Division of Two Numbers
    """
    return a/b

@mcp.tool()
def pow(a:int,b:int)->int:
    """_summary
    Power of Two Numbers
    """
    return a**b

@mcp.tool()
def sqrt(a:int)->int:
    """_summary
    Square Root of a Number
    """
    return a**0.5

@mcp.tool()
def mod(a:int,b:int)->float:
    """_summary
    Modulo of Two Numbers
    """
    return a%b

# The transport="stdio" arguement tell the server to:
# Use standard input/output (stdin/stdout) to recieve and respond to tool function calls
# This is the default transport method for MCP servers

if __name__ == "__main__":
    mcp.run(transport="stdio")