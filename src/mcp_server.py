import requests
import sqlite3
from db import init_db
from fastmcp import FastMCP

mcp = FastMCP("tools-server")

@mcp.tool()
def get_weather(city: str) -> str:
    """Get weather of a city"""

    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1}
    ).json()

    if "results" not in geo:
        return "City not found"
    
    latitude, longitude = geo["results"][0]["latitude"], geo["results"][0]["longitude"]

    weather = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current_weather": True
        }
    ).json()
    
    current_weather = weather.get("current_weather", {})

    return f"""
    Temperature: {current_weather.get("temperature")}°C
    Wind speed: {current_weather.get("windspeed")} km/h
    """

@mcp.tool()
def get_pokemon(name: str = None, type: str = None) -> str:
    """Find pokemon by name or type"""

    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    if name: 
        cursor.execute("SELECT * FROM pokemon WHERE name = ?", (name,))

    if type:
        cursor.execute("SELECT * FROM pokemon WHERE type = ?", (type,))

    if not name and not type:
        cursor.execute("SELECT * FROM pokemon")

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return "Not pokemon found"
    
    return ", ".join([f"{r[1]} ({r[2]}) power: {r[3]}" for r in rows])

@mcp.tool()
def search_hobbies(query: str) -> str:
    """Creates a response using my hobbies as datasource"""
    HOBBIES = {
        "dancing": "Dance = cardio + coordination + expression.",
        "photography": "Photography = light + composition + storytelling.",
        "nature": "Nature = calm + stress relief + hiking.",
        "reading": "Reading = focus + imagination + knowledge.",
        "technology": "Tech = AI, software, innovation.",
        "psychology": "Psychology = mind, behavior, emotions."
    }

    q = query.lower()

    for k, v in HOBBIES.items():
        if k in q:
            return v

    return "No info available."    

if __name__ == "__main__":
    init_db()
    mcp.run()