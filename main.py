import asyncio

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from langsmith.integrations.google_adk import configure_google_adk

load_dotenv()


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city: The name of the city to get weather for.

    Returns:
        dict: A dictionary with the weather status and report.
    """
    weather_data = {
        "new york": "Sunny, 25°C",
        "london": "Cloudy, 15°C",
        "tokyo": "Rainy, 18°C",
        "singapore": "Hot and humid, 32°C",
    }

    city_lower = city.lower()
    if city_lower in weather_data:
        return {"status": "success", "report": f"{weather_data[city_lower]} in {city}."}
    return {"status": "error", "error_message": f"No weather data available for '{city}'."}


async def main():
    # Configure LangSmith tracing — call once before creating agents
    configure_google_adk()

    # Create the agent
    agent = Agent(
        name="weather_agent",
        model="gemini-2.0-flash",
        description="Agent that provides weather information for cities.",
        instruction="You are a helpful weather assistant. Use the get_weather tool to answer weather questions. Be concise.",
        tools=[get_weather],
    )

    # Set up session and runner
    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name="weather_app",
        user_id="user_123",
        session_id="session_456",
    )

    runner = Runner(
        agent=agent,
        app_name="weather_app",
        session_service=session_service,
    )

    # Run the agent
    async for event in runner.run_async(
        user_id="user_123",
        session_id=session.id,
        new_message=types.Content(
            role="user",
            parts=[types.Part(text="What's the weather in Singapore?")],
        ),
    ):
        if event.is_final_response():
            print(event.content.parts[0].text)


if __name__ == "__main__":
    asyncio.run(main())
