# Improvement log

Written by `run.py`. Target: each persona solves 5 or 6 of 8.
Each puzzle is played 3 times; the first play is the official score.

## Round 1 (2026-12-21), strategy v0

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 3, 'sports': 3, 'entertainment': 3, 'current_affairs': 3}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 6/8 | 6.33 | 0/3 |
| entertainment_fan | 4/8 | 4.33 | 0/3 |
| current_affairs_fan | 6/8 | 5.67 | 0/3 |

Total distance from target: **1.0**

**Diagnosis:** Only one round so far (3 plays per reader), so this is a tentative reading. The sports fan is slightly too high (6.33), the entertainment fan too low (4.33) and the current affairs fan on target (5.67). Headline words were solved by everyone, and each reader solved 100% of their own topic, so the differences come from the off-topic words. Sports was all or nothing: 100% for the sports fan and 0% for the other two. Both answers were a club city or a manager's surname, with clues that relied on football knowledge. Entertainment was the most open bucket: the sports fan solved 67% and the current affairs fan 83%, because the clues had strong general definitions (a famous award, a common noun). Current affairs was partly open: 50% for the sports fan but only 17% for the entertainment fan. The entertainment fan therefore had two impossible sports words and two hard current affairs words, with only two words of their own. There were no wrong guesses and nobody gave up, so misses were blanks from missing knowledge, not misleading clues or early quitting.

**Changed:**
- mix sports: 2 -> 1
- mix entertainment: 2 -> 3
- difficulty entertainment: 3 -> 4
- lesson added: For sports words, prefer everyday words or widely known places and terms over surnames of managers or players, which non-fans cannot work out.
- lesson added: Give every sports and current affairs clue one general hint that a reader who skipped the article could reason from, not just a story detail.
- lesson added: For entertainment words, lean on a detail from the article and keep the general definition light, so fans solve them and others only sometimes do.
- lesson added: Avoid world-famous entertainment answers that anyone can get from the definition alone.
- lesson added: Within each topic bucket with two or more words, vary the reach: one that outsiders could work out and one that mainly rewards readers of the article.
- lesson added: Keep each clue to one unambiguous answer, with the story detail and the definition pointing to the same word.
- lesson added: Spread hard off-topic words through the puzzle and place headline words between them, so no reader faces a long run of misses.

**Expected effect:** Estimated averages: sports fan about 5.4 (down from 6.33), because they lose a certain sports word and gain an entertainment word they solve roughly half the time. Entertainment fan about 5.2 (up from 4.33), because an unsolvable sports word becomes one from their own topic, with a small allowance for harder clues. Current affairs fan about 5.6 (roughly unchanged), because the extra entertainment word is offset by harder entertainment clues. The main risks are that level 4 clues also cost the entertainment fan, leaving them just under 5, or that entertainment stays easy for outsiders, pushing the current affairs fan above 6. Giving up should stay rare.

## Round 2 (2026-12-22), strategy v1

Mix {'headline': 2, 'sports': 1, 'entertainment': 3, 'current_affairs': 2}, clue level {'headline': 3, 'sports': 3, 'entertainment': 4, 'current_affairs': 3}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 4/8 | 4.67 | 1/3 |
| entertainment_fan | 8/8 | 7.33 | 0/3 |
| current_affairs_fan | 6/8 | 6.0 | 0/3 |

Total distance from target: **1.67**

**Diagnosis:** In both rounds every reader solved 100% of headline words and 100% of their own topic's words. Scores therefore depend on how many words each reader gets for free, plus how guessable the off-topic words are.

Round 2's 2/1/3/2 mix gave the entertainment fan 5 certain words and the sports fan only 3. That explains most of the 7.33 vs 4.67 split. The entertainment fan also solved the only sports word and 67% of current affairs.

Round 1's even mix was fairer. It failed for the entertainment fan (4.33) because both sports answers, a club city and a manager's surname, were pure fan knowledge that no outsider solved. Its level 3 entertainment clues were also easy for outsiders (67-83%).

