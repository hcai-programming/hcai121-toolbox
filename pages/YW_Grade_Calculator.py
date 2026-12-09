import streamlit as st
from toolbox.YW_grade_calculator import valid_weights, calculate_grade, required_grade

st.title("Grade Calculator")
st.caption("by Yile Wang")

st.write("Enter the weights and grades for your course.")

num_sections = st.number_input("Number of sections", min_value=1, value=3, step=1)

weights = []
grades = []
graded = []

for i in range(num_sections):
    st.subheader(f"Section {i + 1}")

    name = st.text_input("Section name", key=f"name_{i}")
    weight = st.slider("Weight (%)", 0, 100, 0, key=f"weight_{i}")
    completed = st.checkbox("Graded", key=f"completed_{i}")
    grade = st.slider("Grade (%)", 0, 100, 80, key=f"grade_{i}",
                      disabled=not completed)

    weights.append(weight)
    grades.append(grade)
    graded.append(completed)

st.write("Total Weight:", sum(weights), "%")

if not valid_weights(weights):
    st.warning("Total weight must equal 100%.")

elif all(graded):
    final_grade = calculate_grade(weights, grades)
    st.success(f"Final Grade: {final_grade}%")

else:
    target = st.slider("Target Grade (%)", 0, 100, 90)
    needed = required_grade(weights, grades, graded, target)

    if needed is None:
        final_grade = calculate_grade(weights, grades)
        st.success(f"Final Grade: {final_grade}%")

    elif needed > 100:
        st.write(f"Required Average Grade: {needed}%")
        st.warning("Your target grade is not achievable.")

    elif needed <= 0:
        st.success("You have already secured your target grade.")

    else:
        st.success(f"Required Average Grade: {needed}%")
