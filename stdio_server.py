from fastmcp import FastMCP

mcp = FastMCP("Example MCP Server")


@mcp.tool
def greet(name: str) -> str:
    """Greet someone by name"""
    return f"Hello, {name}!"


@mcp.tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b


@mcp.tool
def get_server_info() -> dict:
    """Get information about the server"""
    return {
        "name": "Example MCP Server",
        "version": "1.0.0",
        "tools": ["greet", "add_numbers", "get_server_info"],
    }


if __name__ == "__main__":
    # mcp.run(transport="stdio")，使用标准输入输出传输 (默认)
    mcp.run()
