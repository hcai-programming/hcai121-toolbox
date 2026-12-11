import pytest
from toolbox.unit_converter import LENGTH, VOLUME, convert, convert_temperature


def test_miles_to_kilometers():
    assert convert(1, "miles", "kilometers", LENGTH) == pytest.approx(1.609344)


def test_same_unit_returns_same_value():
    assert convert(5, "meters", "meters", LENGTH) == pytest.approx(5)


def test_cups_to_milliliters():
    assert convert(1, "cups", "milliliters", VOLUME) == pytest.approx(236.588)


def test_fahrenheit_to_celsius():
    assert convert_temperature(212, "Fahrenheit", "Celsius") == pytest.approx(100)


def test_celsius_to_fahrenheit():
    assert convert_temperature(0, "Celsius", "Fahrenheit") == pytest.approx(32)


def test_unknown_unit_raises_error():
    with pytest.raises(ValueError):
        convert(1, "parsecs", "meters", LENGTH)
