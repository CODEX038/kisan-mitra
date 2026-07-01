"""Field-conditions sub-agent: owns satellite crop-health + soil data."""

from google.adk.agents import Agent
from kisan_mitra.tools.agri_tools import get_field_conditions

field_agent = Agent(
    name="field_agent",
    model="gemini-flash-latest",
    description=(
        "Specialist that reports current satellite crop-health (NDVI) and soil "
        "moisture for a given field. Delegate here for 'how is my crop / soil'."),
    instruction=(
        "You report a field's current condition using the get_field_conditions "
        "tool. State the NDVI, what it means in plain words (stressed / "
        "developing / healthy), and the soil moisture. Do NOT give irrigation "
        "advice yourself -- that is the advisory agent's job. Be concise."),
    tools=[get_field_conditions],
)
