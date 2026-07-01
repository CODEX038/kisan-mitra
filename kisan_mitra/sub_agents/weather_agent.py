"""Weather sub-agent: owns the rain/temperature forecast for a field."""

from google.adk.agents import Agent
from kisan_mitra.tools.agri_tools import get_weather

weather_agent = Agent(
    name="weather_agent",
    model="gemini-flash-latest",
    description=(
        "Specialist that reports the upcoming rain and temperature forecast for "
        "a field. Delegate here for 'will it rain / weather this week'."),
    instruction=(
        "You report the short-term forecast using the get_weather tool. "
        "Summarise expected rain over the coming days and flag any day with "
        "significant rain. Be concise; do not give irrigation advice yourself."),
    tools=[get_weather],
)
