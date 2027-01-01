# A crossword engine that learns

**Result.** On six days the creator had not trained on, its learned strategy put 43 of 54 plays on target (5 or 6 words solved). Its starting strategy managed 11 of 54. Average distance from the target fell from 3.28 to 0.61.

| | Starting strategy | Learned strategy |
|---|---|---|
| 3 final days (28, 29, 31 Dec) | 9/27 on target | 17/27 |
| 3 extra days (26, 27, 30 Dec) | 2/27 | 26/27 |

It was better on four days, tied on one (31 Dec) and worse on one (29 Dec). In the official plays of the three final puzzles, 5 of 9 scores were on target; the other four were 7, so the puzzles still lean slightly easy.

## Key choices
- **Claude proposes, Python decides.** Opus picks answers and writes clues, and Sonnet fact-checks each clue against its article. Python confirms the source of every word, builds the grid, counts misses and measures results.
- **A small, cheap player (Haiku).** Every call is a new process with no memory, tools or answers.
- **Limited learning.** The creator can change the word mix, clue difficulty and up to 8 written lessons, in small steps, so each round's effect can be read.
- **The Guardian** for news, because it gives full articles for an exact date.

## What I rejected
- **Letting a model build the grid:** a search is reliable and can be tested.
- **Fine-tuning:** five rounds is far too little data, and written lessons can be read and checked.
- **My first full run.** The player had to estimate how many people in 100 would know an answer, and ordinary words like DONKEY were rejected. The improvement was not convincing. I fixed the rule on separate trial days, froze it and reran all five rounds from the start. The first run is in `runs/first-run`.

## What the creator learned
Distance from target by round: 2.0, 4.3, 3.0, 0.7, 0.7.
1. Harder clues alone swung the puzzles from too easy (round 2) to too hard (round 3).
2. The mix of words mattered more. Everyone sees the headlines, so they are common ground. It moved from 2 headline words to 5, plus one word for each fan.
3. Each clue should say what form of answer it wants, after readers gave a person's name where a title was needed.

## Is the improvement real?
I think so, since it held on unseen days against the starting strategy on the same news. But six days is a small sample, and everything was measured with simulated players, not people. I added the three extra days after seeing the first three, to test the result further. I had also seen those extra days in the first run, though this creator had not.

## Where the player is unlike a real person
- It remembers every headline perfectly. The learned recipe relies on this, so real people would probably score lower.
- It always solves words from its own topic, and never gets bored or distracted.
- A model judges what is "general knowledge". In testing, that rule let through more fan-only names than I had aimed for (`runs/rule-check`).
- Hitting 5 or 6 does not prove a puzzle is fun. I tried the final puzzles without having read that day's news, and many clues confused me because I had not heard of the people or events. The player always knows the headlines, so it could not show this. Next I would use fewer surnames, add a fair general hint to every clue, and test with real readers.
