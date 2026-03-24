"""MCP Server with example tools.

Replace these example tools with your own. Each tool needs:
1. Type hints on all parameters
2. A docstring that tells Claude WHEN and HOW to use the tool
3. The @server.tool() decorator
"""

from mcp.server.fastmcp import FastMCP

# Create the MCP server
# Change the name to match your server's purpose
server = FastMCP("my-mcp-server")


@server.tool()
async def hello(name: str) -> str:
    """Say hello to someone. Use this when the user wants to greet someone by name."""
    return f"Hello, {name}!"


@server.tool()
async def add_numbers(a: float, b: float) -> str:
    """Add two numbers together. Use when the user needs basic arithmetic."""
    result = a + b
    return f"{a} + {b} = {result}"


@server.tool()
async def search_items(query: str, max_results: int = 5) -> str:
    """Search for items by keyword. Returns up to max_results matching items.

    Use when the user wants to find something in the collection.
    """
    # Replace this with your actual search logic
    # Example: query a database, call an API, search files, etc.
    placeholder_results = [
        {"id": i, "name": f"Result {i} for '{query}'", "score": round(1.0 - i * 0.1, 2)}
        for i in range(1, min(max_results + 1, 6))
    ]

    if not placeholder_results:
        return f"No results found for '{query}'"

    lines = [f"Found {len(placeholder_results)} results for '{query}':\n"]
    for item in placeholder_results:
        lines.append(f"  [{item['id']}] {item['name']} (relevance: {item['score']})")

    return "\n".join(lines)


def main() -> None:
    """Run the MCP server."""
    server.run()
