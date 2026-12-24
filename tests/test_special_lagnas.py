"""Regression tests for sunrise-based special lagna formulas."""

from vedic_calc import calculate_chart
from vedic_calc.chart import special_lagnas


def test_pre_sunrise_birth_uses_previous_sunrise_and_bphs_rates(monkeypatch):
    chart = calculate_chart(
        year=1990,
        month=3,
        day=15,
        hour=4,
        minute=30,
        latitude=19.0760,
        longitude=72.8777,
        timezone_offset=5.5,
    )
    birth_hour = (
        chart.birth_datetime.hour
        + chart.birth_datetime.minute / 60.0
        + chart.birth_datetime.second / 3600.0
    )
    birth_jd = special_lagnas._to_julian_day(
        chart.birth_datetime.year,
        chart.birth_datetime.month,
        chart.birth_datetime.day,
        birth_hour - chart.timezone_offset,
    )

    sunrise_calls = []

    def fake_sunrise(jd, latitude, longitude):
        sunrise_calls.append(jd)
        if len(sunrise_calls) == 1:
            return birth_jd + 0.1, birth_jd + 0.6
        return birth_jd - 0.25, birth_jd + 0.25

    def fake_sun_longitude(jd, planet, ayanamsa):
        assert planet.name == "SUN"
        assert ayanamsa == chart.ayanamsa
        return 123.0, False

    monkeypatch.setattr(special_lagnas, "get_sunrise_sunset", fake_sunrise)
    monkeypatch.setattr(special_lagnas, "get_planet_longitude", fake_sun_longitude)

    result = special_lagnas.calculate_special_lagnas(chart)

    assert len(sunrise_calls) == 2
    assert abs(result["Bhava Lagna"].longitude - 213.0) < 0.001
    assert abs(result["Hora Lagna"].longitude - 303.0) < 0.001
    assert abs(result["Ghati Lagna"].longitude - 213.0) < 0.001
