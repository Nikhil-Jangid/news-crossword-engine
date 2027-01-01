"""One day's news from the Guardian Open Platform, cached in data/."""
import json, os, random, re, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = {
    "sports": "sport|football",
    "entertainment": "film|music|tv-and-radio|culture|stage",
    "current_affairs": "politics|business|technology|world|uk-news|us-news|australia-news",
}
PER_TOPIC = {"sports": 12, "entertainment": 12, "current_affairs": 14}


def _key():
    if os.environ.get("GUARDIAN_API_KEY"):
        return os.environ["GUARDIAN_API_KEY"]
    env = ROOT / ".env"
    for line in env.read_text().splitlines() if env.exists() else []:
        if line.startswith("GUARDIAN_API_KEY="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("No Guardian key found. Put GUARDIAN_API_KEY=your-key in a file named .env (see README).")


def _pick(rows, n, rng):
    """Round-robin over sections so one busy section can't crowd out the rest."""
    groups = {}
    for r in rows:
        groups.setdefault(r["sectionId"], []).append(r)
    for g in groups.values():
        rng.shuffle(g)
    out = []
    while len(out) < n and any(groups.values()):
        for g in groups.values():
            if g and len(out) < n:
                out.append(g.pop())
    return out


def load(day):
    cache = ROOT / "data" / f"{day}.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    if day >= datetime.now(timezone.utc).date().isoformat():
        raise RuntimeError(f"{day} is not over yet (UTC), so its news is incomplete. Try again tomorrow.")
    rng, articles = random.Random(day), []
    for topic, sections in SECTIONS.items():
        q = urllib.parse.urlencode({
            "section": sections, "from-date": day, "to-date": day, "type": "article",
            "page-size": 50, "show-fields": "headline,bodyText", "api-key": _key()})
        with urllib.request.urlopen("https://content.guardianapis.com/search?" + q, timeout=30) as r:
            rows = json.load(r)["response"]["results"]
        # Length window: skips stubs and very long reads, so personas always get complete articles.
        rows = [r for r in rows if r["webPublicationDate"][:10] == day
                and 1200 <= len(r["fields"].get("bodyText", "")) <= 9000]
        for r in _pick(rows, PER_TOPIC[topic], rng):
            articles.append({"topic": topic, "title": re.sub(r"<[^>]+>", "", r["fields"]["headline"]).strip(),
                             "url": r["webUrl"], "date": day, "body": r["fields"]["bodyText"]})
    rng.shuffle(articles)
    for i, a in enumerate(articles):
        a["id"] = f"N{i + 1}"
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(json.dumps(articles, ensure_ascii=False, indent=1), encoding="utf-8")
    return articles
