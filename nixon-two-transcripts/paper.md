# Where two published Nixon transcripts disagree, can the tape decide? A small pilot

**Summary.** In 1974 the White House published its own edited transcripts of the Nixon tapes. The House Judiciary Committee's staff and the special prosecutor printed many passages differently. We asked whether speech models, given only the disputed seconds and the two printed readings, can choose between them. On 75 disputes where both investigators' versions agree against the White House, the method took a side in 48 and sided with the investigators in 43 (90%; 95% range 79% to 95% when whole conversations are resampled). The key has a known weakness, stated here first: the investigators' two versions share a draft, so their agreement is strong evidence and not certain truth. A text model judging the same 48 from print alone got 27 (56%). With two invented readings at the same 75 places, the method took a side in 1. With the disputed sound swapped for another place's, it took a side in 5. When a synthetic voice spoke the White House wording instead, it chose the White House 45 times, the investigators 0, and neither 3 times. (Of the 43 places where it had sided with the investigators on the real tape, 40 switched and 3 became "cannot tell".) At the few places where scholars at the Miller Center later made their own transcript from the audio, all 8 of its choices match theirs. All four pass conditions were fixed before the run and all were met. The result supports "an AI referee can help weigh two readings of a bad recording", and no more.

## The question

A disputed recording usually ends with two sides each sure of their own hearing. An earlier pilot (`../nixon-gaps-failed/`) found that speech tools cannot fill the gaps nobody could hear: they did no better than guessing. Choosing between two given readings is an easier job, but only useful if the method also knows when to stay silent.

## Earlier work

The House Judiciary Committee set its staff's transcripts beside the White House's and published the comparison in 1974 (Serial No. 34). That the two differ, and where, is the committee's finding, not ours. AI transcripts of the whole tape collection exist (Easy Nixon) or are under way (Hoover Institution). In a handful of web searches on 31 December 2026, none aimed at this question directly, we did not come across a scored test of speech models as referees between published readings. We make no claim to be first. Forensic work on disputed utterances is a field of its own, and we have not reviewed it.

## Material

- **White House text**: the April 1974 submission, from an Internet Archive scan (item `nixon-phone-calls`).
- **Investigators' text**: for each conversation, the version the Nixon Library posts for the special prosecutor's tapes (some are headed as House impeachment staff transcripts) and the later trial exhibit.
- **Sound**: Nixon Library recordings.

A script lined up the texts and kept places where the wording differs between passages that match on both sides, neither reading is a gap or a deletion, the two are within one word and one syllable of each other, and they are not near-spellings. Claude then removed scanning damage, fillers and spelling variants by reading only, before any sound was scored. It could see which reading was whose; the full candidate lists are in `raw/candidates_round1.json` and `raw/candidates_round2.json` so the screening can be checked. For all 48 answered test disputes we later looked at the page image: the White House wording is on the printed page every time, so none is a scanning error (`raw/page_image_check.json`). The scan is a 1974 reprint, so a typesetting slip in the reprint remains possible. That left 63 practice and 92 test disputes; 53 and 75 could be placed on the tape. Practice came from four conversations and the placed test disputes from seven others: 21 March 1973 (morning) and six in April 1973.

**Settled** means both investigators' versions print the same words and the White House prints different ones.

## Method

Three speech models vote.
- **Whisper large v3** scores each reading inside its sentence, and again with the disputed stretch silenced. It votes only if the plain difference and the difference after subtracting silence are both at least 2 and point the same way, and only if none of the readings it freely proposes scores better than both printed ones.
- **Cohere Transcribe 2.0** and **NVIDIA Parakeet 0.6B v2** transcribe the clip freely, without seeing the readings. Each votes if exactly one of the two readings appears in place.

The investigators' wording supplies the surrounding words Whisper is given, the text used to line up the free transcripts, and the timing on the tape. With the disputed sound silenced, those words alone favour the investigators in 32 of 75, so they do not explain the result.

The reading with more votes wins. No votes or a tie means "cannot tell". Everything was tuned on practice disputes, in one round that did two things: it added the two free transcribers and tightened Whisper's thresholds. The rule was then frozen (`raw/frozen.md`) and the test scored once.

The print-only judge is GPT-6.3 Astra (high effort, one run), shown the same sentences with the readings in random order and no sound.

## Controls

- **Fakes**: 94 places where all versions agree, given two plausible wrong readings invented by GPT; 81 placed. These sit in clear passages. After a reviewer pointed out that this makes them easy, we added a harder set: two invented readings at each of the 75 genuinely disputed places. That set was not part of the pass rule.
- **Wrong sound**: the disputed stretch replaced by sound from another dispute, everything else unchanged. A model that merely remembers the published transcripts would still choose.
- **Flipped answer**: for the 48 answered disputes, a synthetic voice spoke the whole sentence with the White House wording, and again with the investigators' wording, filtered to the tape's range and mixed with noise from the tapes. A model following the sound should switch; a model remembering the published text should not. We wrote down before running it that at least 80% of choices should flip.
- **Later scholars**: the Miller Center made its own transcripts from the audio for an excerpt of 21 March 1973 and for 23 June 1972.
- **Length**: matched as above, and reported by which reading is longer.

## Results

