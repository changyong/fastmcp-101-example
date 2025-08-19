from fastmcp import FastMCP
import datetime
import json

mcp = FastMCP("Remote Weather Server")


@mcp.tool
def get_current_time() -> str:
    """Get the current time"""
    return datetime.datetime.now().isoformat()


@mcp.tool
def get_weather(city: str) -> dict:
    """Get mock weather data for a city"""
    # Mock weather data - in real implementation, you'd call a weather API
    weather_data = {
        "city": city,
        "temperature": 22,
        "condition": "sunny",
        "humidity": 65,
        "timestamp": datetime.datetime.now().isoformat(),
    }
    return weather_data


@mcp.tool
def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate distance between two coordinates (simplified)"""
    # Simplified distance calculation for demo
    import math

    # Convert to radians
    lat1_r = math.radians(lat1)
    lon1_r = math.radians(lon1)
    lat2_r = math.radians(lat2)
    lon2_r = math.radians(lon2)

    # Haversine formula (simplified)
    dlat = lat2_r - lat1_r
    dlon = lon2_r - lon1_r

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1_r) * math.cos(lat2_r) * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.asin(math.sqrt(a))

    # Earth radius in kilometers
    r = 6371

    return c * r


if __name__ == "__main__":
    print("Starting Remote Weather Server on port 8001...")
    mcp.run(transport="http", host="0.0.0.0", port=8002)
