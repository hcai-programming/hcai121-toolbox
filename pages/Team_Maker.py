import streamlit as st
from toolbox.team_maker import make_teams, parse_names

st.set_page_config(page_title="Team Maker", page_icon="👥")

st.title("Team Maker")
st.caption("William Kinyashi")

st.write("Enter a list of names and choose a team size to generate random groups.")

raw_names = st.text_area(
    "Names (one per line or comma-separated):",
    height=150,
    placeholder="Alice\nBob\nCharlie\nDiana\nEvan\nFiona",
)

group_size = st.number_input("Team Size:", min_value=1, value=2, step=1)

if st.button("Shuffle & Create Teams", type="primary"):
    names = parse_names(raw_names)
    if not names:
        st.warning("Please enter at least one name.")
        st.session_state["teams"] = []
    else:
        st.session_state["teams"] = make_teams(names, int(group_size))

if st.session_state.get("teams"):
    st.subheader("Generated Teams")
    teams = st.session_state["teams"]
    cols = st.columns(min(len(teams), 3))

    for idx, team in enumerate(teams):
        with cols[idx % 3]:
            with st.container(border=True):
                st.markdown(f"**Team {idx + 1}**")
                for member in team:
                    st.write(f"- {member}")
