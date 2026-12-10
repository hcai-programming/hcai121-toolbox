import streamlit as st
from toolbox.wordle import WordleGame
from toolbox.wordle_stats import WordleStats

st.title("Wordle with Stats")
st.caption("by Eric Pacuit")

# A colored square for each status.
BOXES = {"green": "🟩", "yellow": "🟨", "gray": "⬜"}

# The page reruns after every click; session_state keeps values between runs.
if "wordle_game" not in st.session_state:
    st.session_state["wordle_game"] = WordleGame(answer="crane")
game = st.session_state["wordle_game"]

# Stats for this visit (reset when the page is reloaded).
if "wordle_stats" not in st.session_state:
    st.session_state["wordle_stats"] = WordleStats()
stats = st.session_state["wordle_stats"]

# Whether to show balloons on this run.
if "celebrate" not in st.session_state:
    st.session_state["celebrate"] = False

# A form reruns the page only when submitted (Guess or Enter), not on
# every keystroke.  clear_on_submit empties the box after each guess.
if not game.over():
    with st.form("guess_form", clear_on_submit=True):
        word = st.text_input("Your guess (a 5-letter word)", max_chars=5)
        submitted = st.form_submit_button("Guess")
        word = word.strip().lower()  # accept "CRANE" or " crane"
    if submitted:
        if len(word) < 5:
            st.error(f"'{word}' has only {len(word)} letters.")
        elif not game.guess(word):
            st.error(f"'{word}' is not in the word list.")
        elif game.over():
            # This guess ended the game; record it once.
            stats.record_guess(game.won(), len(game.history))
            if game.won():
                st.session_state["celebrate"] = True
            # The form was drawn before this guess; rerun to hide it.
            st.rerun()

if not game.over():
    st.caption(f"Guesses left: {6 - len(game.history)}")

# Each item in game.history is (guess, feedback); feedback is a list of
# (letter, status) pairs.
for guess, feedback in game.history:
    st.write(
        "  ".join(BOXES[status] + " " + letter.upper() for letter, status in feedback)
    )

if game.won():
    st.success(f"You got it in {len(game.history)} guesses!")
elif game.over():
    st.error(f"Out of guesses. The word was {game.answer.upper()}.")

# Show the balloons once, then turn the flag off.
if st.session_state["celebrate"]:
    st.balloons()
    st.session_state["celebrate"] = False

# Share the result by showing the squares without the letters.  Use st.code to get a copy button in the upper right.
if game.over():
    if game.won():
        result = f"{len(game.history)}/6"
    else:
        result = "X/6"
    rows = []
    for guess, feedback in game.history:
        rows.append("".join(BOXES[status] for letter, status in feedback))
    st.code("Wordle " + result + "\n" + "\n".join(rows), language=None)

# The board above shows the old game, so rerun to show the new one.
if st.button("New game"):
    st.session_state["wordle_game"] = WordleGame(answer="crane")
    st.rerun()

# Stats in the sidebar, once a game has been played.
if stats.plays > 0:
    st.sidebar.write(f"Number of plays: {stats.plays}")
    st.sidebar.metric(
        label="Win %",
        value=f"{stats.winner_percentage()}%",
    )
    st.sidebar.bar_chart(
        stats.guesses,
        color="red",
        horizontal=True,
        x_label="Number of Guesses",
        y_label="Total",
    )
