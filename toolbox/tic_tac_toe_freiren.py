from random import choice


class Board:
    def __init__(self):
        self.squares = [["" for _ in range(3)] for _ in range(3)]

    def make_move(self, row, column, mark):
        if mark not in ("X", "O") or not (0 <= row < 3 and 0 <= column < 3):
            return False
        if self.squares[row][column] or self.winner() is not None:
            return False

        self.squares[row][column] = mark
        return True

    def winner(self):
        lines = self.squares.copy()
        for column in range(3):
            lines.append([self.squares[row][column] for row in range(3)])
        lines.append([self.squares[index][index] for index in range(3)])
        lines.append([self.squares[index][2 - index] for index in range(3)])

        for first, second, third in lines:
            if first and first == second == third:
                return first
        return None

    def empty_squares(self):
        return [
            (row, column)
            for row in range(3)
            for column in range(3)
            if self.squares[row][column] == ""
        ]

    def is_draw(self):
        return not self.empty_squares() and self.winner() is None

    def computer_move(self):
        available = self.empty_squares()
        if not available:
            return False

        row, column = choice(available)
        return self.make_move(row, column, "O")
