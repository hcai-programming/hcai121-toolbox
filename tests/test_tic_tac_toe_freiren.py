import pytest

from toolbox.tic_tac_toe_freiren import Board


@pytest.mark.parametrize(
    "squares",
    [[(0, 0), (0, 1), (0, 2)], [(0, 1), (1, 1), (2, 1)],
     [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)],],
    ids=["row", "column", "main_diagonal", "other_diagonal"],
)
def test_three_matching_marks_win(squares):
    board = Board()
    for row, column in squares:
        assert board.make_move(row, column, "X")
    assert board.winner() == "X"
    assert not board.is_draw()
    assert not board.computer_move()


def test_full_board_without_a_winner_is_a_draw():
    board = Board()
    for row, marks in enumerate(("XOX", "XOO", "OXX")):
        for column, mark in enumerate(marks):
            assert board.make_move(row, column, mark)

    assert board.winner() is None
    assert board.is_draw()
    assert not board.computer_move()


def test_cannot_overwrite_a_square():
    board = Board()
    assert board.make_move(1, 1, "X")
    assert not board.make_move(1, 1, "O")
    assert board.squares[1][1] == "X"

#This is an additional test to ensure that the computer plays exactly one empty square when making a move.
def test_computer_plays_exactly_one_empty_square():
    board = Board()
    assert board.make_move(0, 0, "X")
    before = board.empty_squares()

    assert board.computer_move()

    played = set(before) - set(board.empty_squares())
    assert len(played) == 1
    row, column = played.pop()
    assert board.squares[row][column] == "O"
    assert board.squares[0][0] == "X"
