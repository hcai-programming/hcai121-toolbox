import random
class Board:
    def __init__(self, name):
        self.name = name
        #This is where the board is made
        self.board = [
            ["", "", ""],
            ["", "", ""],
            ["", "", ""],
        ]
    def make_move(self, row, column, mark):
        #This make sure the move is not outside game board
        if not (0 <= row < 3 and 0 <= column < 3):
            return False
        #This stop the player from take spot on the board
        if self.board[row][column] != "":
            return False
        self.board[row][column] = mark
        return True
    def print_board(self):
        for row in self.board:
            print(row)
    def winner(self):
        # this check if all three spot in row are the same 
        for row in self.board:
            if row[0] == row[1] == row[2] != "":
                return row[0]
        # this chec if all three spot same but for the columns 
        for i in range(3):
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                return self.board[0][i]
        # this check both directions diagonally
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            return self.board[0][2]
        return None
    # IF there is still an empty spot, the game will not end
    def is_draw(self):
        for row in self.board:
            if "" in row:
                return False
        return self.winner() is None
    def computer_move(self):
        empty = []
        for row in range(3):
            for column in range(3):
                if self.board[row][column] == "":
                    empty.append((row, column))
        if len(empty) == 0:
            return False
        # Have the computer randommly pick randomly one of the empty spots
        row, column = random.choice(empty)
        return self.make_move(row, column, "o")


