from toolbox.hangman import HangmanGame


def test_initial_masked_word():
    game = HangmanGame(secret_word="crane", max_lives=6)
    assert game.masked_word() == "_ _ _ _ _"
    assert game.lives == 6
    assert not game.is_over()


def test_correct_and_wrong_guesses():
    game = HangmanGame(secret_word="crane", max_lives=6)
    game.guess("c")
    assert game.masked_word() == "c _ _ _ _"
    game.guess("z")
    assert game.lives == 5
    assert "z" in game.guessed_letters


def test_duplicate_guess_does_not_lose_life():
    game = HangmanGame(secret_word="crane", max_lives=6)
    game.guess("z")
    game.guess("z")
    assert game.lives == 5


def test_win_and_lose_conditions():
    win_game = HangmanGame(secret_word="cat", max_lives=6)
    for ch in ("c", "a", "t"):
        win_game.guess(ch)
    assert win_game.is_won() and win_game.is_over()

    lose_game = HangmanGame(secret_word="cat", max_lives=1)
    lose_game.guess("z")
    assert lose_game.is_lost() and lose_game.is_over()
