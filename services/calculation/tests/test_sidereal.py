import os
from datetime import date, time
import pytest

from app.config import get_settings
from app.models.astrology import HouseSystem, Planet, ZodiacMode
from app.models.requests import NatalChartRequest
from app.providers.swiss_ephemeris import SwissEphemerisProvider
from app.services.natal_service import create_natal_chart


def _angular_diff(a: float, b: float) -> float:
    return (a - b) % 360.0


def test_swiss_sidereal_applies_lahiri_ayanamsha(monkeypatch):
    monkeypatch.setenv("AETHOS_CALC_PROVIDER", "swiss")
    monkeypatch.setenv("AETHOS_SWISS_EPHEMERIS_MODE", "moshier")
    monkeypatch.setenv("AETHOS_ALLOW_DEMO_FALLBACK", "false")
    get_settings.cache_clear()

    provider = SwissEphemerisProvider()
    if provider.status()["status"] != "available":
        pytest.skip("pyswisseph not available in this environment")

    base_kwargs = dict(
        localBirthDate=date(1990, 6, 15),
        localBirthTime=time(12, 0),
        birthTimeKnown=True,
        timezone="America/Los_Angeles",
        latitude=37.8044,
        longitude=-122.2712,
        houseSystem=HouseSystem.whole_sign,
        requestedBodies=[Planet.sun, Planet.moon],
    )

    tropical = create_natal_chart(NatalChartRequest(**base_kwargs, zodiacMode=ZodiacMode.tropical))
    sidereal = create_natal_chart(NatalChartRequest(**base_kwargs, zodiacMode=ZodiacMode.sidereal))

    trop_sun = next(p for p in tropical.planetaryPositions if p.body == Planet.sun)
    sid_sun = next(p for p in sidereal.planetaryPositions if p.body == Planet.sun)
    ayanamsha_sun = _angular_diff(trop_sun.longitude, sid_sun.longitude)

    # Lahiri ayanamsha on 1990-06-15 is ~23.72 degrees.
    assert 23.5 < ayanamsha_sun < 24.0, f"Unexpected Lahiri ayanamsha for Sun: {ayanamsha_sun}"
    assert trop_sun.zodiacPosition.sign == "Gemini"
    assert sid_sun.zodiacPosition.sign == "Gemini" or sid_sun.zodiacPosition.sign == "Taurus"
    assert trop_sun.longitude != sid_sun.longitude

    assert tropical.angles.ascendant is not None and sidereal.angles.ascendant is not None
    ayanamsha_asc = _angular_diff(tropical.angles.ascendant, sidereal.angles.ascendant)
    assert abs(ayanamsha_asc - ayanamsha_sun) < 0.05
    get_settings.cache_clear()
