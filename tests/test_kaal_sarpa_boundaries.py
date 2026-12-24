"""Boundary tests for strict Kaal Sarpa enclosure."""

from vedic_calc.dosha.calculator import (
    _all_strictly_between_nodes,
    _is_between_clockwise,
)


def test_clockwise_arc_excludes_both_endpoints():
    assert not _is_between_clockwise(0.0, 0.0, 180.0)
    assert not _is_between_clockwise(180.0, 0.0, 180.0)


def test_clockwise_arc_handles_wraparound():
    assert _is_between_clockwise(350.0, 300.0, 20.0)
    assert _is_between_clockwise(10.0, 300.0, 20.0)
    assert not _is_between_clockwise(150.0, 300.0, 20.0)


def test_all_planets_must_be_strictly_inside_one_open_arc():
    assert _all_strictly_between_nodes([20.0, 40.0, 120.0], 0.0, 180.0)
    assert _all_strictly_between_nodes([200.0, 240.0, 350.0], 0.0, 180.0)


def test_planet_exactly_on_node_breaks_full_enclosure():
    assert not _all_strictly_between_nodes([0.0, 20.0, 40.0], 0.0, 180.0)
    assert not _all_strictly_between_nodes([180.0, 200.0, 240.0], 0.0, 180.0)
