import pytest

from toolbox.unit_converter import CONVERSIONS, convert


def test_fahrenheit_to_celsius():
    assert convert(212, "fahrenheit", "celsius") == 100


def test_miles_to_kilometers():
    assert round(convert(1, "miles", "kilometers"), 3) == 1.609


def test_round_trip_gives_original():
    for a, b in CONVERSIONS:
        assert convert(convert(7, a, b), b, a) == pytest.approx(7)


def test_unknown_conversion_raises():
    with pytest.raises(ValueError):
        convert(1, "miles", "pounds")
