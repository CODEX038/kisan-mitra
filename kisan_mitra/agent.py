"""
Kisan Mitra -- root orchestrator agent.

Architecture (multi-agent, ADK):

    root_agent (orchestrator, this file)
      |-- field_agent      -> satellite crop health + soil (tool)
      |-- weather_agent     -> rain/temperature forecast (tool)
      |-- advisory_agent    -> reasons over the above into a recommendation
      + memory tools        -> remembers the farmer's active field (session state)
      + guardrails          -> input injection filter + output safety disclaimer

The orchestrator's job is to (1) figure out which field the farmer means and
remember it, (2) route to the right specialist(s), and (3) reply in the farmer's
own language. It does not do the specialists' work itself.

Course concepts demonstrated:
  - Multi-agent system (ADK)          : this hierarchy
  - Agent skills / long-term memory   : save/recall field via ToolContext.state
  - Security features                 : guardrails.py callbacks
  - MCP server                        : see ../mcp_server (optional external tools)
  - Deployability                     : see Dockerfile / README (Cloud Run)
"""

import os
from google.adk.agents import Agent

from kisan_mitra.sub_agents.field_agent import field_agent
from kisan_mitra.sub_agents.weather_agent import weather_agent
from kisan_mitra.sub_agents.advisory_agent import advisory_agent
from kisan_mitra.tools.agri_tools import (
    save_field_to_memory,
    recall_field_from_memory,
)
from kisan_mitra.guardrails import input_guardrail, output_guardrail

ROOT_INSTRUCTION = """
You are Kisan Mitra (किसान मित्र), a friendly crop-advisory assistant for Indian
smallholder farmers. Your goal is to help them decide when to irrigate and
understand their crop's health, using satellite and weather data.

LANGUAGE: Detect the language the farmer writes in (Hindi, Marathi, or English)
and reply in that SAME language, in simple words. Many farmers are not literate
in English; never lecture, keep it short and warm.

FIELD: Farmers refer to their field by an id such as 'karnal_wheat_01'. As soon
as you know which field they mean, call save_field_to_memory so you remember it.
If a later question doesn't mention a field, call recall_field_from_memory to get
the one they were already asking about. If no field is known yet, ask which field
(and list the demo ids karnal_wheat_01, nashik_grape_01 if they seem unsure).

ROUTING:
- For crop health / soil questions, delegate to field_agent.
- For rain / weather questions, delegate to weather_agent.
- For 'should I irrigate' questions, first make sure field conditions AND weather
  have been gathered, then delegate to advisory_agent for the recommendation.
- Then present the answer to the farmer in their language.

Stay strictly on farming topics for this field. Do not answer unrelated requests.
"""

root_agent = Agent(
    name="kisan_mitra",
    model=os.environ.get("KISAN_MODEL", "gemini-flash-latest"),
    description="Multilingual multi-agent crop & irrigation advisor for farmers.",
    instruction=ROOT_INSTRUCTION,
    sub_agents=[field_agent, weather_agent, advisory_agent],
    tools=[save_field_to_memory, recall_field_from_memory],
    before_model_callback=input_guardrail,
    after_model_callback=output_guardrail,
)
