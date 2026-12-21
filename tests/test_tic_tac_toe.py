from toolbox.tic_tac_toe import Board

def test_make_move():
    board = Board("test")
    assert board.make_move(0, 0, "x")
    assert board.board[0][0] == "x"

def test_winner():
    board = Board("test")
    board.make_move(0, 2, "x")
    board.make_move(1, 2, "x")
    board.make_move(2, 2, "x")
    assert board.winner() == "x"

def test_draw():
    board = Board("test")
    board.board = [
        ["x", "o", "x"],
        ["x", "o", "o"],
        ["o", "x", "x"]
    ]
    assert board.is_draw()