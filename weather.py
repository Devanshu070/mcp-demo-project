from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather for a city"""
    return "The Weather in Delhi is rainy"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")