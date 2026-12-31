# Can AI recover the words marked "unintelligible" in the Watergate tape transcripts? A small pilot

**Summary.** Government typists left gaps marked "(unintelligible)" in their transcripts of the Nixon White House tapes. We asked whether current speech tools can fill them. We used 32 gaps, holding 46 content words, where an earlier official transcript gives up and the later trial transcript prints words. The method chosen on separate practice gaps recovered 5 of 46 words (11%; 95% range 6% to 18% when whole conversations are resampled). A text model that saw the surrounding print and heard nothing recovered 4 to 6. It also wrote invented phrases for 5 of 52 control clips: 4 of 32 gaps played backwards and 1 of 20 quiet stretches. We had fixed three conditions in advance: at least 23 words, at least three times the no-sound score (about 16), and at most one invention. It failed all three, so we give no reading of any gap that is still open. A second test found that the sound is not empty: asked to rank about 35 phrases, most of them borrowed from other gaps and out of place in the sentence, the Whisper model put the official words first in 18 of 32 gaps, and in 0 of 32 when another gap's sound was swapped in. Against plausible guesses only, the lead is smaller. The main limit is that the answer key is what a later official transcript prints, not certain truth.

## The question

The tapes ended a presidency, and the official transcripts still have holes. AI transcripts of the tapes are now being published at scale. A speech model tends to write fluent words over noise, and these are a real person's words about crimes, so it matters whether what it writes in those holes can be trusted. The answer was not obvious: today's tools are far better than those of 1974, and the later trial team did hear words the earlier team had missed.

## Earlier work

- The Hoover Institution announced on 30 September 2026 a project led by Luke Nichter to transcribe the tapes with AI and check them by hand, and reports 98% accuracy on clean audio. (Read: search summaries of the announcement, not the full page.)
- Easy Nixon publishes unreviewed machine transcripts of more than 19,000 conversations, made mostly with Whisper large v3, and tells readers to check them against the audio. (Read: search summaries of the site's About page and disclaimers.)
- The National Archives tested in 2001 to 2003 whether the erased 18.5 minutes could be recovered; no speech was. That is a different problem, because that tape was erased. (Read: search summaries of the press releases.)

What is new here, as far as four web searches on 31 December 2026 showed: a test aimed at the marked gaps themselves, with an answer key, a no-sound comparison and a check for invention. Four searches are not a literature review, and we do not claim to be first.

## Material

Recordings: the Nixon Library's trial exhibit recordings (exhibits 1, 3, 4, 13, 16 and 17) and conversation 886-008. Second digitised copies came from nixontapes.org and the Miller Center. The recordings are National Archives material. No site refused a request.

Transcripts: the earlier versions posted by the Nixon Library for the Watergate Special Prosecution Force tapes (some are headed as House impeachment staff transcripts of July 1974), and the trial exhibits.

A script compared the two versions of 12 conversations and kept places where one has "unintelligible" and the other prints 1 to 15 words including a content word. Earlier-gap, later-words places are the 32 test gaps. The reverse direction gives 17 practice gaps (36 content words). Five conversations gave no usable gap or were left out because the versions align badly: 741-010, 882-012, 885-007, 422-020 and 428-019. Two alignment faults were dropped by name before the key was locked. The two versions share a base draft, so most gaps sit in the same place in both and cannot be scored.

## Method

Each gap was timed on the tape by matching a first machine transcript to the printed words either side. The windows are approximate: when that transcript missed printed words next to a gap, the window grew to include them. That happened in 25 of the 32 test gaps (windows run 0.8 to 13.5 seconds, median about 2.3). One test gap was placed by hand and one widened by hand after reading the machine words around three of them; very short windows were set to 0.8 seconds. Each clip is the window plus up to 11 seconds either side. The words a tool wrote between the printed neighbours were taken by text alignment.

On practice gaps only, we tried 31 combinations: Whisper large v3, NVIDIA Parakeet 0.6B v2, Cohere Transcribe 2.0, Qwen3-ASR 1.7B, IBM Granite Speech 4.1 2B, and Google Gemini 4 Neon and Carbon (low effort), with sound left raw, levelled, filtered, noise-reduced, slowed or shortened, and from a second digitised copy. We also tried sampling many candidate phrases from the sound and ranking them by the sound. The best practice score was 6 of 36: Cohere with a 150 to 3,800 Hz filter and levelled loudness. It was frozen in writing and run once on the test gaps.

What each model received: the speech models and Google's models got the sound clip and nothing else. Claude Opus 5.6 and GPT-6.3 Astra (high effort, two runs each) got 60 printed words either side and no sound; neither can take sound by the route we used. All local models ran at zero temperature. Prompts are in `prompts/`.

**The ranking test.** Whisper scores how likely each phrase is given the sound, minus the same score with the gap silenced. The list holds the official words, the official words of every other test gap, and up to four text-model guesses.

## Controls

- Nothing to find: 20 quiet stretches at least 6 dB below their surroundings, and each test gap played backwards. An invented phrase is two or more words with at least one content word.
- No sound: the text-model guesses above. This also covers a model simply remembering the published transcripts. One flaw favours the guessers: all passages sat in one prompt, and a practice passage prints "him up", the answer to one test gap, which all four runs then got. Without that gap they score 3 to 5.
- For the ranking test: the same words scored against another gap's sound, and against the window reversed.
- A made-up sentence checked that Google's model really hears sound. It wrote it down exactly.

## Results

| Test gaps, 46 words | Right | Inventions in 52 empty clips |
|---|---|---|
| **Cohere, filtered (the frozen method)** | **5 (11%)** | **5** |
| Whisper large v3 | 2 | 2 |
| Gemini 4 Carbon | 1 | not run |
| Gemini 4 Neon | 0 | 0 |
| Parakeet | 0 | 2 |
| No sound: Claude Opus 5.6, two runs | 5, 6 | |
| No sound: GPT-6.3 Astra, two runs | 5, 4 | |
| Needed to pass | 23 | at most 1 |

All practice and test runs are in `results.csv`. A separately written recount also gives 5. Counting an official word anywhere in the clip (23 to 36 seconds), a very generous measure, gives 12.

The tools also struggled with the clear speech beside the gaps: they wrote 45% to 59% of the printed content words within 12 words of a test gap. Every tool except Cohere wrote nothing at all in most of the gaps.

Ranking test, official words first:

| | Real sound | Another gap's sound | Reversed | Chance |
|---|---|---|---|---|
| Practice, 16 gaps | 12 | 3 | 2 | 0.9 |
| **Test, 32 gaps** | **18** | **0** | **1** | **0.9** |
| Test, only phrases of similar length | 19 | 0 | 2 | 1.8 |
| Test, only plausible guesses (30 gaps that have one) | 24 | 11 | 10 | 8.1 |

The difference between real and swapped sound is 0.56 of gaps (95% range 0.47 to 0.67, resampling seven conversations). The last row is the hardest comparison and the weakest result, because plausible guesses fit the sentence and the other phrases do not. Since most windows also hold some printed words, we looked at the 7 that hold none: the official words came first in 7 of 7 with the real sound and 0 of 7 with swapped sound. In the other 25 it was 11 and 0.

## What failed, in order

1. Plain transcription in all 31 combinations scored 0 to 6 of 36 on practice gaps, below Claude's no-sound guesses (7 and 8; GPT's were 4 and 4).
2. Noise reduction and giving Whisper the printed words first did not help (0 of 36 each, the same as Whisper on raw sound).
3. Our first way of finding the gap words, by word timing, was wrong for some models. We replaced it with text alignment before any test run.
4. Sampling phrases and ranking them: the right words were among the candidates for only 9 of 36 words, so no ranking could have saved it.
5. Google's models at high effort timed out on every tape clip we tried. Those are "not run", not misses. Low effort worked.
6. The plan called for two runs of each method. Local models are deterministic, so they ran once; Google's ran once to save quota.
7. In the gap the frozen method heard best ("no he's never admitted" for the printed "Oh he has never admitted"), the ranking test put the official words last. The two methods disagree on our best example, and we do not know why.

