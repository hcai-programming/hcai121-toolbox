import streamlit as st
from toolbox.ranked_choice import (
    ballot_length_distribution,
    blank_ballots,
    bullet_votes,
    complete_rankings,
    first_choice_votes,
    instant_runoff,
    parse_soi,
    read_soi_file,
    total_ballots,
    given_choice_votes
)

SAMPLE_FILES = {
    "2009 Minneapolis Board of Estimate & Taxation": "data/00018-00000004.soi",
    "2009 Minneapolis Park & Rec Commissioner": "data/00018-00000002.soi",
}

st.title("Ranked-Choice Ballots (PrefLib)")
st.caption("by Jilin Feng")
st.write("Analyze ranked-choice ballots from a PrefLib `.soi` file.")

choice = st.selectbox("Sample election", list(SAMPLE_FILES))
uploaded = st.file_uploader("Or upload a .soi file", type=["soi"])

if uploaded is not None:
    election = parse_soi(uploaded.getvalue().decode("utf-8"))
else:
    election = read_soi_file(SAMPLE_FILES[choice])

candidates = election["candidates"]
ballots = election["ballots"]
length_dist = ballot_length_distribution(ballots)
max_ranks = max(length_dist) if length_dist else 0




st.subheader(election["title"] or "Uploaded Election")
st.write(f"Total ballots: **{total_ballots(ballots)}**")
st.write(f"Bullet votes (ranked 1 candidate): **{bullet_votes(ballots)}**")
if max_ranks > 0:
    st.write(f"Complete rankings (filled all {max_ranks} ranks): **{complete_rankings(ballots, max_ranks)}**")
st.write(f"Blank ballots: **{blank_ballots(ballots)}**")




st.subheader("Votes by Rank Choice")
if max_ranks > 1:
    rank_num = st.selectbox("Select rank to inspect", list(range(1, max_ranks + 1)))
else:
    rank_num = 1

rank_votes = first_choice_votes(ballots) if rank_num == 1 else given_choice_votes(ballots, rank_num)
st.bar_chart(rank_votes)
for name, votes in rank_votes.items():
    st.write(f"- {name}: **{votes}**")



st.subheader("Ballot Lengths (0, 1, 2, ... candidates ranked)")
st.bar_chart({f"{k} ranked": v for k, v in length_dist.items()})
for length, count in length_dist.items():
    st.write(f"- Ranked {length}: **{count}** ballots")



st.subheader("Instant-Runoff Voting")
irv = instant_runoff(ballots, candidates)
if irv["winner"] is not None:
    st.success(f"Winner: **{irv['winner']}**")
for r in irv["rounds"]:
    st.write(f"**Round {r['round']}** (exhausted ballots: {r['exhausted']})")
    for name, votes in r["counts"].items():
        st.write(f"- {name}: {votes}")
    if r["eliminated"] is not None:
        st.write(f"Eliminated: *{r['eliminated']}*")