
import pytest
from toolbox.grade_calculator_yinting import weighted_average, required_final_score


def test_weighted_average():
    assert weighted_average([90, 80], [50, 50]) == 85


def test_different_weights():
    assert weighted_average([90, 80], [70, 30]) == 87


def test_required_final_score():
    assert required_final_score(80, 50, 85) == pytest.approx(90)


def test_target_already_secured():
    assert required_final_score(90, 20, 70) == 0


def test_impossible_target():
    assert required_final_score(60, 20, 90) is None
