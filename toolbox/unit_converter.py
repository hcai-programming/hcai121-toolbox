"""Unit conversion logic. No Streamlit code in this file."""

# Length: each factor is how many meters are in one of that unit.
LENGTH = {
    "miles": 1609.344,
    "kilometers": 1000.0,
    "meters": 1.0,
    "feet": 0.3048,
    "inches": 0.0254,
}

# Volume: each factor is how many milliliters are in one of that unit.
VOLUME = {
    "cups": 236.588,
    "milliliters": 1.0,
    "liters": 1000.0,
    "tablespoons": 14.7868,
    "teaspoons": 4.92892,
}

# Weight: each factor is how many grams are in one of that unit.
WEIGHT = {
    "pounds": 453.592,
    "ounces": 28.3495,
    "kilograms": 1000.0,
    "grams": 1.0,
}

CATEGORIES = {
    "Length": LENGTH,
    "Volume": VOLUME,
    "Weight": WEIGHT,
}

TEMPERATURE_UNITS = ["Fahrenheit", "Celsius", "Kelvin"]


def convert(value, from_unit, to_unit, factors):
    """Convert value between two units using a dictionary of factors."""
    if from_unit not in factors or to_unit not in factors:
        raise ValueError("Unknown unit")
    base_value = value * factors[from_unit]
    return base_value / factors[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert between Fahrenheit, Celsius, and Kelvin."""
    if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
        raise ValueError("Unknown unit")

    # Step 1: convert to Celsius.
    if from_unit == "Fahrenheit":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "Kelvin":
        celsius = value - 273.15
    else:
        celsius = value

    # Step 2: convert from Celsius to the target.
    if to_unit == "Fahrenheit":
        return celsius * 9 / 5 + 32
    if to_unit == "Kelvin":
        return celsius + 273.15
    return celsius
