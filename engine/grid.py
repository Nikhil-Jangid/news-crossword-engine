"""Fit 8 words into a 9x9 grid: randomised placement with restarts. No AI."""
import random, time

SIZE = 9


def _fits(cells, word, r, c, across):
    dr, dc = (0, 1) if across else (1, 0)
    end_r, end_c = r + dr * (len(word) - 1), c + dc * (len(word) - 1)
    if min(r, c) < 0 or end_r >= SIZE or end_c >= SIZE:
        return 0
    if (r - dr, c - dc) in cells or (end_r + dr, end_c + dc) in cells:
        return 0
    crossings, previous = 0, False
    for i, ch in enumerate(word):
        y, x = r + dr * i, c + dc * i
        if (y, x) in cells:
            if cells[y, x] != ch:
                return 0
            if previous:
                return 0  # two filled cells in a row: lying along another word, not crossing it
            crossings, previous = crossings + 1, True
            continue
        previous = False
        if (y + dc, x + dr) in cells or (y - dc, x - dr) in cells:
            return 0  # touching a parallel word would create an unlisted word
    return crossings if crossings < len(word) else 0


def _options(cells, word):
    out = []
    for (y, x), ch in cells.items():
        for i, w in enumerate(word):
            if w == ch:
                for r, c, across in ((y, x - i, True), (y - i, x, False)):
                    n = _fits(cells, word, r, c, across)
                    if n:
                        out.append((n, r, c, across))
    return out


def _attempt(pool, mix, rng, per_article):
    need = [b for b, n in mix.items() for _ in range(n)]
    rng.shuffle(need)
    cells, placed, used, score = {}, [], {}, 0
    for bucket in need:
        choices = [w for w in pool if w["bucket"] == bucket and used.get(w["article"], 0) < per_article
                   and all(w["answer"] != p["answer"] for p in placed)]
        rng.shuffle(choices)
        for w in choices:
            word = w["answer"]
            if not placed:
                across = rng.random() < .5
                a, b = rng.randrange(SIZE), rng.randrange(SIZE - len(word) + 1)
                spot = (0, a, b, True) if across else (0, b, a, False)
            else:
                spots = _options(cells, word)
                if not spots:
                    continue
                spot = max(spots, key=lambda s: (s[0], rng.random()))
            n, r, c, across = spot
            for i, ch in enumerate(word):
                cells[(r, c + i) if across else (r + i, c)] = ch
            placed.append({**w, "row": r + 1, "col": c + 1, "direction": "across" if across else "down"})
            used[w["article"]] = used.get(w["article"], 0) + 1
            score += n
            break
        else:
            return None
    return score, cells, placed


def build(pool, mix, seed=0, seconds=6):
    """Return (rows, words) with the most crossings found, or None if the mix can't be fitted."""
    rng = random.Random(seed)
    for per_article in (1, 2):
        best, stop = None, time.time() + seconds
        while time.time() < stop:
            got = _attempt(pool, mix, rng, per_article)
            if got and (best is None or got[0] > best[0]):
                best = got
        if best:
            _, cells, placed = best
            starts = sorted({(w["row"], w["col"]) for w in placed})
            for w in placed:
                w["id"] = f"{starts.index((w['row'], w['col'])) + 1}{w['direction'][0].upper()}"
            placed.sort(key=lambda w: (int(w["id"][:-1]), w["id"][-1]))
            return ["".join(cells.get((r, c), "#") for c in range(SIZE)) for r in range(SIZE)], placed
    return None