Off-topic words split by type:
- Everyday words with a plain definition (MUSEUM, TANKER, BASEMENT) were solved by nearly everyone.
- Words resting on a name or story detail (EMERY, LEICESTER, CELLIST, NETBALL) were solved only by fans.
- Place names with a general hint (PALERMO, SHANGHAI) fell in between.

No wrong guesses were recorded, so outsiders seem to leave blanks when a clue gives them no way in. The sports fan gave up once in round 2, but no words went unreached, so long runs of misses are a minor risk so far. With three plays per word, single-word rates are noisy, but the bucket pattern held in both rounds.

**Changed:**
- mix sports: 1 -> 2
- mix entertainment: 3 -> 2
- lesson added: In each topic bucket, pair one open word that outsiders can work out with one fan word that mainly rewards readers of that article. Never make both open or both fan-only.
- lesson added: For the open word, choose an everyday noun or widely known term and include a clear general definition alongside the story detail.
- lesson added: For the fan word, rest the clue on a detail from the article and keep the general hint light, so outsiders solve it only occasionally.
- lesson added: For sports, never use two names of people, clubs or club cities. At least one answer must be an ordinary word that someone who ignores sport would know.
- lesson added: For current affairs fan words, well-known places or objects with a fair general hint work well, because outsiders solve them some of the time.
- lesson added: Avoid world-famous entertainment answers that the definition alone gives away.
- lesson added: Never place two fan words next to each other. Separate them with headline or open words, so no reader faces three likely misses in a row.
- lesson dropped: For sports words, prefer everyday words or widely known places and terms over surnames of managers or players, which non-fans cannot work out.
- lesson dropped: Give every sports and current affairs clue one general hint that a reader who skipped the article could reason from, not just a story detail.
- lesson dropped: For entertainment words, lean on a detail from the article and keep the general definition light, so fans solve them and others only sometimes do.
- lesson dropped: Avoid world-famous entertainment answers that anyone can get from the definition alone.
- lesson dropped: Within each topic bucket with two or more words, vary the reach: one that outsiders could work out and one that mainly rewards readers of the article.
- lesson dropped: Spread hard off-topic words through the puzzle and place headline words between them, so no reader faces a long run of misses.

**Expected effect:** Moving one word from entertainment to sports gives every reader 4 near-certain words (2 headline, 2 own topic) and 4 off-topic words, of which they need about 1.5. One open and one fan word per topic should supply roughly that.

- sports_fan: up from 4.67 to about 5.5. They gain an own-topic word and face one fewer hard entertainment word.
- entertainment_fan: down from 7.33 to about 5.7. They lose an own-topic word and gain a sports word that may be fan-only. The open sports word should prevent a repeat of round 1's 4.33.
- current_affairs_fan: about 5.7, close to the current 6.0. Keeping entertainment at level 4 offsets the easier sports word.

The main risk is open words being solved by everyone while fan words also leak, which would push scores just above 6. If that happens, the next step is to raise current affairs or sports difficulty by one.

## Round 3 (2026-12-23), strategy v2

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 3, 'sports': 3, 'entertainment': 4, 'current_affairs': 3}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 7/8 | 7.33 | 0/3 |
| entertainment_fan | 6/8 | 6.67 | 0/3 |
| current_affairs_fan | 6/8 | 6.33 | 0/3 |

Total distance from target: **2.33**

**Diagnosis:** Across all three rounds, every reader solved every headline word and every word from their own topic. That gives each reader a fixed 4 solves under a 2/2/2/2 mix, so the score depends on the 4 words from the other two topics. To land on 5 or 6, a reader should solve 1 to 2 of those 4.

In round 3 they solved too many: sports_fan 3.33, entertainment_fan 2.67 and current_affairs_fan 2.33.

