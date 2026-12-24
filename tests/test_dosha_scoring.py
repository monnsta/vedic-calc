"""Regression tests for dosha scoring planet lookup."""

from vedic_calc.core.constants import Planet
from vedic_calc.dosha.calculator import detect_doshas
from vedic_calc.dosha.scorer import _DOSHA_PLANETS
from vedic_calc import calculate_chart


def test_every_detected_dosha_name_has_a_scoring_mapping():
    chart = calculate_chart(
        year=1990,
        month=3,
        day=15,
        hour=10,
        minute=30,
        latitude=19.0760,
        longitude=72.8777,
        timezone_offset=5.5,
    )
    names = {dosha.name for dosha in detect_doshas(chart)}
    assert names == set(_DOSHA_PLANETS)


def test_scoring_mapping_uses_the_expected_planets():
    assert _DOSHA_PLANETS["Manglik Dosha"] == [Planet.MARS]
    assert _DOSHA_PLANETS["Kaal Sarpa Dosha"] == [Planet.RAHU, Planet.KETU]
    assert _DOSHA_PLANETS["Pitru Dosha"] == [Planet.SUN]
    assert _DOSHA_PLANETS["Grahan Dosha"] == [Planet.RAHU, Planet.KETU]
    assert _DOSHA_PLANETS["Guru Chandal Dosha"] == [Planet.JUPITER, Planet.RAHU]
    assert _DOSHA_PLANETS["Shani Dosha"] == [Planet.SATURN]