## Limits

- The key is what another team wrote down. In several gaps the tools agree with each other on something else, and we cannot say who is right. This is the strongest objection: some "misses" may be errors in the key. It is unlikely to rescue the result, since the score would have to rise more than fourfold.
- The sample is small and comes from seven conversations.
- These gaps were filled by a later team, so they are probably easier than the gaps still open.
- The ranking test shows that information survives. It does not recover words, because someone has to supply the right phrase. It uses one model, and we never tested it on two competing human readings.
- Backwards speech is still speech-like, so it is a harsh test for invention, and four of the five inventions came from it. On the 20 quiet stretches alone the count is one, which would meet that condition. The other two conditions fail by a wide margin either way.
- The locks are local checksums. This was not publicly preregistered.

## Ethics and rights

These are recordings of real, named people discussing crimes. We offer no reading of an open gap. Full machine transcripts were left out of the files for that reason, because they run across open gaps nearby.

## How AI was used

Claude (Opus 5.6) designed the details, wrote the code, ran the tests and wrote this draft under a plan directed by Mohannad Arbaji. No person has yet checked the clips by ear. The text models that made the no-sound guesses ran in empty folders without the project files; one is the same model as the designer, and its scores are shown separately.

## Files

`python3 code/rebuild.py` rebuilds every score, `results.csv` and both figures from `raw/`. The extracted gap words are in `raw/fills.json`, the key in `raw/key.json`, the locked rule and frozen method in `raw/rule.md` and `raw/frozen.md`. `raw/key_locked.json` is the key exactly as locked (its checksum is in `raw/locked.sha256`); `raw/key.json` is a shorter copy. Not rebuilt here, because they need the recordings or the full machine transcripts: the ranking scores themselves, the around-the-gap percentages, the anywhere-in-the-clip count, the candidate count, the second recount and the hand placements.

**Verdict: stop on recovering open gaps.** One separate follow-up may be worth testing: whether the sound can referee places where two published transcripts print different words. Nothing here shows that it can.
