# Improvement log

Written by `run.py`. Target: each persona solves 5 or 6 of 8.
Each puzzle is played 3 times; the first play is the official score.

## Round 1 (2026-12-21), strategy v0

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 3, 'sports': 3, 'entertainment': 3, 'current_affairs': 3}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 7/8 | 7.0 | 0/3 |
| entertainment_fan | 5/8 | 5.33 | 0/3 |
| current_affairs_fan | 7/8 | 7.0 | 0/3 |

Total distance from target: **2.0**

**Diagnosis:** Sports_fan and current_affairs_fan are too high at 7.0, while entertainment_fan is on target at 5.33. Headline words were solved by everyone (1.0), as expected, since all readers see the headlines. The main leak is entertainment: both outsiders solved it at 1.0 because the answers were famous names or everyday words whose clues worked from general knowledge alone, so the article gave no advantage. Sports and current affairs separated readers better, with outsiders at 0.17 to 0.5. Within those buckets, outsiders solved the well-known places and missed the surnames that depended on the story. There were no recorded wrong guesses, no one gave up and no words went unreached, so the misses look like missing knowledge rather than misleading clues or early quitting. This is one round with two words per bucket, so bucket rates are noisy and a small targeted change is safer than a broad one.

**Changed:**
- difficulty entertainment: 3 -> 4
- lesson added: For topic-bucket words, check whether someone who never read the article could solve the clue from general knowledge. In each topic, aim for one word outsiders can work out and one that really needs the article.
- lesson added: For entertainment words, avoid pairing a world-famous title, character or song with its best-known fact. Clue it through a detail reported in today's article instead.
- lesson added: A surname known only from the story shuts out other readers. Use at most one such name per topic, and make sure the article states the clued detail clearly so that topic's reader can still solve it.
- lesson added: Well-known places and common words are fair crossover answers for outsiders. Use them as the accessible word in a topic, not for both words.
- lesson added: Keep headline words solvable by everyone: clue them from what the headline itself says, not from details found only in the article.
- lesson added: Spread the hard, article-only words through the puzzle and put accessible ones between them, so no reader meets three likely misses in a row.

**Expected effect:** Harder entertainment clues should cut the outsiders' entertainment solve rate from 1.0 to roughly 0.5. That takes sports_fan and current_affairs_fan from 7.0 to about 6.0 each. Entertainment_fan should stay near 5.3, because they read those articles and nothing else gets harder. The main risks are that outsiders still solve famous entertainment answers, leaving them around 6.5, or that entertainment_fan misses a detail-based clue and slips to about 5. Mixing accessible and article-only words in each topic should also keep any reader from reaching their give-up limit.

## Round 2 (2026-12-22), strategy v1

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 3, 'sports': 3, 'entertainment': 4, 'current_affairs': 3}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 7/8 | 7.33 | 0/3 |
| entertainment_fan | 8/8 | 7.0 | 0/3 |
| current_affairs_fan | 8/8 | 8.0 | 0/3 |

Total distance from target: **4.33**

**Diagnosis:** The puzzle is too easy, and it got easier in round 2 (7.33, 7.0 and 8.0 solved, against a target of 5 to 6). Headline words are solved 100% of the time by everyone, and so are each reader's own-topic words, so every reader starts with about 4 solves. The balance therefore depends on the 4 words from the other two topics. Readers should solve about 1 to 2 of those, but they solved 3 to 4 in round 2.

