import streamlit as st
from toolbox.AHS_unit_converter import conversion_pairs, convert_unit, find_conversion_pair

st.title("Unit Converter")
st.caption("by Anika Sharma")

METRICS = {
    "Length": "mile",
    "Weight": "pound",
    "Temperature": "Fahrenheit",
    "Volume": "cup"
}

def reset_form():
    selected_metric = st.session_state["metric_type"]
    new_start_unit = METRICS[selected_metric]
    st.session_state["starting_value"] = 1.0
    st.session_state["output_value"] = convert_unit(new_start_unit, 1.0)[1]

def sync_from_input():
    st.session_state["output_value"] = convert_unit(
        starting_unit=starting_unit_choice,
        starting_value=st.session_state["starting_value"]
    )[1]

def sync_from_output():
    st.session_state["starting_value"] = convert_unit(
        starting_unit=output_unit_choice,
        starting_value=st.session_state["output_value"]
    )[1]

metric_type = st.selectbox(
    "Metric Type",
    list(METRICS),
    key="metric_type",
    on_change=reset_form,
)

starting_unit_choice = METRICS[metric_type]
output_unit_choice = conversion_pairs[starting_unit_choice]

if "starting_value" not in st.session_state:
    st.session_state["starting_value"] = 1.0
if "output_value" not in st.session_state:
    sync_from_input()

st.number_input(
    starting_unit_choice,
    key="starting_value",
    step = 1.0,
    format="%0.4f",
    on_change=sync_from_input,
)

st.number_input(
    output_unit_choice,
    key="output_value",
    step = 1.0,
    format="%0.4f",
    on_change=sync_from_output,
)

st.button("Reset", on_click=reset_form)