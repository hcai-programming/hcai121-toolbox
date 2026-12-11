conversion_pairs = {
    "mile": "kilometer",
    "kilometer": "mile",
    "pound": "kilogram",
    "kilogram": "pound",
    "Fahrenheit": "Celsius",
    "Celsius": "Fahrenheit",
    "cup": "milliliter",
    "milliliter": "cup"
}

def temp_convert(starting_unit, starting_value):
    if starting_unit == "Fahrenheit":
        return (starting_value - 32) * 5 / 9
    else:
        return (starting_value * 9 / 5) + 32

def find_conversion_pair(starting_unit):
    return conversion_pairs[starting_unit]

def convert_unit(starting_unit, starting_value):
    """
    Return the corresponding conversion pair for the input unit
    along with the input value scaled/modified by the associated
    factor for its conversion pair and then rounded to 4 decimal places.
    """

    conversion_factors = {
        # miles --> km
        "mile": 1.609344,
        # km --> miles
        "kilometer": 0.6213712,
        # lbs --> kgs
        "pound": 0.45359237,
        # kgs --> lbs
        "kilogram": 2.20462262185,
        # cups --> mL
        "cup": 236.5882365,
        # mL --> cups
        "milliliter": 0.0042267528
    }

    if starting_unit in conversion_factors:
        converted_value = conversion_factors[starting_unit] * starting_value
    elif starting_unit in ["Fahrenheit", "Celsius"]:
         converted_value = temp_convert(starting_unit=starting_unit, starting_value=starting_value)
    else:
        raise ValueError(f"Options for input units only include: {list(conversion_factors.keys())}")
    return find_conversion_pair(starting_unit), round(converted_value, 4)

    