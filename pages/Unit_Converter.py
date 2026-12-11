import streamlit as st
from toolbox.unit_converter import (
    CATEGORIES,
    TEMPERATURE_UNITS,
    convert,
    convert_temperature,
)

st.title("Unit Converter")
st.caption("by Ethan Rohd")

category = st.selectbox("Category", list(CATEGORIES.keys()) + ["Temperature"])
value = st.number_input("Value", value=1.0)

if category == "Temperature":
    units = TEMPERATURE_UNITS
else:
    units = list(CATEGORIES[category].keys())

from_unit = st.selectbox("From", units)
to_unit = st.selectbox("To", units, index=min(1, len(units) - 1))

if category == "Temperature":
    result = convert_temperature(value, from_unit, to_unit)
else:
    result = convert(value, from_unit, to_unit, CATEGORIES[category])

st.subheader(f"{value:g} {from_unit} = {result:,.4g} {to_unit}")
