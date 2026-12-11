import streamlit as st
from toolbox.tic_tac_toe_freiren import Board

st.title("Tic-Tac-Toe")
st.caption("by Nicolas Freire")

#rerun this whole file after every click, board is kept in st.session_state
if "tic_tac_toe_board" not in st.session_state:
    st.session_state["tic_tac_toe_board"] = Board()
board = st.session_state["tic_tac_toe_board"]

st.write("You are X. Click an empty square to play.")

#3x3 grid with buttons, if there is click, make the move and computer plays
for row in range(3):
    columns = st.columns(3)
    for column in range(3):
        label = board.squares[row][column] or "·"
        if columns[column].button(label, key=f"square_{row}_{column}"):
            # make_move returns False if the square is taken or the game is over.
            if board.make_move(row, column, "X") and board.winner() is None:
                board.computer_move()
            # Rerun so the whole board is drawn again with the new moves.
            st.rerun()

winner = board.winner()
if winner == "X":
    st.success("You win!")
elif winner == "O":
    st.error("The computer wins.")
elif board.is_draw():
    st.info("It's a draw.")

if st.button("New game"):
    st.session_state["tic_tac_toe_board"] = Board()
    st.rerun()
