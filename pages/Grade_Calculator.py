import streamlit as st

from toolbox.grade_calculator import needed_on_final, weighted_average

st.title("Grade Calculator")
st.caption("by Amari Wheeler")

st.write("Enter your scores and weights, then see your current average "
         "and what you need on the final.")

count = st.number_input("How many graded categories so far?",
                        min_value=1, max_value=10, value=3, step=1)

scores, weights = [], []
for i in range(int(count)):
    col1, col2 = st.columns(2)
    scores.append(col1.number_input(f"Score {i + 1} (%)", min_value=0.0,
                                    value=0.0, key=f"score{i}"))
    weights.append(col2.number_input(f"Weight {i + 1} (%)", min_value=0.0,
                                     max_value=100.0, value=0.0,
                                     key=f"weight{i}"))

final_weight = st.number_input("Weight of the final exam (%)",
                               min_value=0.0, max_value=100.0, value=0.0)
target = st.number_input("Target course grade (%)", min_value=0.0,
                         value=90.0)

try:
    st.subheader("Results")
    st.write(f"Current weighted average: "
             f"**{weighted_average(scores, weights):.1f}%**")
    needed = needed_on_final(scores, weights, final_weight, target)
    if needed <= 0:
        st.success("You already have your target grade, whatever you score "
                   "on the final.")
    elif needed > 100:
        st.warning(f"You would need {needed:.1f}% on the final, so the "
                   "target isn't reachable without extra credit.")
    else:
        st.info(f"You need **{needed:.1f}%** on the final to get "
                f"{target:.0f}%.")
except ValueError as error:
    st.error(str(error))
