from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather for a given location"""
    return "It's always raining in California"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
    

