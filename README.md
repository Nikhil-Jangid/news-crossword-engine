# A crossword engine that learns

A creator agent turns one day's news into a 9×9, 8-word crossword. A player agent solves it as three
personas. After each puzzle the creator reads how they played, updates its own strategy and tries again.

**Results in one line:** on six days of news it never trained on, 43 of 54 plays hit the target with the learned
strategy, against 11 of 54 with the starting one. [WRITEUP.md](WRITEUP.md) is the one-page summary.

## Words used here

| Term | Meaning |
|---|---|
| Persona | One of three simulated readers: sports, entertainment or current affairs fan |
| Target | Each persona solves 5 or 6 of the 8 words |
| Play | One persona trying one puzzle. Each puzzle gets 9 plays: 3 personas, 3 times each |
| Official play | A persona's first play. This is the one saved in the puzzle file |
| Distance | How far each persona's average is outside 5 to 6, added up. 0 is perfect |
| Strategy | What the creator can change: word mix, clue difficulty and written lessons |
| Baseline | A puzzle made with the starting strategy, for comparison |
| Final | A puzzle made with the strategy learned after 5 rounds |

## Run it

Needs Python 3.10+ (no packages), [Claude Code](https://code.claude.com/docs) installed and logged in,
and a free [Guardian API key](https://open-platform.theguardian.com/access/).

```bash
echo 'GUARDIAN_API_KEY=your-key' > .env

# Check the saved results (no key or Claude needed)
python3 check_puzzle.py runs/main/puzzles/*.json
python3 -m unittest tests.test_engine

# Run everything again from scratch, in a new folder
python3 run.py train --out runs/new     # all 5 learning rounds, about 12 minutes
python3 run.py final --out runs/new     # final puzzles, plus baselines to compare
```

Without `--out`, the commands use `runs/main`, where finished puzzles are reused and not made again. If a run
stops, for example at a usage limit, run the same command and it continues. `--days` chooses other dates.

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

## Where to find the results

| Path | What it is |
|---|---|
| `runs/main/puzzles/` | **The three final puzzles, with their official plays** |
| `runs/main/improvement_log.md` | **The improvement log, written by the code: one entry per round** |
| `runs/main/comparison.md` | Starting and learned strategies on the three final days |
| `runs/extra-days/comparison.md` | The same comparison on three more days |
| `runs/rule-check/` | How the player's general-knowledge rule was tested |
| `runs/first-run/` | **Old run, replaced by `runs/main`.** Kept so the whole process is visible |

Inside a run folder, `round-N.json` is a training puzzle with every play, `update-N.json` is what the creator
changed after it, and `strategy_final.json` is what it had learned by the end.

The first run was replaced because its player rejected ordinary words such as DONKEY. The rule was fixed using
separate days (19-20 December), then all 5 rounds were run again from the starting strategy.

Article text is not in this repo. It belongs to the Guardian and is downloaded again when needed.
