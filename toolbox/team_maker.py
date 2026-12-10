import random


def parse_names(raw_text: str) -> list[str]:
    """Splits raw text by newlines or commas and strips whitespace."""
    if not raw_text:
        return []
    return [
        name.strip()
        for line in raw_text.splitlines()
        for name in line.split(",")
        if name.strip()
    ]


def make_teams(
    names: list[str], group_size: int, seed: int | None = None
) -> list[list[str]]:
    """Shuffles a list of names and divides them into groups of group_size."""
    if group_size < 1:
        raise ValueError("Group size must be at least 1.")
    if not names:
        return []

    shuffled = list(names)
    rng = random.Random(seed)
    rng.shuffle(shuffled)

    return [
        shuffled[i : i + group_size]
        for i in range(0, len(shuffled), group_size)
    ]
