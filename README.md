# A crossword engine that learns

A creator agent turns one day's news into a 9×9, 8-word crossword. A player agent solves it as three
personas. After each puzzle the creator reads how they played, updates its own strategy and tries again.

## Run it

Needs Python 3.10+ (no packages), [Claude Code](https://code.claude.com/docs) installed and logged in,
and a free [Guardian API key](https://open-platform.theguardian.com/access/).

```bash
echo 'GUARDIAN_API_KEY=your-key' > .env

python run.py train                     # all 5 learning rounds, no manual steps
python run.py final                     # 3 unseen days: trained vs starting strategy
python check_puzzle.py runs/main/puzzles/*.json
python -m unittest tests.test_engine
```

Results are already in `runs/main`, and finished rounds are reused. To run from
scratch, add `--out runs/new`. Use `--days` to choose other dates. If a run stops (for example at a
usage limit), run the same command again and it resumes.

## How it works

| Step | Who | File |
|---|---|---|
| Get one day's news, keep only articles from that date | Python | `engine/news.py` |
| Suggest answers from the articles | Claude Opus 5.6 | `engine/creator.py` |
| Confirm each answer is in its article, and whether a headline shows it | Python | `engine/creator.py` |
| Fit 8 words into the grid | Python search | `engine/grid.py` |
| Write clues at the strategy's difficulty | Claude Opus 5.6 | `engine/creator.py` |
| Fact-check each clue against its article | Claude Sonnet 5.6 | `engine/creator.py` |
| Play as three personas | Claude Haiku 5.5 | `engine/player.py` |
| Measure the plays, then choose what to change | Python, then Opus | `engine/learn.py` |

**What the creator can change:** the mix of headline and article-only words, clue difficulty for each
group, and a list of up to 8 written lessons. Each round may move at most 2 words and 1 difficulty level.

**What the player can see:** clues, letters already solved, all headlines, and full articles on its own
topic only. Each model call is a new isolated process with no tools, memory or answers. Python counts
misses and ends the game. Guesses are marked right or wrong at once, and each word gets one attempt.

**Keeping the player human:** a model knows far more than a person. A guess counts only if the word was
in something that persona read, or the player classes it as everyday or a household name, not fan knowledge.
`runs/rule-check` shows how this rule was tested.

## Output

`runs/main/improvement_log.md` is the log written by the code. `comparison.md` compares the starting and
trained strategies. `puzzles/` holds the three puzzles. The other files keep every play and strategy version.

`runs/extra-days` repeats the comparison on three more unseen days. `WRITEUP.md` has the one-page summary.

`runs/first-run` is an earlier complete run, kept for honesty. Its player used a stricter knowledge rule that rejected
ordinary words such as DONKEY, so the rule was fixed on trial days and all 5 rounds were run again from the start.

Article text is not in this repo: it belongs to the Guardian and is downloaded again when needed.
