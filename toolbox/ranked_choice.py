
def parse_soi(text):
    """Parse PrefLib .soi text and return a dict with title, candidates, and ballots."""
    title = ""
    id_to_name = {}
    ballots = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if line.startswith("# TITLE:"):
            title = line.split(":", 1)[1].strip()
        elif line.startswith("# ALTERNATIVE NAME "):
            left, right = line.split(":", 1)
            candidate_id = int(left.split()[-1])
            candidate_name = right.strip().strip('"')
            id_to_name[candidate_id] = candidate_name
        elif line.startswith("#"):
            continue
        else:
            count_str, order_str = line.split(":", 1)
            count = int(count_str.strip())
            order_str = order_str.strip()

            if order_str:
                ballot = [id_to_name[int(cid.strip())] for cid in order_str.split(",")]
            else:
                ballot = []

            ballots.extend([ballot] * count)

    return {
        "title": title,
        "candidates": list(id_to_name.values()),
        "ballots": ballots,
    }


def read_soi_file(filename):
    """Read a PrefLib .soi file from disk and parse it."""
    with open(filename, encoding="utf-8") as f:
        return parse_soi(f.read())

def total_ballots(ballots):
    return len(ballots)

def dict_choice_helper(ballots, rank_choice) -> dict[str, int]:
    name_votes = {}
    
    for ballot in ballots: 
        if 0 <= rank_choice < len(ballot):
            name_votes[ballot[rank_choice]] = name_votes.get(ballot[rank_choice], 0) + 1

    return name_votes

def first_choice_votes(ballots):
    return dict_choice_helper(ballots, rank_choice=0)

def given_choice_votes(ballots, choice_num):
    return dict_choice_helper(ballots, rank_choice=choice_num-1)

def ballot_length_distribution(ballots):
    ballots_len = {}

    for ballot in ballots:
        length = len(ballot)
        ballots_len[length] = ballots_len.get(length, 0) + 1

    # filled in for any missing lengths so bar charts look clean
    if ballots_len:
        ballots_len = {k: ballots_len.get(k, 0) for k in range(max(ballots_len) + 1)}
    
    return ballots_len


def count_ballots_by_length(ballots, target_len):
    count = 0
    for ballot in ballots:
        if len(ballot) == target_len:
            count += 1
    return count

def blank_ballots(ballots):
    return count_ballots_by_length(ballots, 0)

def bullet_votes(ballots):
    return count_ballots_by_length(ballots, 1)

def complete_rankings(ballots, max_ranks):
    if max_ranks <= 0:
        raise ValueError("Invalid max rank provided")
    return count_ballots_by_length(ballots, max_ranks)

def instant_runoff(ballots, candidates):
    """Run instant-runoff voting and return the winner and round-by-round tallies."""
    if not candidates:
        return {"winner": None, "rounds": []}

    active = set(candidates)
    rounds = []
    round_num = 1

    while active:
        # 1. Start every active candidate at 0 votes for this round
        counts = {c: 0 for c in sorted(active)}
        exhausted = 0

        # 2. Give each ballot to its first choice that is still active
        for ballot in ballots:
            choice = None
            for candidate in ballot:
                if candidate in active:
                    choice = candidate
                    break

            if choice is not None:
                counts[choice] += 1
            else:
                exhausted += 1

        active_votes = sum(counts.values())

        # If no active votes remain (e.g., all ballots were blank)
        if active_votes == 0:
            rounds.append({
                "round": round_num,
                "counts": counts,
                "exhausted": exhausted,
                "eliminated": None,
            })
            return {"winner": None, "rounds": rounds}

        # 3. Check if the leader has strictly more than 50% (or is the last one left)
        leader = max(counts, key=counts.get)
        if counts[leader] > active_votes / 2 or len(active) == 1:
            rounds.append({
                "round": round_num,
                "counts": counts,
                "exhausted": exhausted,
                "eliminated": None,
            })
            return {"winner": leader, "rounds": rounds}

        # 4. Otherwise, eliminate the candidate with the fewest votes and repeat
        loser = min(counts, key=counts.get)
        rounds.append({
            "round": round_num,
            "counts": counts,
            "exhausted": exhausted,
            "eliminated": loser,
        })
        active.remove(loser)
        round_num += 1