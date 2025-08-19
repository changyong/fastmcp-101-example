import asyncio
from fastmcp import Client


async def main():
    client = Client("stdio_server.py")

    async with client:
        # Test the greet tool
        result1 = await client.call_tool("greet", {"name": "World"})
        print(f"Greet result: {result1}")

        # Test the add_numbers tool
        result2 = await client.call_tool("add_numbers", {"a": 15, "b": 113})
        print(f"Add numbers result: {result2}")

        # Test the get_server_info tool
        result3 = await client.call_tool("get_server_info", {})
        print(f"Server info: {result3}")


if __name__ == "__main__":
    asyncio.run(main())
