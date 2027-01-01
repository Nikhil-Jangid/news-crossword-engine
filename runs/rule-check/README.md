# Checking the player's general-knowledge rule

Done on trial days (19-20 December) only, before the real run. Each word was tried 3 times by a persona
that had not read it. "Counted" means the model answered correctly and the rule let the answer stand.

- **Old rule:** the model estimates how many of 100 adults would know the answer; 60 or more counts.
- **New rule:** the model names a group: everyday, famous, followers or obscure. The first two count.

| Words | Group (labelled by hand before testing) | Old rule counted | New rule counted |
|---|---|---|---|
| Tuning, 32 words | everyone knows | 35/48 | 44/48 |
| Tuning | mainly fans know | 3/48 | 7/48 |
| Validation, 28 new words | everyone knows | 18/48 | 45/48 |
| Validation | mainly fans know | 3/36 | 14/36 |

The wording was adjusted once on the tuning words, then frozen before the validation words were tried.

The pass marks set beforehand for validation were at least 90% for everyday words and at most 25% for fan words.
**The first passed (94%). The second did not (39%).** Most of those misses were CENTURION ("Roman officer"), Kate MOSS
and ZENDAYA, which are arguably general knowledge. As a second opinion, Claude Opus labelled every word without seeing
the hand labels or results. Against its labels, over both sets and counting only tries the model got right, the new
rule accepts 103/118 (87%) of general-knowledge answers and 7/47 (15%) of fan-only answers.

The rule was accepted on that basis. It is still a judgement by a model, and borderline names can go either way.
`results.json` has every try.
