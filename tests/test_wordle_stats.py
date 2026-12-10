from toolbox.wordle_stats import WordleStats


def test_rounding():
    stats = WordleStats()

    stats.record_guess(True, 2)
    stats.record_guess(True, 2)
    stats.record_guess(True, 2)
    stats.record_guess(True, 1)
    stats.record_guess(True, 3)
    stats.record_guess(True, 3)
    stats.record_guess(True, 3)
    stats.record_guess(True, 3)
    stats.record_guess(True, 3)
    stats.record_guess(True, 4)
    stats.record_guess(True, 4)
    stats.record_guess(True, 5)
    stats.record_guess(True, 6)
    stats.record_guess(False, 7)
    stats.record_guess(False, 7)
    stats.record_guess(False, 7)
    stats.record_guess(False, 7)
    stats.record_guess(False, 7)
    stats.record_guess(False, 7)

    # 13 wons out of 19 plays
    assert stats.winner_percentage() == 68.42
