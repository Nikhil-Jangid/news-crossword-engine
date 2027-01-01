"""python run.py train | baseline | final | compare   (each resumes where it stopped)"""
import argparse, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from check_puzzle import check
from engine import creator, learn, news, player

ROOT = Path(__file__).resolve().parent
TRAIN = ["2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25"]
FINAL = ["2026-12-28", "2026-12-29", "2026-12-31"]
PLAYS = 3  # independent plays per puzzle; the first is the official one


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def puzzle_round(puzzle_id, day, strategy, path):
    """Create one puzzle, play it, save everything. Reused as-is if it already exists."""
    if path.exists():
        done = read(path)
        if done["puzzle"]["news_date"] != day:
            raise RuntimeError(f"{path} holds {done['puzzle']['news_date']}, not {day}. Move it away first.")
        return done
    articles = news.load(day)
    by_id = {a["id"]: a for a in articles}
    print(f"  {puzzle_id}: creating from {day}", flush=True)
    made = creator.create(articles, strategy)
    for w in made["words"]:
        w["level"] = strategy["difficulty"][w["bucket"]]
    plays = player.play_all(made["words"], articles, PLAYS)
    puzzle = {"puzzle_id": puzzle_id, "news_date": day, "grid": made["grid"], "words": [
        {**{k: w[k] for k in ("id", "direction", "row", "col", "answer", "clue", "topic")},
         "source": {"title": by_id[w["article"]]["title"], "url": by_id[w["article"]]["url"], "published_date": day}}
        for w in made["words"]], "plays": plays[0]}
    errors = check(puzzle)
    if errors:
        raise RuntimeError(f"{puzzle_id} failed check_puzzle: {errors}")
    record = {"puzzle": puzzle, "strategy": strategy, "all_plays": plays,
              "summary": learn.summarise(made["words"], plays)}
    save(path, record)
    print(f"  {puzzle_id}: average solved {record['summary']['average_solved']}", flush=True)
    return record


def write_log(out, entries):
    save(out / "improvement_log.json", entries)
    md = ["# Improvement log", "", "Written by `run.py`. Target: each persona solves 5 or 6 of 8.",
          f"Each puzzle is played {PLAYS} times; the first play is the official score.", ""]
    for e in entries:
        s = e["result"]
        md += [f"## Round {e['round']} ({e['news_date']}), strategy v{e['strategy_used']['version']}", "",
               f"Mix {e['strategy_used']['mix']}, clue level {e['strategy_used']['difficulty']}", "",
               "| Persona | Official | Average | Gave up |", "|---|---|---|---|"]
        md += [f"| {p} | {s['official_solved'][p]}/8 | {s['average_solved'][p]} | {s['gave_up'][p]}/{PLAYS} |"
               for p in player.PERSONAS]
        md += ["", f"Total distance from target: **{s['distance_from_target']}**", "",
               f"**Diagnosis:** {e['diagnosis']}", "", "**Changed:**", *[f"- {c}" for c in e["changes"]], "",
               f"**Expected effect:** {e['expected_effect']}", ""]
    (out / "improvement_log.md").write_text("\n".join(md), encoding="utf-8")


def train(out, days):
    strategy, entries, history = creator.start_strategy(), [], []
    save(out / "strategy_v0.json", strategy)
    for n, day in enumerate(days, 1):
        print(f"Round {n}/{len(days)}", flush=True)
        rec = puzzle_round(f"round-{n}", day, strategy, out / f"round-{n}.json")
        history.append({"round": n, "mix": strategy["mix"], "difficulty": strategy["difficulty"], **rec["summary"]})
        step = out / f"update-{n}.json"
        if not step.exists():
            new, why = learn.improve(strategy, history)
            save(step, {"strategy": new, "why": why})
        update = read(step)
        entries.append({"round": n, "news_date": day, "strategy_used": strategy, "result": rec["summary"], **update["why"]})
        strategy = update["strategy"]
        write_log(out, entries)
        print("  changed: " + "; ".join(update["why"]["changes"][:8]), flush=True)
    save(out / "strategy_final.json", strategy)


def baseline(out, days):
    """Starting strategy on the final days. Needs no training, so it can run alongside it."""
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(lambda j: puzzle_round(f"baseline-{j[0]}", j[1], creator.start_strategy(),
                                           out / f"baseline-{j[0]}.json"), enumerate(days, 1)))


def final(out, days):
    """Trained and starting strategies on the same unseen days, side by side."""
    arms = {"final": read(out / "strategy_final.json"), "baseline": creator.start_strategy()}
    jobs = [(arm, i, d) for arm in arms for i, d in enumerate(days, 1)]
    for d in days:
        news.load(d)
    with ThreadPoolExecutor(3) as ex:
        recs = list(ex.map(lambda j: puzzle_round(f"{j[0]}-{j[1]}", j[2], arms[j[0]], out / f"{j[0]}-{j[1]}.json"), jobs))
    for (arm, i, _), r in zip(jobs, recs):
        if arm == "final":
            save(out / "puzzles" / f"final-{i}.json", r["puzzle"])
    compare(out, days)


def compare(out, days):
    lines = ["# Starting vs trained strategy, same unseen days", "",
             f"Average words solved over {PLAYS} plays. On target = single plays that landed on 5 or 6.", "",
             "| Strategy | News day | Sports | Entertainment | Current affairs | Distance | On target |", "|---|---|---|---|---|---|---|"]
    for arm in ("baseline", "final"):
        dist, hit, total = [], 0, 0
        for i, d in enumerate(days, 1):
            r = read(out / f"{arm}-{i}.json")
            s, scores = r["summary"], [x["words_solved"] for g in r["all_plays"] for x in g]
            h = sum(5 <= x <= 6 for x in scores)
            dist.append(s["distance_from_target"]); hit += h; total += len(scores)
            lines.append(f"| {arm} | {d} | " + " | ".join(str(s["average_solved"][p]) for p in player.PERSONAS)
                         + f" | {s['distance_from_target']} | {h}/{len(scores)} |")
        lines.append(f"| **{arm} overall** | | | | | **{sum(dist) / len(dist):.2f}** | **{hit}/{total}** |")
    (out / "comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=["train", "baseline", "final", "compare"])
    ap.add_argument("--out", default="runs/main")
    ap.add_argument("--days", nargs="+", help="override the news dates")
    a = ap.parse_args()
    days = a.days or (TRAIN if a.command == "train" else FINAL)
    try:
        {"train": train, "baseline": baseline, "final": final, "compare": compare}[a.command](ROOT / a.out, days)
    except RuntimeError as e:
        sys.exit(f"Stopped: {e}")
