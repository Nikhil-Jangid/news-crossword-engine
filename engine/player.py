"""The player: three fixed personas. Python enforces what they read, misses and giving up."""
from concurrent.futures import ThreadPoolExecutor
import re
from .llm import PLAYER, STR, ask, obj

PERSONAS = {
    "sports_fan": ("sports", "cricket, football and other sports", 3),
    "entertainment_fan": ("entertainment", "films, music and celebrities", 4),
    "current_affairs_fan": ("current_affairs", "politics, business and technology", 6),
}
# A model remembers far more than a person. An answer the persona did not read today only counts
# if it is general knowledge. Named groups are steadier than asking the model for a percentage.
KNOWN_BY = ("everyday", "famous", "followers", "obscure")
GENERAL_KNOWLEDGE = ("everyday", "famous")
SCHEMA = obj(word=STR, guess=STR, known_by={"type": "string", "enum": list(KNOWN_BY)})

SYSTEM = """You are an ordinary newspaper reader solving a small news crossword. You follow {likes}.
This morning you read the full articles below, and only glanced at the headlines of everything else.

Pick ONE unsolved clue, the one you feel surest about, and answer it.
- Use what you read today, the letters already filled in, and everyday general knowledge.
- You are not an expert outside your interests. If nothing comes to mind, return an empty guess.
- The guess must be one word in capital letters A-Z that fits the pattern.
Return the clue id in "word" and your answer in "guess".
In "known_by", say who would know this answer without having read today's news:
- everyday: an ordinary word, animal, object, or well-known country or city
- famous: a true household name. A teenager and a grandparent who both ignore this subject would know it (Shakespeare, Coca-Cola, the Olympics)
- followers: known mainly to people who follow the subject. This covers most athletes, managers, politicians, actors, singers, characters, documentaries and specialist terms, even award winners. If torn between famous and followers, choose followers
- obscure: known to few people, or the clue only makes sense to someone who read the story
Judge the public, not yourself: you recognise far more names than most people do.

ALL OF TODAY'S HEADLINES
{headlines}

ARTICLES YOU READ IN FULL
{articles}"""


def system_prompt(persona, articles):
    topic, likes, _ = PERSONAS[persona]
    return SYSTEM.format(
        likes=likes, headlines="\n".join("- " + a["title"] for a in articles),
        articles="\n\n".join(f"## {a['title']}\n{a['body']}" for a in articles if a["topic"] == topic))


def _pattern(word, solved):
    known = {}
    for w in solved:
        for i, ch in enumerate(w["answer"]):
            known[(w["row"], w["col"] + i) if w["direction"] == "across" else (w["row"] + i, w["col"])] = ch
    r, c = word["row"], word["col"]
    return "".join(known.get((r, c + i) if word["direction"] == "across" else (r + i, c), "_")
                   for i in range(len(word["answer"])))


def _read_today(persona, articles):
    topic = PERSONAS[persona][0]
    text = " ".join(a["title"] + " " + (a["body"] if a["topic"] == topic else "") for a in articles)
    return set(re.findall(r"[A-Z]+", text.upper()))


def play(persona, words, articles, ask=ask):
    """Each word gets one attempt. Right answers lock in; the model never receives unsolved answers."""
    limit, system = PERSONAS[persona][2], system_prompt(persona, articles)
    read = _read_today(persona, articles)
    left, solved, attempts, streak = {w["id"]: w for w in words}, [], [], 0
    while left and streak < limit:
        clues = "\n".join(f"{i}: {w['clue']} | {_pattern(w, solved)} ({len(w['answer'])} letters)"
                          for i, w in left.items())
        got = ask(PLAYER, system, "Unsolved clues:\n" + clues, SCHEMA, "low")
        wid = got["word"].strip().upper()
        guess = "".join(ch for ch in got["guess"].upper() if "A" <= ch <= "Z")
        if guess not in read and got["known_by"] not in GENERAL_KNOWLEDGE:
            guess = ""  # the model knows it, but this reader would not
        if wid not in left:  # named a clue that isn't open: counts as a blank on the first open one
            wid, guess = next(iter(left)), ""
        word = left.pop(wid)
        attempts.append({"word": wid, "guess": guess})
        if guess == word["answer"]:
            solved.append(word)
            streak = 0
        else:
            streak += 1
    return {"persona": persona, "attempts": attempts, "gave_up": streak >= limit, "words_solved": len(solved)}


def play_all(words, articles, times=1):
    """`times` independent sets of plays. The first set is the official one."""
    with ThreadPoolExecutor(12) as ex:
        jobs = [[ex.submit(play, p, words, articles) for p in PERSONAS] for _ in range(times)]
        return [[j.result() for j in row] for row in jobs]
