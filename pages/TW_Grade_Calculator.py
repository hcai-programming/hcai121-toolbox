import streamlit as st
from toolbox.tw_grade_calculator import weighted_average, final_score_needed

st.title("Grade Calculator")

scores = []
weights = []

for i in range(5):
    score = st.number_input(f"Score {i+1}", 0, 100, 0)
    weight = st.number_input(f"Weight {i+1} (%)", 0, 100, 20)
    scores.append(score)
    weights.append(weight)

final_weight = st.number_input("Final exam weight (%)", 1, 100, 20)
target = st.number_input("Target grade (%)", 0, 100, 90)

if st.button("Calculate"):
    if sum(weights) + final_weight != 100:
        st.error("Weights must add up to 100%.")
    else:
        current = weighted_average(scores, weights)
        needed = final_score_needed(scores, weights, final_weight, target)

        st.write(f"Current grade: {current}%")

        if needed == "impossible":
            st.error("Target is impossible given current grade.")
        elif needed == "achieved":
            st.success("You've already reached your target! You can skip the final exam.")
        else:
            st.success(f"You need {needed}% on the final exam.")