Outsiders get in because the clue works without the article. It gives a plain definition (fortified wine, rodeo rider, insect), a famous fact (Sicilian capital, All Blacks' challenge, Miss on a case) or a first name that completes a well-known surname. Entertainment is the worst case: outsiders solved 100% in both rounds, even after the move to level 4, because the answers were everyday words or icons with a definition attached. Answer choice and definition-style hints matter more than the level number.

The words that did separate readers were surnames central to an article and clued by their role in it. MANSOUR and PALMER were 3/3 for their own reader and 0/3 for the others. REEVES was partly selective, at 1/3 and 2/3 for outsiders. My earlier lessons asked for one outsider-friendly word per topic and limited surnames, which pushed solve rates up.

There were no wrong guesses, no unreached words and no one gave up, so misses are simple knowledge gaps and there is room to go harder. The samples are small, but the headline, own-topic and entertainment patterns held in both rounds.

**Changed:**
- difficulty headline: 3 -> 4
- difficulty sports: 3 -> 4
- difficulty entertainment: 4 -> 5
- difficulty current_affairs: 3 -> 4
- lesson added: Test every topic-bucket clue as someone who never read the article. If a definition, famous fact or general knowledge gives the answer, rewrite the clue or change the word. Across the six topic words, allow only one or two that outsiders can probably solve, and never two in the same topic.
- lesson added: For topic-bucket words, do not add a dictionary definition or a second everyday meaning. Say what kind of thing the answer is (person, place, team, title), then clue it by its role in the article.
- lesson added: Prefer topic answers that are names, places or titles central to the article but not household names. Avoid everyday words, world-famous places, top clubs and iconic characters, which outsiders get from the letter count and a light hint.
- lesson added: Keep topic words fair for that topic's own reader: the answer should be prominent in the article, ideally mentioned more than once, and the clued detail should be stated plainly there. Never clue a passing mention.
- lesson added: Do not give a first name, nickname or partner name that completes a well-known surname. Describe what the person did in the story instead.
- lesson added: For entertainment, choose people, venues or works that matter within today's article and clue them through what it reports. Avoid answers that are common nouns, famous song titles or classic characters.
- lesson added: Clue headline words from what the headline says, so all readers have a fair chance, but leave out the extra plain definition that makes them automatic.
- lesson added: Order the words so topics rotate, for example sports, entertainment, headline, current affairs, then repeat. No reader should meet three likely misses in a row, because the least patient one stops after three.
- lesson dropped: For topic-bucket words, check whether someone who never read the article could solve the clue from general knowledge. In each topic, aim for one word outsiders can work out and one that really needs the article.
- lesson dropped: For entertainment words, avoid pairing a world-famous title, character or song with its best-known fact. Clue it through a detail reported in today's article instead.
- lesson dropped: A surname known only from the story shuts out other readers. Use at most one such name per topic, and make sure the article states the clued detail clearly so that topic's reader can still solve it.
- lesson dropped: Well-known places and common words are fair crossover answers for outsiders. Use them as the accessible word in a topic, not for both words.
- lesson dropped: Keep headline words solvable by everyone: clue them from what the headline itself says, not from details found only in the article.
- lesson dropped: Spread the hard, article-only words through the puzzle and put accessible ones between them, so no reader meets three likely misses in a row.

**Expected effect:** I expect all three readers to drop from 7 to 8 solved to about 5 to 6. Each should still get both own-topic words (about 1.9 of 2) and nearly all headline words (about 1.8 of 2). Solves on the four words from other topics should fall from about 3 to 4 down to about 1.5 to 2.

- sports_fan: about 5.5, losing mostly entertainment words that used to be free, plus current affairs names. This reader has the highest risk of giving up, since they stop after three misses, so the rotating order matters most here.
- entertainment_fan: about 5.3. They were already the weakest on sports and may dip closest to 5.
- current_affairs_fan: about 5.7. They have the broadest general knowledge, so they are the most likely to stay slightly above 6.

The mix stays even because all three readers are too high by similar amounts and an uneven split would favour one of them. The main risk is overshooting if every topic word becomes article-only, which would put readers near 4. Allowing one or two accessible topic words guards against that. If entertainment is still solved by everyone, the next step is to change its answer choice or its share of the mix, since its clue level will already be at the maximum.

## Round 3 (2026-12-23), strategy v2

Mix {'headline': 2, 'sports': 2, 'entertainment': 2, 'current_affairs': 2}, clue level {'headline': 4, 'sports': 4, 'entertainment': 5, 'current_affairs': 4}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 4/8 | 4.33 | 3/3 |
| entertainment_fan | 4/8 | 4.0 | 3/3 |
| current_affairs_fan | 4/8 | 3.67 | 0/3 |

Total distance from target: **3.0**

**Diagnosis:** Each reader almost always solves their own topic's words, so the score depends on two things: how many words belong to other topics, and whether outsiders can get them.

Rounds 1 and 2 (levels 3-4) were too easy. Definitions, famous names and everyday words let outsiders solve most topic words, giving averages of 5.3 to 8.

Round 3 (levels 4-5) closed that leak but went too far. Outsiders solved 0% of sports and current affairs words, and 33-50% of entertainment words, mostly through one well-known film title. With four of the eight words outside each reader's topic, the realistic ceiling was about 4, and averages were 3.7 to 4.3. Sports and entertainment fans also gave up, though this cost little because few words went unreached.

Headline words should be the shared base, but one failed. It asked for a little-known surname that readers had not retained, and it scored 1/3 and 0/3 with non-entertainment fans. The other headline word was solved by everyone.

The main fault is now the mix, not the clue level. Loosening topic clues would bring back the all-or-nothing swings of rounds 1 and 2. More shared headline words are a steadier way to raise all three readers.

**Changed:**
- mix headline: 2 -> 4
- mix sports: 2 -> 1
- mix current_affairs: 2 -> 1
- lesson added: Headline words are the shared base for all three readers. Choose the main, memorable subject of a headline: a well-known person, company, place or a striking word. Avoid little-known surnames and minor details that a reader would skim past.
- lesson added: Clue headline words from what the headline itself says, never from facts found only in the article. Leave out plain dictionary definitions and second everyday meanings, so the reader has to recall the news.
- lesson added: Test every topic-bucket clue as someone who never read the article. The sports word and the current affairs word should be out of reach for outsiders. If general knowledge or a definition gives the answer, rewrite the clue or change the word.
- lesson added: Of the two entertainment words, make one a recognisable title or name that an outsider might work out from the clue and letter count, and the other a name known only from the article. Never make both easy or both obscure.
- lesson added: For topic-bucket words, prefer names, places or titles central to the article. Say what kind of thing the answer is, then clue it by its role in the story. Avoid everyday words, world-famous places, top clubs and iconic characters.
- lesson added: Start with a headline word, then alternate headline and topic words. No reader should meet two likely misses in a row, because the least patient one stops after three.
- lesson dropped: Test every topic-bucket clue as someone who never read the article. If a definition, famous fact or general knowledge gives the answer, rewrite the clue or change the word. Across the six topic words, allow only one or two that outsiders can probably solve, and never two in the same topic.
- lesson dropped: For topic-bucket words, do not add a dictionary definition or a second everyday meaning. Say what kind of thing the answer is (person, place, team, title), then clue it by its role in the article.
- lesson dropped: Prefer topic answers that are names, places or titles central to the article but not household names. Avoid everyday words, world-famous places, top clubs and iconic characters, which outsiders get from the letter count and a light hint.
- lesson dropped: For entertainment, choose people, venues or works that matter within today's article and clue them through what it reports. Avoid answers that are common nouns, famous song titles or classic characters.
- lesson dropped: Clue headline words from what the headline says, so all readers have a fair chance, but leave out the extra plain definition that makes them automatic.
- lesson dropped: Order the words so topics rotate, for example sports, entertainment, headline, current affairs, then repeat. No reader should meet three likely misses in a row, because the least patient one stops after three.

**Expected effect:** All three readers should rise from about 4 to between 5 and 6.

The estimate assumes about 85-95% of headline words solved (3.4-3.8 of 4), nearly all own-topic words solved, outsiders getting about 40% of entertainment words, and outsiders getting close to none of the sports and current affairs words.

- Sports fan: about 3.6 headline + 1 sports + 0.8 entertainment = roughly 5.4.
- Entertainment fan: about 3.7 headline + 2 entertainment + 0-0.3 from other topics = roughly 5.8. This reader gets the second own-topic word because they have the lowest average across the three rounds.
- Current affairs fan: about 3.6 headline + 1 current affairs + 0.8 entertainment = roughly 5.4.

Giving up should become rare, because each reader has only two or three outside-topic words and they are separated by headline words.

The main risks are an outsider-friendly sports or current affairs word pushing the entertainment fan just above 6, or another obscure headline name pulling the other two towards 5. Difficulty stays the same so the effect of the new mix can be read clearly.

## Round 4 (2026-12-24), strategy v3

Mix {'headline': 4, 'sports': 1, 'entertainment': 2, 'current_affairs': 1}, clue level {'headline': 4, 'sports': 4, 'entertainment': 5, 'current_affairs': 4}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 6/8 | 5.0 | 1/3 |
| entertainment_fan | 7/8 | 6.67 | 0/3 |
| current_affairs_fan | 5/8 | 5.33 | 0/3 |

Total distance from target: **0.67**

**Diagnosis:** Round 4 was the closest so far, with a distance of 0.67. Sports_fan (5.0) and current_affairs_fan (5.33) were in range, and only entertainment_fan (6.67) was too high.

**Why entertainment_fan was high:** this is mostly the mix. They solved all 4 headline words and both of their own words, which makes 6 before any luck. They then got the sports word 2 times in 3, because it was a much-reported big-money transfer that outsiders could work out.

**Why the other two have no margin:** each has 4 headline words plus 1 of their own, so 5 is their base. One missed headline word drops them below target unless they guess an outside word. Sports_fan had one such miss (MIGRANTS for LEMMINGS) and one reader gave up.

**Buckets across all rounds:**
- **Headline:** solved 100% at level 3. At level 4 it was about 97% in round 4, but lower in round 3, where a little-known surname was missed by most sports and current affairs readers. Whether the word is memorable matters more than the level.
- **Topic words for their own fan:** solved every time, at every level.
- **Topic words for outsiders:** solved often at level 3, through definitions, famous names and general knowledge. At level 4, current affairs words were never solved by outsiders and sports words only rarely. Entertainment words at level 5 still leak when the title or name is famous.

**Conclusion:** the topic clue levels are about right. The remaining problem is the uneven mix, which gives entertainment_fan one more word than the others.

**Changed:**
- mix headline: 4 -> 5
- mix entertainment: 2 -> 1
- lesson added: Headline words are the shared base for all three readers. For four of the five, choose the main, memorable subject of a headline: a well-known person, company, place or a striking word.
- lesson added: Make the fifth headline word a stretch: a less obvious but still distinctive word from a headline, which a casual reader might forget. Use only one, and avoid surnames so obscure that nobody would retain them.
- lesson added: Each topic has just one word, and only that topic's own reader should get it. Test the clue as someone who never read the article: if general knowledge, a definition or the letter count gives the answer, rewrite the clue or change the word.
- lesson added: For topic words, prefer names, places or titles central to the article but not widely famous. Avoid everyday words, world-famous places, top clubs, star names, famous films, iconic characters and big stories that were reported everywhere.
- lesson added: Keep topic words fair for that topic's own reader: the answer should be prominent in the article, ideally mentioned more than once. Say what kind of thing it is, then clue it by a detail stated plainly there. Never clue a passing mention.
- lesson added: Start with a memorable headline word and put at least one headline word between topic words. Never place the stretch headline word next to a topic word, because the least patient reader stops after three misses in a row.
- lesson dropped: Headline words are the shared base for all three readers. Choose the main, memorable subject of a headline: a well-known person, company, place or a striking word. Avoid little-known surnames and minor details that a reader would skim past.
- lesson dropped: Test every topic-bucket clue as someone who never read the article. The sports word and the current affairs word should be out of reach for outsiders. If general knowledge or a definition gives the answer, rewrite the clue or change the word.
- lesson dropped: Of the two entertainment words, make one a recognisable title or name that an outsider might work out from the clue and letter count, and the other a name known only from the article. Never make both easy or both obscure.
- lesson dropped: For topic-bucket words, prefer names, places or titles central to the article. Say what kind of thing the answer is, then clue it by its role in the story. Avoid everyday words, world-famous places, top clubs and iconic characters.
- lesson dropped: Keep topic words fair for that topic's own reader: the answer should be prominent in the article, ideally mentioned more than once, and the clued detail should be stated plainly there. Never clue a passing mention.
- lesson dropped: Start with a headline word, then alternate headline and topic words. No reader should meet two likely misses in a row, because the least patient one stops after three.

**Expected effect:** Moving one word from entertainment to headline gives every reader the same base: 5 headline words plus 1 of their own. That makes 6 if they miss no headline word and 5 if they miss one, before any lucky outside solves.

With about 88-95% of headline words solved and small leaks from other topics, I predict:
- **sports_fan:** about 5.6, up from 5.0. They should give up less often, because only two words are out of their reach and those are kept apart.
- **entertainment_fan:** about 5.9, down from 6.67. They lose one guaranteed word, and a less famous sports answer should cut their lucky solves. They have not missed a level 4 headline word yet, so they are the most likely to go slightly over 6.
- **current_affairs_fan:** about 5.6, up slightly from 5.33.

The main risk is being slightly too easy if the stretch headline word is solved by everyone. If all three readers finish above 6, raise headline difficulty to 5 next. If the stretch word causes wide misses, make it more prominent before changing the mix.

## Round 5 (2026-12-25), strategy v4

Mix {'headline': 5, 'sports': 1, 'entertainment': 1, 'current_affairs': 1}, clue level {'headline': 4, 'sports': 4, 'entertainment': 5, 'current_affairs': 4}

| Persona | Official | Average | Gave up |
|---|---|---|---|
| sports_fan | 5/8 | 4.33 | 0/3 |
| entertainment_fan | 5/8 | 5.0 | 0/3 |
| current_affairs_fan | 6/8 | 6.0 | 0/3 |

Total distance from target: **0.67**

**Diagnosis:** The 5/1/1/1 mix is working as intended. Each reader reliably solves their own topic word (3/3 for every reader in round 5) and almost never solves the other two, so scores depend on the five headline words.

Round 5 averaged sports 4.33, entertainment 5.0 and current affairs 6.0. Only the sports fan was below range, and the main cause was a faulty clue rather than difficulty. The title answer was missed by 7 of 9 attempts, with the person's name given as a wrong guess by all three readers. They remembered the story but could not tell whether a name or a title was wanted. The other title clue also drew a name as a wrong guess. Had the first clue been clear, scores would have been about 5.3, 6.0 and 6.3.

The sports fan is also the weakest on headlines from other topics (0.67 in rounds 3 and 5, against 0.92 in round 4). Round 5 had no sports headline among its five, while round 4 had one and everyone solved it. The current affairs fan was helped by three current affairs headlines.

Rounds 1 and 2 were too easy because general knowledge gave away topic words. Round 3 was too hard because only two words were shared. Neither problem calls for moving away from the present mix. There was one small leak, an entertainment word solved once by the current affairs fan, and nobody gave up in round 5.

**Changed:**
- lesson added: Headline words are the shared base for all three readers. For four of the five, choose the main, memorable subject of a headline: a well-known person, company, place or a striking word. Spread the five across topics, with at least one from a sports headline and no more than two from any one topic.
- lesson added: Make the fifth headline word a stretch: a less obvious but still distinctive word from a headline, which a casual reader might forget. Use only one, preferably from a sports headline, since the sports fan is weakest on other topics' headlines. Avoid surnames so obscure that nobody would retain them.
- lesson added: Every clue must have one possible answer. Say which form is wanted: surname, first name, job title, country, company or object. If a person could be given by name or by title, signal which one, or choose another word. Difficulty should come from remembering the story, never from guessing the form.
- lesson added: Each topic has just one word, and only that topic's own reader should get it. Test the clue as someone who never read the article: if general knowledge, a definition, a completed famous name or the letter count gives the answer, rewrite the clue or change the word.
- lesson dropped: Headline words are the shared base for all three readers. For four of the five, choose the main, memorable subject of a headline: a well-known person, company, place or a striking word.
- lesson dropped: Make the fifth headline word a stretch: a less obvious but still distinctive word from a headline, which a casual reader might forget. Use only one, and avoid surnames so obscure that nobody would retain them.
- lesson dropped: Each topic has just one word, and only that topic's own reader should get it. Test the clue as someone who never read the article: if general knowledge, a definition or the letter count gives the answer, rewrite the clue or change the word.
- lesson dropped: Do not give a first name, nickname or partner name that completes a well-known surname. Describe what the person did in the story instead.

**Expected effect:** All three readers should land between 5 and 6. Each should solve their own topic word, about 4.4 to 4.8 of the five headline words, and occasionally another topic's word.

- Sports fan: rises from 4.33 to about 5.5, from clear answer forms and at least one sports headline.
- Entertainment fan: rises from 5.0 to about 5.5. Fixing the ambiguous clue adds most of a word, and a sports stretch word takes some of that back.
- Current affairs fan: eases from 6.0 to about 5.7, with fewer current affairs headlines and a sports stretch word offsetting the clearer clues.

The main risk is that clearer clues make all five headline words easy, pushing the entertainment and current affairs fans slightly above 6. If that happens, the next step is a harder stretch word or headline difficulty 5. Giving up should stay rare because topic words are kept apart.
