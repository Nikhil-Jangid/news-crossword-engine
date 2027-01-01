# A crossword engine that learns

**Goal:** each of three simulated readers should solve 5 or 6 of the 8 words. I call a play that does this "on target". Each puzzle is played 9 times (3 readers, 3 plays each).

**Result:** I compared the creator's starting strategy with the one it learned, on the same news. It never trained on any of these days.

| Plays on target | Starting strategy | Learned strategy |
|---|---|---|
| The 3 final puzzles (28, 29, 31 Dec) | 9 of 27 | **17 of 27** |
| 3 extra test days (26, 27, 30 Dec) | 2 of 27 | **26 of 27** |

The learned strategy was better on four days, about the same on 31 Dec and worse on 29 Dec. The plays saved in the three puzzle files (one per reader) have 5 of 9 scores on target. The other four are 7, so the puzzles are still slightly easy.

## Key choices
- **Claude proposes, Python decides.** Opus picks answers and writes clues, and Sonnet fact-checks each clue. Python confirms every word is in the news, builds the grid, counts misses and measures results.
- **A small, cheap model (Haiku) as the player.** Each call starts fresh, with no memory, tools or answers.
- **Small learning steps.** Each round, the creator can adjust the word mix, clue difficulty and its written lessons.
- **The Guardian for news,** because it gives full articles for an exact date.

## What I rejected
- **Letting a model build the grid:** a Python search is reliable and can be tested.
- **Fine-tuning:** five rounds is too little data, and written lessons can be read and checked.
- **My first full run:** the player's "would an ordinary person know this?" rule was too strict and rejected words like DONKEY. That run showed no convincing improvement. I fixed the rule using separate days, then reran all five rounds from the start.

## What the creator learned
Average words solved by the three readers in each round: 6.4, 7.4, 4.0, 5.7, 5.1.
1. Harder clues alone swung the puzzles from too easy (round 2) to too hard (round 3).
2. The word mix mattered more. Every reader sees the headlines, so it moved from 2 headline words to 5, plus one word for each reader's own topic.
3. A clue should say what kind of answer it wants, such as a surname or a job title.

## Is the improvement real?
I think so, because it held up on news the creator had not seen. But six days is a small sample and the readers are simulated. I added the extra days after seeing the first three results, as a further test. I had seen those days in my first run, but this creator had not.

## Where the player is unlike a real person
- It has every headline in front of it while playing, and the learned mix relies on that. Real people would probably score lower.
- It always solved its own topic's words on the test days, and it never gets bored.
- A model decides what counts as general knowledge, and it lets some fan-only names through.
- It can't say if a puzzle is fun. I tried the final puzzles without reading that day's news, and many clues confused me because I didn't know the people or events. Next I would use fewer surnames, add a fair general hint to every clue and test with real readers.