- Current affairs was the main cause. Both answers were common knowledge with a full definition in the clue (LATIN, OMEGA), so sports_fan solved 100% and entertainment_fan 83%. The rule of one open word and one fan word was not followed. In rounds 1 and 2, less obvious words such as PALERMO, BALACLAVA and SHANGHAI were solved by outsiders between 0/3 and 2/3 of the time, which is the useful range.
- Sports worked as intended: one everyday word solved by all (SANDPAPER) and one specialist name solved only by the fan (KEMPTON). Round 1 showed that two names shut outsiders out completely.
- Entertainment was slightly generous. MAYOR was given away by its definition, and POTPOURRI was solved by 1/3 of outsiders. In round 2, the clues that relied on a story detail (NETBALL, CELLIST) shut outsiders out.

One fully open word plus one leaky fan word per topic puts outsiders just above 6, so at least one topic needs to give away less. There were no wrong guesses in any round, so misses came from not knowing the answer rather than from ambiguous clues. The only give-up was sports_fan in round 2, when three entertainment words were used.

**Changed:**
- difficulty headline: 3 -> 4
- difficulty current_affairs: 3 -> 4
- lesson added: In sports and entertainment, pair one open word that outsiders can work out with one fan word that only readers of that article should get. Never make both open or both fan-only.
- lesson added: In current affairs, make both answers middling: a recognisable place, object or term that an outsider would get less than half the time. Avoid school-level general knowledge and words the definition gives away.
- lesson added: For an open word, use an everyday noun with a fair general hint. In sports give a clear definition; in entertainment keep the hint partial, so outsiders have to think.
- lesson added: For a fan word, rest the clue on a specific article detail and give only a broad category as the general hint. Do not add a synonym or full definition that lets outsiders solve it.
- lesson added: For sports, never use two names of people, clubs, venues or club cities. One answer must be an ordinary word that someone who ignores sport would know.
- lesson added: Before accepting a topic clue, cover the story part. If the remaining definition alone gives the answer, use it only as an open word; otherwise loosen the definition.
- lesson added: Keep each clue to one unambiguous answer, with the story detail and the general hint pointing to the same word.
- lesson added: Never place two fan or middling words next to each other. Separate them with headline or open words, so no reader faces three likely misses in a row.
- lesson dropped: In each topic bucket, pair one open word that outsiders can work out with one fan word that mainly rewards readers of that article. Never make both open or both fan-only.
- lesson dropped: For the open word, choose an everyday noun or widely known term and include a clear general definition alongside the story detail.
- lesson dropped: For the fan word, rest the clue on a detail from the article and keep the general hint light, so outsiders solve it only occasionally.
- lesson dropped: For sports, never use two names of people, clubs or club cities. At least one answer must be an ordinary word that someone who ignores sport would know.
- lesson dropped: For current affairs fan words, well-known places or objects with a fair general hint work well, because outsiders solve them some of the time.
- lesson dropped: Avoid world-famous entertainment answers that the definition alone gives away.
- lesson dropped: Keep each clue to one unambiguous answer, with the story detail and the definition pointing to the same word.
- lesson dropped: Never place two fan words next to each other. Separate them with headline or open words, so no reader faces three likely misses in a row.

**Expected effect:** All three readers should drop from round 3 into or close to the 5 to 6 range. Each keeps about 4 solves from headlines and their own topic.

- sports_fan: about 5.8, down from 7.33. They should get about 1 entertainment word and 0.8 of the 2 current affairs words, instead of both.
- entertainment_fan: about 5.7, down from 6.67. They should get the open sports word and about 0.7 current affairs words.
- current_affairs_fan: about 5.9, down from 6.33. The current affairs change does not affect them, so their drop relies on entertainment clues leaking less. They are the most likely to finish slightly above 6.

Raising headlines to level 4 should have little effect, because every headline word has been solved so far. It may cost a reader an occasional word. The main risk is current affairs becoming fully closed to outsiders, which would leave sports_fan and entertainment_fan near 5, still within target. Give-ups should stay rare because hard words are kept apart.

