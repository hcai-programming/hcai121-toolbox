import random
from pathlib import Path


def load_words() -> list[str]:
    words_file = Path("data/answers.txt")
    if words_file.exists():
        words = [line.strip().lower() for line in words_file.read_text().splitlines() if line.strip()]
        if words:
            return words
    return ["python", "stream", "planet", "garden", "silver", "castle"]


class HangmanGame:
    def __init__(self, secret_word: str | None = None, max_lives: int = 6):
        if secret_word is None:
            secret_word = random.choice(load_words())
        self.secret_word = secret_word.strip().lower()
        self.max_lives = max_lives
        self.lives = max_lives
        self.guessed_letters: set[str] = set()

    def guess(self, letter: str) -> str:
        letter = letter.strip().lower()
        if len(letter) != 1 or not letter.isalpha():
            return "Please enter a single letter (a-z)."
        if self.is_over():
            return "The game is already over."
        if letter in self.guessed_letters:
            return f"You already guessed '{letter}'."
        self.guessed_letters.add(letter)
        if letter in self.secret_word:
            return f"Good guess! '{letter}' is in the word."
        self.lives -= 1
        return f"Sorry, '{letter}' is not in the word."

    def masked_word(self) -> str:
        return " ".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.secret_word
        )

    def is_won(self) -> bool:
        return all(letter in self.guessed_letters for letter in self.secret_word)

    def is_lost(self) -> bool:
        return self.lives <= 0 and not self.is_won()

    def is_over(self) -> bool:
        return self.is_won() or self.is_lost()
