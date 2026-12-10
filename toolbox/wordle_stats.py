"""Wordle Stats"""


class WordleStats:
    """Keep tracks of stats when playing wordle."""

    def __init__(self):
        self.plays = 0
        self.won = 0
        self.guesses = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

    def record_guess(self, won, num_guesses):
        self.plays += 1
        if won:
            self.won = self.won + 1
            self.guesses[num_guesses] += 1

    def winner_percentage(self):
        if self.plays > 0:
            print(round(self.won / self.plays, 2))
            return round(self.won / self.plays * 100, 2)
        return 0.00