## Round 4 (2026-12-24), strategy v3

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 4, 'sports': 3, 'entertainment': 4, 'current_affairs': 4}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 5/8 | 4.33 | 2/3 |
| entertainment_fan | 5/8 | 4.33 | 1/3 |
| current_affairs_fan | 4/8 | 4.33 | 0/3 |

Total distance from target: **2.0**

**Diagnosis:** Every reader reliably gets about 4 words: 2 headline words (solve rate 0.83-1.0 every round, even at level 4) and 2 from their own topic (1.0 every round). The score therefore depends on the 4 off-topic words, where each reader needs about 1.5.

Round 4 was too hard, with all three readers at 4.33, because off-topic solving collapsed:
- Entertainment had no open word. Both clues rested on story or film details, so outsiders scored 0.0.
- Current affairs followed the 'both middling' rule at level 4. It produced two fan-only words, a niche name and a company with no general hint, and outsiders scored 0.0-0.17.
- Only the plain weather word in sports gave outsiders a chance (1/3 to 2/3). The player surname gave them none.
- These runs of misses also made the sports fan give up twice and the entertainment fan once.

Round 3 was too easy for the opposite reason. Both current affairs words were open, with full textbook definitions, and so was one word in each of the other topics.

Across all rounds, outsiders almost always solve a common noun with a full definition. They almost never solve names, or detail-only clues without a definition. The number of open words matters more than the clue level. Two open words outside each reader's topic, solved about 70-80% of the time, would put everyone near 5.5. That means exactly one open and one fan word in each topic bucket, including current affairs.

**Changed:**
- difficulty entertainment: 4 -> 3
- difficulty current_affairs: 4 -> 3
- lesson added: In each of sports, entertainment and current affairs, choose exactly one open word that outsiders can usually work out and one fan word that only readers of that article should get. Never make both open or both fan-only.
- lesson added: An open word must be an everyday common noun, never a name, title, brand or place. Someone who ignores that topic must know the word well.
- lesson added: For an open word, always include a real general hint that works without the story. Make it a fair description that could briefly suggest two or three words, not a full textbook definition that gives the answer at once.
- lesson added: Use at most one name of a person, club, company, venue or place per topic bucket, and count it as that bucket's fan word.
- lesson added: Test each topic clue by covering the story part. For an open word, the rest should lead most people to the answer after some thought. For a fan word, the rest should leave many possible answers.
- lesson added: Never place two fan words next to each other. Separate them with headline or open words, so no reader faces three likely misses in a row.
- lesson dropped: In sports and entertainment, pair one open word that outsiders can work out with one fan word that only readers of that article should get. Never make both open or both fan-only.
- lesson dropped: In current affairs, make both answers middling: a recognisable place, object or term that an outsider would get less than half the time. Avoid school-level general knowledge and words the definition gives away.
- lesson dropped: For an open word, use an everyday noun with a fair general hint. In sports give a clear definition; in entertainment keep the hint partial, so outsiders have to think.
- lesson dropped: For sports, never use two names of people, clubs, venues or club cities. One answer must be an ordinary word that someone who ignores sport would know.
- lesson dropped: Before accepting a topic clue, cover the story part. If the remaining definition alone gives the answer, use it only as an open word; otherwise loosen the definition.
- lesson dropped: Never place two fan or middling words next to each other. Separate them with headline or open words, so no reader faces three likely misses in a row.

**Expected effect:** Each reader should keep about 4 sure words (2 headline, 2 own topic), then solve about 1.4-1.6 of the 2 off-topic open words and 0-0.2 of the 2 off-topic fan words.

Predicted averages:
- sports_fan: about 5.5, up from 4.33. Entertainment and current affairs each now offer one gettable word, and shorter runs of misses should mean few or no early exits.
- entertainment_fan: about 5.4, up from 4.33. The gain comes mainly from an open current affairs word, with the sports open word solved about as often as before or slightly more.
- current_affairs_fan: about 5.5, up from 4.33. The gain comes from an open entertainment word and a slightly clearer sports open word.

