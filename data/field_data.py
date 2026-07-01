"""
Mock satellite/agronomy data source for Kisan Mitra.

WHY MOCK: Google Earth Engine + Sentinel auth is slow to set up and can fail
live during a demo. This module returns realistic NDVI / soil-moisture / weather
values with the SAME shape a real GEE call would return, so the MCP tools and
agents are written against a stable interface. To go live, replace the body of
each function with a real GEE/Sentinel query -- the agents don't change.

NDVI reference (Normalized Difference Vegetation Index):
  < 0.2  bare soil / stressed        0.2-0.4 sparse / early growth
  0.4-0.6 moderate, developing       > 0.6  dense, healthy canopy
Soil moisture is volumetric water content (0.0-1.0).
"""

from datetime import date, timedelta
import hashlib

# A few demo fields keyed by a farmer-friendly id. Karnal, Haryana is the
# BuildByte reference region (wheat belt), so the flagship demo field lives there.
_FIELDS = {
    "karnal_wheat_01": {
        "crop": "wheat",
        "region": "Karnal, Haryana",
        "lat": 29.6857,
        "lon": 76.9905,
        "area_ha": 2.1,
        "sowing_date": "2025-11-10",
        "ndvi": 0.38,          # low-ish -> early stress, good demo trigger
        "soil_moisture": 0.19,  # dry -> irrigation likely needed
    },
    "nashik_grape_01": {
        "crop": "grape",
        "region": "Nashik, Maharashtra",
        "lat": 20.0110,
        "lon": 73.7903,
        "area_ha": 1.4,
        "sowing_date": "2025-06-15",
        "ndvi": 0.71,          # healthy canopy
        "soil_moisture": 0.42,  # adequate -> no irrigation
    },
}


def get_field_metadata(field_id: str) -> dict:
    """Return static metadata (crop, region, coordinates, area) for a field."""
    f = _FIELDS.get(field_id)
    if not f:
        return {"error": f"Unknown field_id '{field_id}'. Known: {list(_FIELDS)}"}
    return {
        "field_id": field_id,
        "crop": f["crop"],
        "region": f["region"],
        "lat": f["lat"],
        "lon": f["lon"],
        "area_ha": f["area_ha"],
        "sowing_date": f["sowing_date"],
    }


def get_ndvi_and_soil(field_id: str) -> dict:
    """Return the latest NDVI and soil-moisture reading for a field.

    In production this is a Sentinel-2 / SMAP query for the field polygon.
    """
    f = _FIELDS.get(field_id)
    if not f:
        return {"error": f"Unknown field_id '{field_id}'. Known: {list(_FIELDS)}"}
    ndvi = f["ndvi"]
    if ndvi < 0.2:
        health = "stressed"
    elif ndvi < 0.4:
        health = "early_or_mild_stress"
    elif ndvi < 0.6:
        health = "developing"
    else:
        health = "healthy"
    return {
        "field_id": field_id,
        "ndvi": ndvi,
        "ndvi_health": health,
        "soil_moisture": f["soil_moisture"],
        "reading_date": date.today().isoformat(),
    }


def get_weather_forecast(field_id: str, days: int = 5) -> dict:
    """Return a short deterministic weather forecast for the field location.

    Deterministic (seeded by field_id) so the demo is reproducible. In
    production, swap for an IMD / Open-Meteo call using lat/lon.
    """
    f = _FIELDS.get(field_id)
    if not f:
        return {"error": f"Unknown field_id '{field_id}'. Known: {list(_FIELDS)}"}
    seed = int(hashlib.md5(field_id.encode()).hexdigest(), 16)
    forecast = []
    total_rain = 0.0
    for i in range(days):
        # pseudo-random but stable per field/day
        r = (seed >> (i * 3)) % 10
        rain_mm = 0.0 if r < 6 else round((r - 5) * 3.4, 1)
        total_rain += rain_mm
        forecast.append({
            "date": (date.today() + timedelta(days=i + 1)).isoformat(),
            "rain_mm": rain_mm,
            "temp_max_c": 30 + (r % 5),
        })
    return {
        "field_id": field_id,
        "forecast": forecast,
        "total_rain_mm_next_%dd" % days: round(total_rain, 1),
    }
