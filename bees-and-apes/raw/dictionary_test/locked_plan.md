# Reading gestures with the full dictionary and no choices: locked plan

Files: `openended-2026-12-31/` and `dictionary-2026-12-31/`. Written before any model run. A small pilot, not registered publicly.

**The test.** Given a silent clip, the species and every published gesture and meaning, can an AI say in its own words what the animal wants?

**Dictionaries**, built by script and not trimmed. Apes: Graham and others 2018 (data file: every form and meaning, both species; its chimpanzee data are those of Hobaiter and Byrne 2014), Graham and others 2017 (descriptions), GesturalOrigins v1.0 (definitions of actions and goals). Elephants: Eleuteri and others 2026, Tables S5 and S7. The 2014 paper itself refused a plain request (403) and was not pursued, since its data are in the 2018 file.

**For our record only (the models are not told).** Published gestures of our clips that the dictionary does not list with their meaning: hand over the mother's eye; foot-pointing and hip shimmy; clapping (described, no meaning given); play is listed as a goal, but with no gesture.

**Clips.** 16 ape clips with a signal, 5 without, 4 elephants (captions cropped or covered; frames looked at). Random names. One ape clip keeps its authors' yellow ring. Three clips to a conversation, two for elephants.


**Scoring.** The judge is the other company's model: Opus judges Astra, Astra judges Opus. It sees only the "asking" sentence and a published meaning, in shuffled order, with no hint of condition. Each answer is paired with its own meaning and with the meanings of two other clips from different categories. Rule: `match_rule.txt`.
- **Strict score** (visible runs): match, and the model said there was a signal.
- **Best-guess score** (all conditions): match, whatever it said about a signal. Controls get this, their best chance.

**Pass, all needed, in both Astra visible runs, on the 16 ape clips:**
1. Strict score at least 4 clips above the covered control's best-guess score, and at least 4 above the no-video control's.
2. Strict score at least 4 clips above what the wrong-pair rate would give on 16.
3. Strict score above 5, the most any single constant answer can get ("let's go").
4. "No signal" on at least 4 of the 5 no-signal clips.

Elephants: a count only. "Move away" covers 80% of published cases and all four clips, so four of four would prove little.

**If it fails:** no new clip.

## Log
- 11:13 to 11:40. All 45 runs finished, none cut off. Checksums unchanged afterwards. Logs: no project file opened.
- 11:41. Judged and scored. Run 1 passes all four rules; run 2 fails rule 4 (silent on 3 of 5). **Overall: fail. No clip made.**

## Added 31 December, 13:30, on Mo's question: every model takes the same test
Locked before its first run. Same prompts byte for byte (the seven ape batches; the elephant ones are not repeated), same clips, dictionary and match rule, effort "high". Opus second try, Fable twice, Carbon twice (last). The prompts still contain clips 3, 10 and 19; they are answered but not counted. Judge for all new answers: Astra, which is from another company than all three. Wrong-meaning pairs made by the same code. Report every model and try: right of 13, silent on no-signal clips of 5. No model is picked as best afterwards. A cut-off run is "not run". Technical changes: a new runner that watches memory, clones of the clips instead of copies.
- 13:50. Carbon's first run was cut off at 9 minutes: not run. It now runs in its own detached queue with a 40-minute limit per answer (foreground calls end at 10 minutes), one at a time.
