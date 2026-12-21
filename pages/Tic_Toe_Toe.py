import streamlit as st
from toolbox.tic_tac_toe import Board

st.title("Tic-Tac-Toe")
st.write("You are X and the computer is O")

if "game" not in st.session_state:
    st.session_state.game = Board("Tic-Tac-Toe")
game = st.session_state.game

if st.button("Restart Game"):
    st.session_state.game = Board("Tic-Tac-Toe")
    st.rerun()

for row in range(3):
    columns = st.columns(3)

    for column in range(3):
        mark = game.board[row][column]

        if columns[column].button(
            mark or " ",
            key=f"{row}-{column}"
        ):
            if game.winner() is None and not game.is_draw():
                if game.make_move(row, column, "x"):
                    if game.winner() is None and not game.is_draw():
                        game.computer_move()
                    st.rerun()
if game.winner() == "x":
    st.success("You win!")
elif game.winner() == "o":
    st.error("Computer wins!")
elif game.is_draw():
    st.write("It's a draw!")