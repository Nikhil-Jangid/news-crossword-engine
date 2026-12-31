"""How the creator improves: read the plays -> work out a change -> limit it -> log it."""
import json
from .creator import BUCKETS, LEVELS
from .llm import CREATOR, INT, STR, arr, ask, obj
from .player import PERSONAS

LOW, HIGH = 5, 6


def summarise(words, plays):
    """Facts computed by code, so the model reasons over real numbers."""
    mean = {p: sum(x["words_solved"] for s in plays for x in s if x["persona"] == p) / len(plays) for p in PERSONAS}
    rows = []
    for w in words:
        row = {"answer": w["answer"], "clue": w["clue"], "bucket": w["bucket"], "topic": w["topic"], "level": w["level"]}
        for p in PERSONAS:
            seen = [next((a["guess"] for a in x["attempts"] if a["word"] == w["id"]), None)
                    for s in plays for x in s if x["persona"] == p]
            row[p] = {"solved": f"{sum(g == w['answer'] for g in seen)}/{len(seen)}",
                      "wrong_guesses": sorted({g for g in seen if g and g != w["answer"]}),
                      "never_reached": sum(g is None for g in seen)}
        rows.append(row)
    rates = {}
    for b in BUCKETS:
        for p in PERSONAS:
            g = [next((a["guess"] for a in x["attempts"] if a["word"] == w["id"]), None) == w["answer"]
                 for w in words if w["bucket"] == b for s in plays for x in s if x["persona"] == p]
            if g:
                rates.setdefault(b, {})[p] = round(sum(g) / len(g), 2)
    gap = sum(max(LOW - m, 0, m - HIGH) for m in mean.values())
    return {"average_solved": {p: round(m, 2) for p, m in mean.items()},
            "official_solved": {x["persona"]: x["words_solved"] for x in plays[0]},
            "gave_up": {p: sum(x["gave_up"] for s in plays for x in s if x["persona"] == p) for p in PERSONAS},
            "distance_from_target": round(gap, 2), "solve_rate_by_bucket": rates, "words": rows}


def _limit_mix(old, new):
    """Total stays 8, and at most 2 words change bucket per round."""
    new = {b: max(0, min(8, int(new[b]))) for b in BUCKETS}
    if sum(new.values()) != 8:
        return dict(old)
    out = dict(old)
    for _ in range(2):
        up = max(BUCKETS, key=lambda b: new[b] - out[b])
        down = min(BUCKETS, key=lambda b: new[b] - out[b])
        if new[up] <= out[up]:
            break
        out[up] += 1
        out[down] -= 1
    return out


def improve(strategy, history):
    counts = obj(**{b: INT for b in BUCKETS})
    system = f"""You run a daily news crossword and tune how it is made, using only how three readers played.
Every reader sees all headlines. Each also reads full articles on one topic: sports_fan, entertainment_fan, current_affairs_fan.
They stop after 3, 4 and 6 misses in a row respectively.
GOAL: every reader solves {LOW} or {HIGH} of 8 words, on average. Fewer is too hard, more is too easy. All three play the same puzzle.

What you control:
- mix: how many of the 8 words come from each bucket. headline = word is in a headline. A topic bucket = word is only in that topic's article text.
- difficulty: clue level 1 to 5 for each bucket. {json.dumps(LEVELS)}
- lessons: up to 8 short, general rules for choosing answers and writing clues. This is the full list, so keep, edit or drop old ones. Never name specific answers or stories; tomorrow's news is different.

Work out WHY readers missed or solved words. Look at solve rates by bucket, wrong guesses and words never reached after giving up.
Predict the effect on all three readers. Small samples are noisy, so weigh every round so far, not just the latest.
Limits per round: at most 2 words change bucket, and each difficulty moves by at most 1. The mix must add up to 8."""
    user = json.dumps({"current_strategy": strategy, "rounds_so_far": history}, ensure_ascii=False)
    got = ask(CREATOR, system, user, obj(diagnosis=STR, mix=counts, difficulty=counts, lessons=arr(STR),
                                         expected_effect=STR), "high")
    new = {"version": strategy["version"] + 1, "mix": _limit_mix(strategy["mix"], got["mix"]),
           "difficulty": {b: max(1, min(5, max(d - 1, min(d + 1, got["difficulty"][b]))))
                          for b, d in strategy["difficulty"].items()},
           "lessons": [x.strip() for x in got["lessons"]][:8]}
    changes = [f"{k} {b}: {strategy[k][b]} -> {new[k][b]}" for k in ("mix", "difficulty") for b in BUCKETS
               if strategy[k][b] != new[k][b]]
    changes += [f"lesson added: {x}" for x in new["lessons"] if x not in strategy["lessons"]]
    changes += [f"lesson dropped: {x}" for x in strategy["lessons"] if x not in new["lessons"]]
    return new, {"diagnosis": got["diagnosis"], "changes": changes or ["no change"],
                 "expected_effect": got["expected_effect"]}