| Condition, set before the run | Needed | Test | Practice |
|---|---|---|---|
| Sides taken on settled disputes | at least 30 | 48 of 75 | 34 of 53 |
| Agreeing with both investigators' versions | at least 80% | 43 (90%) | 31 (91%) |
| Sides taken on fakes | at most 10% | 0 of 81 | 1 of 30 |
| Sides taken with the wrong sound | at most 10% | 5 of 75 (7%) | 0 of 53 |
| Better than print alone, same disputes | 15 points | 34 points (56%) | 21 points (71%) |

Counting every test dispute, including the 17 we could not place, the method sided with the investigators in 43 of 92. The test set was enlarged before scoring (see below). On the first 55 disputes alone the result is 28 of 31 against 21 of 31 from print, a gap of 23 points; the added ones give 15 of 17 against 6 of 17. The rule passes on the first set alone.

| Added checks, not part of the pass rule | Result |
|---|---|
| Invented readings at the 75 disputed places | took a side in 1; at the 27 places where it could not decide the real dispute, in 0 |
| Synthetic voice says the White House wording (48) | White House 45, investigators 0, cannot tell 3 |
| Synthetic voice says the investigators' wording (48) | investigators 43, White House 2, cannot tell 3 |
| Places settled by the Miller Center's own hearing (12) | matches Miller 8, against 0, cannot tell 4 |

The Miller places are few and mostly small words: one test dispute ("compounding, it grows") and three more on 21 March, and four of seven on 23 June 1972, where the comparison is between the trial transcript and Miller. We found no free scholarly transcript covering the other disputes.

It is not a length effect: 9 of 10 where the investigators' reading is longer, 21 of 25 where about equal, 13 of 13 where shorter. Alone, Cohere sided with the investigators in 36 of its 41 votes, Parakeet in 29 of 34 and Whisper in 25 of 30.

**The five it gave to the White House.** In all five, every tool that voted went against the investigators, for example "without going into too much detail", where the trial exhibit prints "now not going into". Two are "came" against "come". Some of these may be errors in the investigators' text. We have not changed the score for that.

**Examples.** Ten that change the meaning, with tape times, votes and both printings, are in `ten.md`.

**Unsettled disputes.** Where the investigators' own two versions differ, or the Miller Center's differs from the trial's, we ran the frozen rule once on 35 placed places. It leaned one way in 23, with all three votes in 8. All are in `raw/unsettled.json` with their votes. They are leanings, not findings, and none changes what is known about Watergate. On the best-known one, whether Nixon calls someone "a bum" on 23 June 1972, it could not tell.

## What failed or changed

1. Whisper alone with looser thresholds was right in 82% of 34 practice choices. The frozen rule, with three voters and tighter thresholds, was right in 91% of 34. With the looser thresholds and three voters the test would have been 48 of 55 right but would have failed the wrong-sound condition (10 of 75), so the tightening mattered.
2. The test set was enlarged from 55 to 92 disputes before any sound was scored, because second official versions of the April tapes turned up and we feared fewer than 30 choices. (The print-only judge had already run on the first 55.) The fear was wrong: the first set alone gave 31.
3. One 14 April exhibit recording was missing from its expected address; we used the Library's full recording of the same conversation.
4. One practice fake crashed the scoring because the model proposed nothing; the fix treats that as an empty proposal.

## Limits

- **The key is agreement, not truth.** The trial version was built on the earlier one, so an early mistake could sit in both. This is the strongest objection. It would lower or raise the score, but it does not explain why the same words stop winning when the sound is swapped.
- **The method chooses its cases.** It answers when the sound is clear enough, so 90% applies to those and not to every dispute.
- **5 of 75 is not zero**, so a single lean means little. Four of those five fall where the disputed stretch is only about 0.4 seconds long, and accuracy there is lower too: 16 of 20, against 27 of 28 on longer stretches.
- **Whisper-family and other models may have been trained on these public recordings and transcripts.** The wrong-sound and flipped-answer checks argue strongly against memory of the text; they cannot rule out memory of the recordings themselves.
- Synthetic speech is clearer than the tapes, so the flip test shows what the method follows, not how accurate it is.
- Screening was by one reader, an AI, that could see which reading was whose. No person has checked the clips by ear.
- One president, one recording system, seven test conversations. Local checksums, not a public preregistration.

## Ethics and rights

These are recordings of real, named people. We say which printed reading the tools favour. We make no claim about why the White House text differs: mishearing, editing and typing errors are all possible.

## How AI was used

Claude (Opus 5.6) wrote the code, screened the disputes, ran the tests and drafted this. The question came from a second Claude session standing in for Mohannad Arbaji, who directs the project and had not reviewed this part when it was written. GPT invented the fake readings and judged from print. A separate AI reviewer checked the first pilot and this one.

## Files

`python3 code/rebuild.py` recomputes Whisper's votes from its scores, tallies all votes, and writes `results.csv` and the figure from `raw/disputes.json` and `raw/checks.json`. The free transcripts' votes are stored with the words each tool wrote at that place (`heard`), so they can be checked by eye. `results.csv` holds placed disputes only; `raw/disputes.json` holds all of them. Re-deriving the scores needs the recordings; the scripts are in `code/`. The pass rule is in `raw/plan_with_pass_rule.md` and the frozen method in `raw/frozen.md`. The key, fakes and placements as locked are `raw/locked_*.json`, and match `raw/locked.sha256`. The plan's own checksum no longer matches, because log lines were added under the rule afterwards.

**Verdict: confirm.** Next: fresh recordings outside this collection, disputes settled by a cleaner copy of the same sound, people listening as a comparison, and the plan registered publicly first.
