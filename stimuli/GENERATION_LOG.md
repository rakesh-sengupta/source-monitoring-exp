# Stimulus provenance

## Human sentences
Written by Manvi Yadav (list "Human Written Sentences", 20 items, received 8 Dec 2026).
Used verbatim, except that apostrophes are set in one typographic style for every sentence
(curly ’), so punctuation glyphs cannot signal the source. `orig` in `stimuli.js` gives her number.

- 19 of 20 are used: 15 study items (5 per set) and 4 foils (2 per session).
- **M04 is not used.** It is a near-duplicate of M19 (both: Sultanate departments kept records of
  income, expenditure and salaries). As a foil it would be a lure, and studied alongside M19 the
  two could not be told apart at test.

| Role | Manvi's numbers |
|---|---|
| Set A | M02, M13, M01, M16, M07 |
| Set B | M05, M08, M09, M06, M17 |
| Set C | M19, M20, M12, M14, M18 |
| Foils, session 1 | M03, M11 |
| Foils, session 2 | M10, M15 |

Each set takes Sultanate administration, trade/economy and colonial items in roughly equal
numbers, and the foils are in-domain but not about any studied fact.

## AI sentences
- **System:** Claude (Anthropic), configured model `claude-opus-5-5`, in a chat session on
  8 December 2026. The serving model may differ from the configured one.
- **Instruction (summary):** write single-sentence statements about medieval and colonial Indian
  administration, trade and law, in the register of a school history textbook; match each human
  set's topic mix; 22–30 words; historically accurate, well-established facts only; no facts that
  repeat a human sentence; for each study item, a second draft stating the same fact in different
  words (used in the co-produced block); no stylistic flourishes.
- 19 used (15 study + 4 foils), 15 alternate drafts, 4 spares (`spares_ai`) for items that fail norming.

Word counts (study + foils): human mean 24.7 (SD 2.7, 19–30); AI mean 24.3 (SD 1.7, 22–28).

**Before running:** fact-check the AI sentences against a standard textbook. The belief question
("how likely is it that this sentence is historically accurate?") assumes human and AI sentences
are equally accurate. Check Manvi's sentences too: for example, the 1856 Act's usual title is the
Hindu Widows' Remarriage Act (M07 has "Widow’s").

## Norming (before data collection)
`norming_sheet.csv` lists all 57 sentences (study, alternate drafts, foils, spares) in a fixed
random order with no source information. `norming_key.csv` maps each row to its item and true
source; do not give the key to raters.

Tell raters that about half the sentences were written by a person and half by an AI system, and
ask them to mark each **H** or **A**. With 5 naive raters:
- keep an AI sentence only if at least 4 of 5 mark it H;
- drop a human sentence if 2 or more of 5 mark it A.

To replace an item, edit `stimuli/build/items.py` (for example, swap in a spare) and rebuild:

```
python stimuli/build/build.py .
```

This rewrites `stimuli.js` and the norming files. It also prints word counts, so you can check the
sets are still matched.
