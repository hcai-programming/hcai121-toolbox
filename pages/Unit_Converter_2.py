import streamlit as st

from toolbox.unit_converter import CONVERSIONS, convert

st.title("Unit Converter")
st.caption("by Kiera Hearty")

labels = [f"{a} → {b}" for a, b in CONVERSIONS]
choice = st.selectbox("Conversion", labels)
value = st.number_input("Value", value=1.0)

from_unit, to_unit = CONVERSIONS[labels.index(choice)]
result = convert(value, from_unit, to_unit)
st.write(f"{value} {from_unit} = {round(result, 4)} {to_unit}")