The main risk is open clues that are too plain. If outsiders solve them every time, all three readers would land at about 6.0-6.2. If a fan word slips into an open slot, the two readers outside that topic would drop to about 4.7.

## Round 5 (2026-12-25), strategy v4

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 4, 'sports': 3, 'entertainment': 3, 'current_affairs': 3}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 5/8 | 6.0 | 1/3 |
| entertainment_fan | 5/8 | 4.67 | 0/3 |
| current_affairs_fan | 4/8 | 5.33 | 0/3 |

Total distance from target: **0.33**

**Diagnosis:** Round 5 was the closest yet (distance 0.33): sports_fan 6.0, current_affairs_fan 5.33, entertainment_fan 4.67.

The structure works. Every reader reliably gets about 4 words: 2 headline words (solved almost every time in all rounds, even at level 4) and 2 from their own topic (always 100%). The score then depends on the 4 words from the other two topics, where each reader needs 1 or 2.

Fan words behaved as intended. The name and place answers went 0/3 with outsiders, and the instrument clue with only a broad category went 1/3 and 0/3.

Open words decided the result. Those opening with a plain, familiar description were solved by most outsiders (2/3 to 3/3). The current affairs open word failed for entertainment_fan (0/3) although the answer is an everyday word. Its clue gave two examples and then turned to an unfamiliar phrase, which probably muddied a simple hint. That one word explains most of entertainment_fan's shortfall.

Earlier rounds support this. Two open words in a topic made the puzzle too easy (round 3), and nearly all fan-only words at level 4 made it too hard (round 4, 4.33 for everyone). No wrong guesses were recorded, so the cause of each miss is inferred from solve rates and clue wording. One sports_fan run also gave up in round 5, so spacing out the hard words still matters.

**Changed:**
- lesson added: Start an open word's clue with a plain general description that works without the story, then add the story detail. It may briefly suggest two or three words, but should not be a full textbook definition.
- lesson added: In an open word's clue, avoid puns, obscure phrases and specialist or slang uses of the word. If the story part could confuse an outsider, use a simpler detail.
- lesson added: For a fan word, rest the clue on a specific article detail and give only a broad category as the general hint. Do not add a synonym, wordplay or full definition that lets outsiders solve it.
- lesson added: Test each topic clue by covering the story part. For an open word, the rest should lead about two in three outsiders to the one right answer. For a fan word, the rest should leave many possible answers.
- lesson dropped: For an open word, always include a real general hint that works without the story. Make it a fair description that could briefly suggest two or three words, not a full textbook definition that gives the answer at once.
- lesson dropped: For a fan word, rest the clue on a specific article detail and give only a broad category as the general hint. Do not add a synonym or full definition that lets outsiders solve it.
- lesson dropped: Test each topic clue by covering the story part. For an open word, the rest should lead most people to the answer after some thought. For a fan word, the rest should leave many possible answers.
- lesson dropped: Keep each clue to one unambiguous answer, with the story detail and the general hint pointing to the same word.

**Expected effect:** I am keeping the mix and difficulty because round 5 nearly hit the target, and changing levels risks another swing like rounds 3 and 4. The only change is clearer open-word clues.

Each reader should get about 4 words from headlines and their own topic, plus 1 to 1.5 from the two outside open words and an occasional fan word.
- sports_fan: about 5.6, down slightly from 6.0 and with fewer early exits if fan words are spaced out.
- entertainment_fan: about 5.3, up from 4.67, mainly from solving the current affairs open word more often.
- current_affairs_fan: about 5.5, roughly level with 5.33.

The main risk is open clues becoming too easy, which could push sports_fan just above 6. With only three plays per reader, a swing of about half a word either way would be normal noise.
