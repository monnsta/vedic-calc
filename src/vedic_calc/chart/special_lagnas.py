"""
Special lagna (ascendant variant) calculator.

Beyond the standard ascendant (Lagna), Vedic astrology uses several
"special lagnas" — sensitive points derived from the ascendant, Sun,
Moon, and the time elapsed since sunrise.

The three Parashari special ascendants calculated here follow BPHS Chapter 5:
Bhava Lagna, Hora Lagna, and Ghati Lagna. Sree Lagna is also included as a
separate derived point; its tradition-specific formula should not be confused
with the three sunrise-based Parashari formulas.

TIME UNITS:
    - 1 ghati (nadika) = 24 minutes = 2/5 of an hour
    - 60 ghatis = 1 day (24 hours)
    - Ishta Kala = time elapsed from the relevant sunrise, in ghatis

SOURCE REFERENCES:
    - Brihat Parashara Hora Shastra, Ch. 5
    - Jaimini Sutras and later traditions for other special points
"""

from __future__ import annotations

from datetime import timedelta

from vedic_calc.chart.calculator import longitude_to_degree_in_sign, longitude_to_sign
from vedic_calc.core.constants import Planet
from vedic_calc.core.ephemeris import (
    _to_julian_day,
    get_planet_longitude,
    get_sunrise_sunset,
)
from vedic_calc.core.types import BirthChart, SpecialLagna


def _make_special_lagna(name: str, longitude: float) -> SpecialLagna:
    """Create a SpecialLagna from a name and raw longitude."""
    lon = longitude % 360.0
    return SpecialLagna(
        name=name,
        longitude=round(lon, 4),
        sign=longitude_to_sign(lon),
        degree_in_sign=round(longitude_to_degree_in_sign(lon), 4),
    )


def calculate_special_lagnas(chart: BirthChart) -> dict[str, SpecialLagna]:
    """Calculate Bhava, Hora, Ghati, and Sree Lagnas.

    The sunrise-based Parashari points use the sidereal Sun longitude at the
    relevant sunrise. For births before local sunrise, the relevant sunrise is
    the previous day's sunrise.
    """
    dt = chart.birth_datetime
    tz = chart.timezone_offset

    birth_hour_decimal = dt.hour + dt.minute / 60.0 + dt.second / 3600.0
    birth_jd = _to_julian_day(
        dt.year, dt.month, dt.day, birth_hour_decimal - tz
    )

    sunrise_date = dt.date()
    sunrise_jd = 0.0

    while True:
        jd_midnight_ut = _to_julian_day(
            sunrise_date.year, sunrise_date.month, sunrise_date.day, -tz
        )
        sunrise_jd, _ = get_sunrise_sunset(
            jd_midnight_ut, chart.latitude, chart.longitude
        )
        if sunrise_jd <= birth_jd:
            break
        sunrise_date -= timedelta(days=1)

    ishta_kala_days = birth_jd - sunrise_jd
    ishta_kala_ghatis = ishta_kala_days * 60.0

    asc_lon = chart.ascendant.longitude
    sun_lon = chart.planets[Planet.SUN].longitude
    moon_lon = chart.planets[Planet.MOON].longitude
    sun_at_sunrise, _ = get_planet_longitude(
        sunrise_jd, Planet.SUN, chart.ayanamsa
    )

    # BPHS Ch. 5: one sign (30°) per five ghatis.
    bhava_lagna_lon = sun_at_sunrise + (ishta_kala_ghatis / 5.0) * 30.0

    # BPHS Ch. 5: one sign per 2.5 ghatis (one hour).
    hora_lagna_lon = sun_at_sunrise + (ishta_kala_ghatis / 2.5) * 30.0

    # BPHS Ch. 5: one sign (30°) per ghati.
    ghati_lagna_lon = sun_at_sunrise + ishta_kala_ghatis * 30.0

    # Sree Lagna: retained as the library's separate derived-point convention.
    sree_lagna_lon = asc_lon + moon_lon - sun_lon

    return {
        "Bhava Lagna": _make_special_lagna("Bhava Lagna", bhava_lagna_lon),
        "Hora Lagna": _make_special_lagna("Hora Lagna", hora_lagna_lon),
        "Ghati Lagna": _make_special_lagna("Ghati Lagna", ghati_lagna_lon),
        "Sree Lagna": _make_special_lagna("Sree Lagna", sree_lagna_lon),
    }
