# Where two published Nixon transcripts disagree, can the tape decide?

Status: written before any sound was scored for this question. Follows an earlier internal plan (filling gaps failed; choosing between given phrases showed some signal). Asked for by the reviewing tab, standing in for Mo.

**Waiting on an answer:** nothing.

**Why it matters.** On 30 April 1974 the White House published its own edited transcripts. The House Judiciary Committee and the trial prosecutors heard many passages differently. If the sound itself can choose between two printed readings, a historian gets a referee nobody had, and it would work on any disputed recording.

**What is new, and what is not.** The committee compared the two versions by ear in 1974, and its comparison is published. Forensic listeners compare disputed readings too. New, as far as last night's four searches went: a scored test of a speech model as the referee, with a key, wrong sound and fake disputes.

**Material.** White House text: Internet Archive scan. Official text: the special prosecutor's/House committee version and the trial exhibits. A first count finds 634 places in 15 conversations where words differ between matching passages, many of them scanning noise.

**What counts as settled.** Both official versions print the same words and the White House prints different ones. Limit known now: the two official versions share a draft, so their agreement is weaker than two independent hearings. A second, smaller check: places where a speech tool that is not the referee writes one of the two readings unprompted.

**Sets.**
- Practice: settled disputes in the conversations of 15 September 1972, 21 March 1973 (afternoon), 22 and 27 March 1973.
- Test: settled disputes in 21 March 1973 (morning) and 14 April 1973 (morning, a tape not used before). None of the 32 gaps from the first round.
- Fakes: places where all versions agree, given two wrong but plausible readings.
- Wrong sound: the same disputes with another place's sound swapped in.

**No advantage for length.** Pairs must be within one word and one syllable of each other, sound different, and results are given separately for official-longer, equal and official-shorter.

**The referee.** Whisper large v3 scores each reading in its sentence, minus the same score with the disputed stretch silenced. It may answer "cannot tell". Thresholds are chosen on practice only, then frozen.

**Pass, set now. All must hold on the test set:**
1. At least 30 confident choices on settled disputes, at least 80% of them right.
2. Confident choices on at most 10% of the fakes, with at least 30 fakes.
3. Confident choices on at most 10% of the disputes heard with the wrong sound.
4. On those same confident disputes, at least 15 points better than a text model choosing from print alone.

If any fails, no unsettled dispute is judged or shown. If all hold, unsettled disputes (the official versions differ from each other or from a later historian) are run once and reported as a leaning with its strength, never as proof.

**Stop** when the test has been run once, or when fewer than 30 usable test disputes exist, or after three changes on practice without improvement.

**Mo's questions, first answers.** Big deal? A referee for disputed history, if it works. Of course it will do that? Last night's hardest comparison was 24 of 30 against 11 with the wrong sound, so no. How do you answer "it recognised it"? Same words, wrong sound: memory would still choose them.

## Log
- Set sizes: 55 test and 63 practice disputes after matching length and screening by reading only; 48 and 53 could be placed on the tape. Fakes: 55 test, 30 practice placed (GPT invented the wrong readings). GPT choosing from print alone picks the settled reading in 38 of 55 test and 42 of 63 practice disputes.
- Practice, first version: Whisper alone, choosing only when it would not freely write something much better. Right 82% of 34 confident choices, 2 of 30 fakes, 3 of 53 with the wrong sound.
- Change 1, practice only: add two other speech tools as witnesses when they write one of the readings unprompted.
- Change 1 raised practice to 31 of 34 right, 1 choice on 30 fakes, none in 53 with the wrong sound. Rule frozen (`raw/frozen.md`).
- Before scoring the test, second official versions of seven April tapes were found, so the test grew to 75 placed disputes (of 92) and 81 placed fakes (of 94).
- **04:50 Test, run once: PASS on all four conditions.** 48 confident choices, 43 right (90%, range 79 to 95%); 0 of 81 fakes; 5 of 75 with the wrong sound (7%); print alone 27 of 48 (56%). It gave no answer on 27 placed disputes, and 17 could not be placed.
- Next, as the plan allows: the unsettled disputes, once, with the frozen rule.
