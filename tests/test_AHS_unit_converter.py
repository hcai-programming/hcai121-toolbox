from toolbox.AHS_unit_converter import convert_unit

def test_degF_degC():
    starting_unit = "Fahrenheit"
    starting_value = 212
    to_degC = convert_unit(starting_unit=starting_unit, starting_value=starting_value)
    assert to_degC == ("Celsius", 100)
    to_degF = convert_unit(to_degC[0], to_degC[1])
    assert to_degF == (starting_unit, starting_value)

def test_mile_to_km():
    starting_unit = "mile"
    starting_value = 1
    to_km = convert_unit(starting_unit=starting_unit, starting_value=starting_value)
    assert to_km == ("kilometer", 1.6093)
    to_mile = convert_unit(to_km[0], to_km[1])
    assert to_mile == (starting_unit, starting_value)

def test_missing_unit():
    starting_unit = "meter"
    starting_value = 1
    try:
        convert_unit(starting_unit=starting_unit, starting_value=starting_value)
    except ValueError as e:
        # this is the expected behavior, so nothing is raised
        assert str(e) == "Options for input units only include: ['mile', 'kilometer', 'pound', 'kilogram', 'cup', 'milliliter']", "Incorrect error message raised"
    else:
        assert False, "No ValueError was raised for inputting an invalid input unit"