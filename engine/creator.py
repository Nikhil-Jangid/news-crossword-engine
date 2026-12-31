"""The creator: news + strategy -> puzzle."""
import re
from concurrent.futures import ThreadPoolExecutor
from . import grid
from .llm import BOOL, CHECKER, CREATOR, STR, arr, ask, obj

BUCKETS = ("headline", "sports", "entertainment", "current_affairs")
LEVELS = {
    1: "very gentle: a plain definition almost anyone could solve, plus a touch of today's news",
    2: "easy: a clear definition or description, tied to today's story",
    3: "medium: describes the answer's role in today's story, with a fair general hint",
    4: "tricky: relies on a specific detail of the story, with only a light general hint",
    5: "hard: only someone who remembers the story's details would get it",
}


def start_strategy():
    """Deliberately neutral: an even split and medium clues. Nothing about the target is baked in."""
    return {"version": 0, "mix": {b: 2 for b in BUCKETS},
            "difficulty": {b: 3 for b in BUCKETS}, "lessons": []}


def _tokens(text):
    text = re.sub(r"[’']s\b", "", text)
    return {t.upper() for t in re.findall(r"(?<![\w’'-])[A-Za-z]{3,9}(?![\w-])", text)}


def _lessons(s):
    return "\n".join("- " + x for x in s["lessons"]) or "- (none yet)"


def candidates(articles, strategy, avoid=()):
    by_id = {a["id"]: a for a in articles}
    in_headlines = set().union(*(_tokens(a["title"]) for a in articles))
    want = "\n".join(f"- {b}: at least {max(8, 4 * strategy['mix'][b])}" for b in BUCKETS if strategy["mix"][b])
    system = f"""You choose answers for a daily news crossword that people should enjoy.
Suggest answers taken from today's articles. Rules:
- One word, 3 to 9 letters, A-Z only, spelled exactly as in the article. Mix lengths; include plenty of 4 to 6 letter words.
- Recognisable people, places, teams, titles or concrete nouns that matter to the story. No filler words, abbreviations, or obscure minor names.
- Avoid answers that make light of deaths, abuse or disasters.
- At most 3 answers per article, spread over many articles.

Each answer belongs to one group:
- headline: the word appears in one of today's headlines
- sports / entertainment / current_affairs: the word is in that topic's article text but in NO headline
How many we need:
{want}

Lessons from earlier puzzles:
{_lessons(strategy)}"""
    news = "\n\n".join(f"[{a['id']}] ({a['topic']}) {a['title']}\n{a['body'][:3500]}" for a in articles)
    got = ask(CREATOR, system, news, obj(candidates=arr(obj(answer=STR, article=STR))), "medium")
    pool, seen = [], set(avoid)
    for c in got["candidates"]:
        word, a = c["answer"].upper().strip(), by_id.get(c["article"].strip("[]"))
        # Code, not the model, decides whether a word is real and who could have seen it.
        if not a or word in seen or word not in _tokens(a["title"] + " \n " + a["body"]):
            continue
        if word in in_headlines and word not in _tokens(a["title"]):
            a = next(x for x in articles if word in _tokens(x["title"]))
        seen.add(word)
        pool.append({"answer": word, "article": a["id"], "topic": a["topic"],
                     "bucket": "headline" if word in in_headlines else a["topic"]})
    return pool


def _leaks(answer, clue):
    squashed = re.sub(r"[^a-z]", "", clue.lower())
    stem = answer.lower()[:max(4, len(answer) - 2)]
    return answer.lower() in squashed or any(t.startswith(stem) for t in re.findall(r"[a-z]+", clue.lower()))


def _write(words, by_id, strategy, notes):
    system = f"""You write clues for a daily news crossword. Make them lively, fair and fun to solve.
- At most 14 words. One clear answer. Match the answer's part of speech and number.
- Every fact must come from the given article. Don't add outside facts about the news.
- Never use the answer, part of it, or a word from the same root.
- Don't copy the headline. No "according to the article".
- Follow the level given for each word:
{chr(10).join(f'  {k} = {v}' for k, v in LEVELS.items())}

Lessons from earlier puzzles:
{_lessons(strategy)}"""
    user = "\n\n".join(
        f"ID {w['id']} | ANSWER {w['answer']} | LEVEL {strategy['difficulty'][w['bucket']]}"
        + (f" | FIX: {notes[w['id']]}" if w["id"] in notes else "")
        + f"\nArticle: {by_id[w['article']]['title']}\n{by_id[w['article']]['body']}" for w in words)
    got = ask(CREATOR, system, user, obj(clues=arr(obj(id=STR, clue=STR))), "medium")
    return {c["id"].upper(): c["clue"].strip() for c in got["clues"]}


def _check(word, clue, article):
    if not clue:
        return "no clue was written"
    if _leaks(word["answer"], clue):
        return f"the clue '{clue}' gives away the answer"
    got = ask(CHECKER, """You fact-check one crossword clue against its source article.
ok = true only if the clue is accurate, every news claim in it is supported by the article, and the answer fits the clue
in meaning and grammar. Ordinary general knowledge in the clue is fine. Otherwise ok = false and say briefly what to fix.""",
              f"CLUE: {clue}\nANSWER: {word['answer']}\n\nARTICLE: {article['title']}\n{article['body']}",
              obj(ok=BOOL, problem=STR), "low")
    return "" if got["ok"] else f"'{clue}': {got['problem']}"


def write_clues(words, by_id, strategy):
    """Write, check and rewrite. Returns the words that still fail after 3 tries."""
    todo, notes = list(words), {}
    for _ in range(3):
        clues = _write(todo, by_id, strategy, notes)
        with ThreadPoolExecutor(8) as ex:
            problems = list(ex.map(lambda w: _check(w, clues.get(w["id"], ""), by_id[w["article"]]), todo))
        for w, p in zip(todo, problems):
            w["clue"] = clues.get(w["id"], "")
            notes[w["id"]] = p
        todo = [w for w, p in zip(todo, problems) if p]
        if not todo:
            break
    return todo


def create(articles, strategy, seed=0, log=print):
    by_id = {a["id"]: a for a in articles}
    pool, banned = candidates(articles, strategy), set()
    for turn in range(4):
        usable = [w for w in pool if w["answer"] not in banned]
        built = grid.build(usable, strategy["mix"], seed + turn)
        if not built:
            log(f"    {len(usable)} candidates don't fit the mix; asking for more")
            pool += candidates(articles, strategy, {w["answer"] for w in pool})
            continue
        rows, words = built
        failed = write_clues(words, by_id, strategy)
        if not failed:
            return {"grid": rows, "words": words}
        log(f"    no accurate clue for {[w['answer'] for w in failed]}; rebuilding without them")
        banned |= {w["answer"] for w in failed}
    raise RuntimeError("Could not build a valid puzzle")
