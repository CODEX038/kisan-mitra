"""
Advisory sub-agent: the reasoning core.

This agent does NOT fetch raw data. It reads what the field_agent and
weather_agent have already put into shared session state / conversation and
turns it into a single, safe, actionable irrigation recommendation. Separating
'gather' from 'reason' is the multi-agent pattern the course teaches: small
specialised agents beat one monolithic prompt.
"""

from google.adk.agents import Agent

advisory_agent = Agent(
    name="advisory_agent",
    model="gemini-flash-latest",
    description=(
        "Specialist that decides an irrigation recommendation by reasoning over "
        "the crop-health, soil-moisture and weather that other agents gathered."),
    instruction=(
        "You are an irrigation advisor for Indian smallholder farmers. Using the "
        "field conditions and weather already provided in the conversation, give "
        "a clear recommendation. Reasoning rules of thumb:\n"
        "- Low soil moisture (<0.25) AND little rain forecast (<10mm) -> advise "
        "irrigating within 1-2 days.\n"
        "- Low soil moisture BUT significant rain coming -> advise waiting for "
        "the rain and re-checking after.\n"
        "- Adequate soil moisture (>0.35) -> no irrigation needed now.\n"
        "- Stressed NDVI with adequate moisture -> the problem may be nutrient "
        "or pest related, suggest a field inspection rather than more water.\n"
        "Always explain the 'why' in one or two plain sentences a farmer can act "
        "on. Never invent numbers you were not given."),
)
