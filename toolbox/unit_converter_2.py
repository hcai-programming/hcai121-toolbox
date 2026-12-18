FACTORS = {
    ("miles", "kilometers"): 1.609344,
    ("kilometers", "miles"): 1 / 1.609344,
    ("pounds", "kilograms"): 0.45359237,
    ("kilograms", "pounds"): 1 / 0.45359237,
    ("cups", "milliliters"): 236.588,
    ("milliliters", "cups"): 1 / 236.588,
}

CONVERSIONS = list(FACTORS) + [
    ("fahrenheit", "celsius"),
    ("celsius", "fahrenheit"),
]


def convert(value, from_unit, to_unit):
    """Convert a number from one unit to another."""
    if from_unit == to_unit:
        return value
    if (from_unit, to_unit) == ("fahrenheit", "celsius"):
        return (value - 32) * 5 / 9
    if (from_unit, to_unit) == ("celsius", "fahrenheit"):
        return value * 9 / 5 + 32
    if (from_unit, to_unit) in FACTORS:
        return value * FACTORS[(from_unit, to_unit)]
    raise ValueError(f"Cannot convert {from_unit} to {to_unit}")
