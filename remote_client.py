import asyncio
from fastmcp import Client


async def main():
    # Connect to remote server via HTTP
    client = Client("http://localhost:8002/mcp")

    try:
        async with client:
            print("Connected to remote MCP server at localhost:8000")
            print("-" * 50)

            # Test get_current_time tool
            print("Getting current time from remote server...")
            time_result = await client.call_tool("get_current_time", {})
            print(f"Remote server time: {time_result}")
            print()

            # Test get_weather tool
            print("Getting weather for New York...")
            weather_result = await client.call_tool("get_weather", {"city": "New York"})
            print(f"Weather data: {weather_result}")
            print()

            # Test calculate_distance tool
            print("Calculating distance between NYC and LA...")
            distance_result = await client.call_tool(
                "calculate_distance",
                {
                    "lat1": 40.7128,  # NYC latitude
                    "lon1": -74.0060,  # NYC longitude
                    "lat2": 34.0522,  # LA latitude
                    "lon2": -118.2437,  # LA longitude
                },
            )
            print(f"Distance: {distance_result} km")

    except Exception as e:
        print(f"Error connecting to remote server: {e}")
        print("Make sure the remote server is running with: python remote_server.py")


if __name__ == "__main__":
    asyncio.run(main())
