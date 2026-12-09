from toolbox.YW_grade_calculator import valid_weights, calculate_grade, required_grade


def test_valid_weights():
    weights = [30, 30, 40]
    assert valid_weights(weights) == True


def test_invalid_weights():
    assert valid_weights([20, 30, 40]) == False
    assert valid_weights([40, 40, 40]) == False


def test_calculate_grade():
    weights = [30, 30, 40]
    grades = [80, 90, 100]
    result = calculate_grade(weights, grades)
    assert result == 91


def test_required_grade():
    weights = [30, 30, 40]
    grades = [80, 90, 0]
    graded = [True, True, False]
    result = required_grade(weights, grades, graded, 90)
    assert result == 97.5


def test_unachievable_target():
    weights = [30, 30, 40]
    grades = [70, 60, 0]
    graded = [True, True, False]
    result = required_grade(weights, grades, graded, 90)
    assert result == 127.5


def test_all_graded():
    weights = [30, 30, 40]
    grades = [80, 90, 100]
    graded = [True, True, True]
    result = required_grade(weights, grades, graded, 90)
    assert result is None
