from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

async def main():
    client = MultiServerMCPClient(
        {
            "Math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "Weather": {
                "command": "python",
                "args": ["weather.py"],
                "transport": "stdio",
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()

    print("\nLoaded Tools:", [tool.name for tool in tools])

    model = ChatGroq(model="llama-3.3-70b-versatile")

    agent = create_agent(
        model=model,
        tools=tools,
    )

    math_response = await agent.ainvoke(
        {
            "messages": [
                {"role": "user", "content": "What is 97 multiplied by 95?"}
            ]
        }
    )

    print("\nMath Response:", math_response["messages"][-1].content)

    weather_response = await agent.ainvoke(
        {
            "messages": [
                {"role": "user", "content": "What is the weather in Hyderabad"}
            ]
        }
    )

    print("\nWeather Response:", weather_response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())