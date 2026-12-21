import streamlit as st
from toolbox.hangman import HangmanGame

st.title("Hangman")
st.caption("by Xavier Brown")

if "hangman_game" not in st.session_state:
    st.session_state.hangman_game = HangmanGame()
if "hangman_message" not in st.session_state:
    st.session_state.hangman_message = "Guess a letter to start!"

game: HangmanGame = st.session_state.hangman_game

st.subheader(f"Word: `{game.masked_word()}`")
st.write(f"**Lives left:** {game.lives} / {game.max_lives}")
st.write(
    "**Guessed letters:** " + (", ".join(sorted(game.guessed_letters)) if game.guessed_letters else "None yet")
)
st.info(st.session_state.hangman_message)

if not game.is_over():
    with st.form("guess_form", clear_on_submit=True):
        letter = st.text_input("Enter one letter:", max_chars=1)
        if st.form_submit_button("Guess"):
            st.session_state.hangman_message = game.guess(letter)
            st.rerun()
else:
    if game.is_won():
        st.success(f"You won! The word was **{game.secret_word}**.")
    else:
        st.error(f"Game over! The word was **{game.secret_word}**.")

if st.button("New Game"):
    st.session_state.hangman_game = HangmanGame()
    st.session_state.hangman_message = "New game started! Guess a letter."
    st.rerun()
