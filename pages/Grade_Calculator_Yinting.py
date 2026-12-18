import streamlit as st
from toolbox.grade_calculator_yinting import weighted_average, required_final_score

st.title("Grade Calculator")
st.caption("by Yinting Zhuo")

st.header("Weighted Average")

num = st.number_input("Number of grades", min_value=1, max_value=20, value=3)

scores = []
weights = []

for i in range(num):
    score = st.number_input(f"Grade {i + 1} (%)", 0.0, 100.0)
    weight = st.number_input(f"Weight {i + 1}", 0.0, 100.0)
    scores.append(score)
    weights.append(weight)

if st.button("Calculate Average"):
    if sum(weights) == 0:
        st.error("Total weight must be greater than zero.")
    else:
        average = weighted_average(scores, weights)
        st.success(f"Weighted average: {average:.2f}%")

st.header("Final Exam Calculator")

current = st.number_input("Current grade (%)", 0.0, 100.0)
final_weight = st.number_input("Final exam weight (%)", 1.0, 100.0)
target = st.number_input("Target grade (%)", 0.0, 100.0)

if st.button("Calculate Required Score"):
    result = required_final_score(current, final_weight, target)

    if result is None:
        st.error("Your target grade is impossible to reach.")
    elif result == 0:
        st.success("Your target grade is already secured.")
    else:
        st.success(f"Required final exam score: {result:.2f}%")
