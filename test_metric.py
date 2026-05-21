"""Pytest probe. This file is intentionally not linked to the six-file ring.

EXPECTED[pytest]: one passing test and one failing test.
"""


def test_metric_probe_passes() -> None:
    assert 2 + 2 == 4


def test_metric_probe_fails() -> None:
    assert "circle" == "line"