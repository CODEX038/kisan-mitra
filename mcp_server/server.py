"""
Kisan Mitra MCP server (course Day 2: tools & interoperability).

This exposes the SAME field/weather data as tools over the Model Context
Protocol, so ANY MCP-compatible client (ADK, Claude Desktop, other agents) can
use them -- not just our agent. This demonstrates interoperability: our data
layer is a reusable service, not locked inside one app.

Run locally:
    python mcp_server/server.py
It speaks MCP over stdio. To attach it to the ADK agent instead of the in-process
Python tools, use ADK's MCPToolset pointing at this script (see README).
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from mcp.server.fastmcp import FastMCP
from data import field_data

mcp = FastMCP("kisan-mitra-data")


@mcp.tool()
def get_field_conditions(field_id: str) -> dict:
    """Latest satellite crop-health (NDVI) and soil moisture for a field."""
    meta = field_data.get_field_metadata(field_id)
    if "error" in meta:
        return meta
    reading = field_data.get_ndvi_and_soil(field_id)
    reading.update({"crop": meta["crop"], "region": meta["region"]})
    return reading


@mcp.tool()
def get_weather(field_id: str, days: int = 5) -> dict:
    """Short rain-and-temperature forecast for a field's location."""
    days = max(1, min(int(days), 7))
    return field_data.get_weather_forecast(field_id, days=days)


if __name__ == "__main__":
    mcp.run()  # stdio transport
