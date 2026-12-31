# Two numbers for reading ape gestures: locked plan

From Mo's change to an internal note, about 12:10. Replaces the whole-scene design as the main test. Files: `twostep-2026-12-31/`. Written before its first run. A small pilot.

**Number 1, gesture only.** Clip cut before the response. The model names the gesture form from the dictionary's list for that species and its most likely listed meaning.
**Number 2, narrowed by what happens next.** Code looks up every meaning listed for the form named in step 1. A fresh model sees only the ending, the step 1 description and name of the gesture, and that list (alphabetical, no counts), and picks one meaning or "none of these". It is not told step 1's meaning.

**Clips:** the 11 fair clips whose video shows the response. Three no-signal clips are mixed into step 1 so that "no signal" stays a real possibility; they are not in either number.

**Scoring is by code, no judge.** Right if the chosen meaning is one of the goal names fixed in `ts_lib.py`: food = Acquire object/food; setting off = Climb on me, Climb on you, Travel with me, Travel with you; grooming = Groom, Initiate grooming; sexual = Initiate copulation, Sexual attention (copulation, GG rub); play = none, because the data file has no play meaning. "Follow" does not count for setting off, as in the earlier match rule. A gesture "not listed", a name not in the list, or "none of these" is a miss.

**Known dictionary gaps, stated now.** For four of the 11 the gesture the scientists filmed has no matching meaning in the file: clip_05 (hand on eye), clip_06 (foot-pointing), clip_16 (bonobo arm raise: food is not listed), clip_21 (play). They stay in the count as likely misses and are also shown separately.

**Beside the numbers:** list lengths; what a random pick from each list would score; what always taking the most common listed meaning would score; and "ending only" from the earlier design (free answers, judged blind).

**Reading fixed now.** The ending helps if number 2 is at least 2 clips above number 1 in both Astra runs. If "ending only" scores as high as number 2, that is said beside the two numbers.

Runs: Astra twice, Opus once, effort "high".

## Log
- Before this lock: the whole-scene design ran under its own lock (an internal note) and is kept as an earlier design. I had not read its answers when this was written.
- 12:13 to 12:33. All 27 runs finished, none cut off; checksums unchanged. Gesture only 5, 4, 5; narrowed by the ending 5, 4, 7 (Astra 1, Astra 2, Opus), of 11. No gain in Astra by the fixed reading.
