"""
Agent tools for Kisan Mitra.

ADK parses each function's docstring (description + Args + Returns) to build the
tool schema the LLM sees, so docstrings here are written FOR THE MODEL, not just
humans. Each tool is a thin, well-described wrapper over the data source.

The `save_field_to_memory` / `recall_field_from_memory` tools use ADK's
ToolContext.state -- a shared session dictionary -- to give the agent long-term
memory of which field a farmer cares about, so they don't have to repeat it.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from data import field_data  # noqa: E402

# ToolContext is optional at import time so tools remain unit-testable without ADK.
try:
    from google.adk.tools import ToolContext
except Exception:  # pragma: no cover
    ToolContext = None  # type: ignore


def get_field_conditions(field_id: str) -> dict:
    """Fetch the latest satellite crop-health and soil conditions for a field.

    Use this whenever you need to know how a farmer's crop is currently doing:
    its NDVI (greenness/vigour), an interpreted health label, and how wet the
    soil is. Combine with get_weather to decide on irrigation.

    Args:
        field_id: The farmer's field identifier, e.g. 'karnal_wheat_01'.

    Returns:
        A dict with ndvi, ndvi_health, soil_moisture, reading_date, plus the
        field's crop and region. Contains an 'error' key if the field is unknown.
    """
    meta = field_data.get_field_metadata(field_id)
    if "error" in meta:
        return meta
    reading = field_data.get_ndvi_and_soil(field_id)
    reading.update({"crop": meta["crop"], "region": meta["region"]})
    return reading


def get_weather(field_id: str, days: int = 5) -> dict:
    """Fetch a short rain-and-temperature forecast for a field's location.

    Use this to check whether upcoming rain makes irrigation unnecessary.

    Args:
        field_id: The farmer's field identifier, e.g. 'karnal_wheat_01'.
        days: How many days ahead to forecast (1-7). Defaults to 5.

    Returns:
        A dict with a per-day forecast list (date, rain_mm, temp_max_c) and the
        total expected rainfall over the window. 'error' key if field unknown.
    """
    days = max(1, min(int(days), 7))
    return field_data.get_weather_forecast(field_id, days=days)


def save_field_to_memory(field_id: str, tool_context: "ToolContext") -> dict:
    """Remember the farmer's field for the rest of the conversation.

    Call this once the farmer tells you which field they mean, so later questions
    like 'and what about next week?' work without them repeating the field id.

    Args:
        field_id: The field identifier to remember, e.g. 'karnal_wheat_01'.

    Returns:
        A dict confirming what was saved.
    """
    tool_context.state["active_field_id"] = field_id
    return {"saved": True, "active_field_id": field_id}


def recall_field_from_memory(tool_context: "ToolContext") -> dict:
    """Recall the field the farmer is currently asking about, if any.

    Returns:
        A dict with 'active_field_id' (or null if none has been set yet).
    """
    return {"active_field_id": tool_context.state.get("active_field_id")}
