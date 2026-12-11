from toolbox.tw_grade_calculator import weighted_average, final_score_needed


def test_weighted_average():
    assert weighted_average([90, 80], [50, 50]) == 85


def test_target_reached():
    assert final_score_needed([100, 100], [40, 40], 20, 75) == "achieved"


def test_impossible_target():
    assert final_score_needed([0, 0], [50, 40], 10, 100) == "impossible"