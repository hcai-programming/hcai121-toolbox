import pytest

from toolbox.grade_calculator import needed_on_final, weighted_average


def test_weighted_average():
    assert weighted_average([90, 80], [50, 50]) == pytest.approx(85)


def test_needed_on_final():
    # earned = 0.3*80 + 0.3*90 = 51, so (90 - 51) / 0.4 = 97.5
    assert needed_on_final([80, 90], [30, 30], 40, 90) == pytest.approx(97.5)


def test_target_already_secured():
    assert needed_on_final([100], [60], 40, 50) <= 0


def test_weights_must_add_to_100():
    with pytest.raises(ValueError):
        needed_on_final([80], [50], 20, 90)


def test_negative_score_rejected():
    with pytest.raises(ValueError):
        weighted_average([-5], [100])
