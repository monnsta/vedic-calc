"""Regression tests for Narayana Dasha duration counting."""

from vedic_calc.core.constants import Sign
from vedic_calc.dasha.narayana import _count_signs


def test_narayana_counts_both_endpoint_signs_forward():
    assert _count_signs(Sign.ARIES, Sign.TAURUS, forward=True) == 2


def test_narayana_counts_both_endpoint_signs_backward():
    assert _count_signs(Sign.ARIES, Sign.PISCES, forward=False) == 2


def test_narayana_count_wraps_forward():
    assert _count_signs(Sign.PISCES, Sign.ARIES, forward=True) == 2


def test_narayana_count_wraps_backward():
    assert _count_signs(Sign.ARIES, Sign.PISCES, forward=False) == 2


def test_narayana_own_sign_duration_remains_twelve_years():
    assert _count_signs(Sign.SCORPIO, Sign.SCORPIO, forward=True) == 12
    assert _count_signs(Sign.SCORPIO, Sign.SCORPIO, forward=False) == 12
