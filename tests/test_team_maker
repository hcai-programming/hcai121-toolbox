import pytest
from toolbox.team_maker import make_teams, parse_names


def test_parse_names():
    raw = "Alice, Bob\nCharlie\n\n  Diana , Evan  "
    assert parse_names(raw) == ["Alice", "Bob", "Charlie", "Diana", "Evan"]
    assert parse_names("   \n , ") == []


def test_make_teams_exact_division():
    names = ["Alice", "Bob", "Charlie", "Diana"]
    teams = make_teams(names, group_size=2, seed=42)

    assert len(teams) == 2
    assert all(len(team) == 2 for team in teams)
    # Verify every original member is present once
    assert sorted([member for team in teams for member in team]) == sorted(names)


def test_make_teams_with_remainder():
    names = ["Alice", "Bob", "Charlie", "Diana", "Evan"]
    teams = make_teams(names, group_size=2, seed=42)

    assert len(teams) == 3
    assert len(teams[0]) == 2
    assert len(teams[1]) == 2
    assert len(teams[2]) == 1


def test_make_teams_invalid_inputs():
    assert make_teams([], group_size=3) == []
    with pytest.raises(ValueError):
        make_teams(["Alice", "Bob"], group_size=0)
