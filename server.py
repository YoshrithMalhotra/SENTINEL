from mcp.server.mcpserver import MCPServer

mcp = MCPServer("SENTINEL")


@mcp.tool()
def health_check() -> str:
    """Check whether the SENTINEL server is operational."""
    return "SENTINEL is online."


if __name__ == "__main__":
    mcp.run(transport="stdio")
    