from mcp.server.fastmcp import FastMCP
import requests
import os
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("Weather")

API_KEY = os.getenv("OPEN_WEATHER_API")

@mcp.tool()
def get_weather(location: str) -> str:
    """Get real-time weather for any city in the world"""

    url = "http://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": location,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        if response.status_code != 200:
            return f"Could not fetch weather for {location}. Reason: {data.get('message')}"

        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        return f"Weather in {location}: {temp}°C, {weather}, humidity {humidity}%"

    except Exception as e:
        return f"Error fetching weather: {str(e)}"


if __name__ == "__main__":
    mcp.run(transport="stdio")  