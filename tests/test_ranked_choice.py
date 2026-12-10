import pytest
from toolbox.ranked_choice import (
    ballot_length_distribution,
    blank_ballots,
    bullet_votes,
    complete_rankings,
    first_choice_votes,
    given_choice_votes,
    instant_runoff,
    parse_soi,
    total_ballots,
)


def test_ballot_statistics():
    # Example directly from PROJECTS.md (4 candidates: Ana, Ben, Cy, Di)
    ballots = [["Ana"], ["Ana", "Ben"], ["Ben", "Ana", "Cy", "Di"], []]

    assert total_ballots(ballots) == 4
    assert first_choice_votes(ballots) == {"Ana": 2, "Ben": 1}
    assert given_choice_votes(ballots, 2) == {"Ben": 1, "Ana": 1}
    assert bullet_votes(ballots) == 1
    assert complete_rankings(ballots, 4) == 1
    assert blank_ballots(ballots) == 1
    assert ballot_length_distribution(ballots) == {0: 1, 1: 1, 2: 1, 3: 0, 4: 1}


def test_complete_rankings_invalid_max_ranks():
    ballots = [["Ana"], []]
    with pytest.raises(ValueError):
        complete_rankings(ballots, 0)


def test_parse_soi():
    sample_soi = """
    # TITLE: Mini Election
    # NUMBER ALTERNATIVES: 3
    # ALTERNATIVE NAME 1: "Ana"
    # ALTERNATIVE NAME 2: "Ben"
    # ALTERNATIVE NAME 3: "Cy"
    2: 1,2
    1: 3
    1:
    """
    result = parse_soi(sample_soi)

    assert result["title"] == "Mini Election"
    assert result["candidates"] == ["Ana", "Ben", "Cy"]
    assert result["ballots"] == [
        ["Ana", "Ben"],
        ["Ana", "Ben"],
        ["Cy"],
        [],
    ]


def test_instant_runoff_first_round_majority():
    candidates = ["Ana", "Ben", "Cy"]
    ballots = [["Ana", "Ben"], ["Ana"], ["Ana", "Cy"], ["Ben"], ["Cy"]]

    irv = instant_runoff(ballots, candidates)

    assert irv["winner"] == "Ana"
    assert len(irv["rounds"]) == 1
    assert irv["rounds"][0]["eliminated"] is None


def test_instant_runoff_transfer_and_exhausted():
    candidates = ["Ana", "Ben", "Cy"]
    ballots = [
        ["Ana", "Ben"],
        ["Ana"],
        ["Ana"],
        ["Ben", "Cy"],
        ["Ben", "Ana"],
        ["Ben"],
        ["Cy", "Ben"],  # transfers to Ben after Cy is eliminated
        ["Cy"],         # becomes exhausted after Cy is eliminated
        [],             # exhausted from Round 1
    ]

    irv = instant_runoff(ballots, candidates)

    assert irv["winner"] == "Ben"
    assert len(irv["rounds"]) == 2
    assert irv["rounds"][0]["counts"] == {"Ana": 3, "Ben": 3, "Cy": 2}
    assert irv["rounds"][0]["exhausted"] == 1
    assert irv["rounds"][0]["eliminated"] == "Cy"
    assert irv["rounds"][1]["counts"] == {"Ana": 3, "Ben": 4}
    assert irv["rounds"][1]["exhausted"] == 2
    assert irv["rounds"][1]["eliminated"] is None