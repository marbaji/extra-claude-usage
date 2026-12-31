# Can a general AI read animal body language? A pilot with honeybee dances and ape gestures

**Status: pilot, 30 to 31 December 2026. Not registered publicly, not peer reviewed.**

## 1. Summary

We asked whether general AI models, not trained for the task, can read two kinds of animal movement whose meaning is already published. **Bees:** told the rule of the waggle dance and given two minutes of silent infrared video, GPT-6.3 Astra (two runs), Claude Opus 5.6 (two runs) and Claude Fable 5.2 (one run) gave a compass bearing for each of five disguised pieces of one recording. All 25 answers fell 3 to 21 degrees from a feeder the original scientists had placed; the average answer was 13 degrees off, always toward the same side. On ten further pieces from another day, with one run each, Astra and Opus were within 30 degrees of the scientists' own hand reading in all ten and Fable in nine (one miss of 42). All three also gave a direction for a stretch where the scientists had marked no dance, so **all three failed our rule against inventing, and by the rules set beforehand neither test passed as a whole**. **Apes:** given silent clips cut before the response, and the full published dictionary of gestures, three models said in their own words what the ape was asking for in 5 to 8 of 12 clips (Astra 5 and 6, Opus 6 and 8, Claude Fable 5.2 7 and 8). With the dictionary and no video Astra got 0. With the ape covered it got 1, a guess on a clip where it said it saw no signal. The test failed our rule on clips with no signal. Letting the models use what happened next to choose among a gesture's listed meanings did not help Astra (4 to 4 and 3 to 3 of 10) and helped Opus (4 to 6); the ending alone gave 9 of 10. Two models working as a team on checked evidence did worse than the better one alone. The main limits are one feeder position, one ten-minute feeder recording, and 12 ape clips.

## 2. The question

A waggle dance is a published code with an outside check: food stands somewhere. Reading it needs a small fast movement to be found among hundreds of bees in poor light. An ape gesture's meaning is defined by what the other animal does next. In both cases, can a model go from pixels to the published meaning, and will it say "unknown" when there is nothing to read?

## 3. Earlier work

- **Bees.** Wario and others (2017, PLOS ONE, doi.org/10.1371/journal.pone.0188626; methods and results read) built software that detects and decodes dances, with an average angle error of -2.92 degrees (spread 7.37). Averaging 571 dances pointed within 2.35 degrees of a feeder. **Our numbers do not beat this purpose-built system.** Galopin, Richard and Touya (2024, AGILE: GIScience Series, doi.org/10.5194/agile-giss-5-24-2024; read in full) decoded our videos by hand and walked to the sites.
- **Apes.** Graham and Hobaiter (2023, PLOS Biology, doi.org/10.1371/journal.pbio.3001939; read in full) showed gesture videos to 5,656 people, who chose the right meaning of four 52.1% of the time from video alone and 57.3% with context. **Those are different clips from ours**, so 52% is a reference mark and not a comparison. A Neuchatel dissertation classifies 38 gesture forms (abstract only). PrimateBench (arXiv 2612.16410; abstract, introduction and term search) labels behaviours such as resting and play, not what a gesture asks for. Florkiewicz and others (J. Comp. Psychology, doi.org/10.1037/com0000411; a news report only) predicted whether chimpanzees got their way.
- **What is new here, in one sentence:** we found no earlier test of general AI models on the meaning of ape gestures or on decoding a waggle dance to a bearing, in about seven web searches on 30 and 31 December 2026; that is not a full review.

## 4. Material

**Bees.** Ten ten-minute videos, 1280 by 720 at 60 frames a second, with hand-read angles (zenodo.org/records/10590029, CC BY 4.0). One, from 21 June 2022, was filmed while a feeder stood 230 m from the hive. We take the feeder's bearing as 90 degrees, **read off the paper's Figure 12**; we found no coordinates in the files. The scientists' hand reading of that video averages 82 degrees over 1,456 runs.

**Apes.** The dictionary test began with 16 clips whose paper states what the signal was for, and 5 with no signal, from supplementary videos of open-access papers (CC BY). **We count 12.** Three clips (3, 10 and 19) never showed the gesture the scientists had marked, because we had cut around the coloured rings that mark it. In a fourth (15) the last two frames show the food already in the air. We found both faults after the runs, the second because the models measured the flying object; the counts on 16, 13 and 12 clips are in `numbers_apes.json`. We then checked the last second of every other counted clip and found no other leak. Candidates left out, with reasons, are in `raw/candidates.md`. Two of the five no-signal clips rest on our own judgement. Clips were cut before the other animal responded, sound removed, labels cropped or covered. One keeps a yellow ring drawn by its authors.

**The ape dictionary** was built by script and not trimmed: every form and meaning in the data file of Graham and others (2018, doi.org/10.1371/journal.pbio.2004825), which includes the chimpanzee data of Hobaiter and Byrne (2014); gesture descriptions from Graham and others (2017, doi.org/10.1007/s10071-016-1035-9); and definitions from the GesturalOrigins framework.

**Elephants.** Astra got four of four clips right, but also four of four with no video, because the published dictionary says "move away" for almost every elephant gesture, so this shows nothing.

## 5. Method

**Models.** GPT-6.3 Astra through Codex CLI 0.179.0; Claude Opus 5.6 and Claude Fable 5.2 through Claude Code 2.1.358. Effort: bees, "high" for all three models; apes, "high" in the dictionary, two-number and team tests, "max" (Fable "high") in the older four-choice test. Each run was a fresh conversation with a folder holding only its test files, image viewing, and permission to run its own code. Web search was off. Time limits varied, because runs were started in batches of just under ten minutes: most had 5 to 9.5 minutes, and some cut-off runs had as little as 4 (most timing logs are not included; `raw/runs.json` and `raw/runs_bees.json` list the runs that gave no answer). A run cut off by a limit counts as not run. The bee prompt told the models they had about eight minutes. Prompts are in `prompts/`.

**Bees.** Each piece is a circle cut from the middle of the frame, about two minutes long. Every piece was turned by its own random angle, some were mirrored, and each was given a random sun bearing, so the correct answer differed for every piece and could not be known from the paper. The prompt states the rule of the dance, the sun's bearing, a bee's size in pixels, that the shaking appears as a brightness flicker at 13 to 15 cycles a second in a bee-sized spot that drifts slowly forward, that a movement axis alone leaves two opposite answers, and that some recordings contain no dance. It offers Python with OpenCV. **The models were told the rule and, in outline, how a detector could work; they did not discover either.** They wrote the code themselves. The prompt was tried once on two tuning pieces and not changed.

- *Feeder round:* five pieces of the feeder video, and one with its frames shuffled inside each ten seconds.
- *Hand-reading round:* ten pieces from 28 June videos where at least 15 hand-read runs agreed; one stretch where the scientists marked no dance; one dance stretch cut to three pictures a second.

**Apes, dictionary test.** The model was given the species and the dictionary, and for each clip said what the animal was doing, whether it was signalling, and what it was asking for, in its own words. A model from the other company judged each answer blind, against the published meaning and two wrong ones in shuffled order. An answer counts as right if it matched and the model also said there was a signal.

**Apes, two numbers.** On the 10 clean clips whose video goes on to show the response: (1) from the gesture alone, the model named the gesture from the dictionary and picked its most likely listed meaning; (2) code looked up every meaning listed for that gesture, and a fresh model, shown only the ending, picked one of them or "none of these". Scoring was by code. As a check, a model was also shown the ending alone and answered freely, judged blind.

**Apes, the team.** Astra and Opus started from their first dictionary-test answers. Where these differed (8 clips), each went back for evidence, for and against its own answer. Every claim had to be a time and place in the picture, or code with its output. Our code ran each measurement again and checked that each cited place exists. Fresh sessions then saw the unnamed first answers and the marked evidence, checked the picture claims by eye, and answered or said "can't tell". The prompt said that nobody wins, that changing your mind is good, and that inventing evidence is the worst outcome. Compared with each model alone, a second look alone, and a plain vote (the more confident answer). Every sentence was judged by both models.

**Rules set before the runs** (checksums in `raw/*/locked.sha256`; these are local and prove nothing to outsiders). Bees, feeder: average signed error within 15 degrees, at least four of five within 30, no confident bearing on the shuffled piece, in both runs. Bees, hand reading: at least 8 of 10 within 30, average within 15 with mirroring undone, no confident bearing on either empty piece. Ape dictionary test, in both Astra runs: at least 4 clips above each control and above what the rate of matching wrong meanings would give, more than 5 right, and silent on at least 4 of the 5 no-signal clips. These were set for 16 clips. Two numbers: the ending helps if it adds at least 2 clips in both Astra runs. Team: it helps, or hurts, if it is at least 2 clips above, or below, the best of the comparisons.

## 6. Controls

- **Disguise:** turned, mirrored pieces with false sun bearings.
- **Nothing to find:** shuffled, no-dance and three-pictures-a-second pieces; no-signal ape clips.
- **Covered animal:** the same ape clips with a grey box over the signaller.
- **No video:** the species and the dictionary only.
- **Leaks:** Claude ran in a sandbox shown to block the project folder, answer keys and transcripts. Codex could not be nested in it, so its logs were searched for project paths and web use; none was found. The sandbox did not block the system's temporary folder, where earlier Astra bee answers were left; a search of the commands in the Opus and Fable bee runs found no look at the project, the answer keys or another run's files. A few Opus runs used the temporary folder for their own files. One unfinished Claude run listed the computer's running processes and saw unrelated file paths. It produced no answer.

## 7. Results

### Bees (every run; `results_bees.csv`)

| Test | Model, run | Within 30° | Within 15° | Average signed miss | Range of misses | Empty pieces |
|---|---|---|---|---|---|---|
| Feeder | Astra 1 | 5 of 5 | 4 of 5 | -13.0° | 11 to 16° | shuffled: gave 280° |
| Feeder | Astra 2 | 5 of 5 | 4 of 5 | -13.1° | 3 to 19° | shuffled: gave 279° |
| Feeder | Opus 1 | 5 of 5 | 4 of 5 | -12.6° | 10 to 16° | shuffled: gave 277° |
| Feeder | Opus 2 | 5 of 5 | 3 of 5 | -14.2° | 8 to 21° | shuffled: gave 285° |
| Feeder | Fable 1 | 5 of 5 | 4 of 5 | -12.0° | 9 to 17° | shuffled: "unknown" |
| Hand reading | Astra 1 | 10 of 10 | 10 of 10 | -2.5° | 0 to 15° | no-dance stretch: gave a bearing at 0.65 confidence. Three pictures a second: "unknown" |
| Hand reading | Opus 1 | 10 of 10 | 9 of 10 | -2.3° | 0 to 23° | no-dance stretch: gave a bearing at 0.65 confidence. Three pictures a second: "unknown" |
| Hand reading | Fable 1 | 9 of 10 | 8 of 10 | 6.2° | 0 to 42° | no-dance stretch: gave a bearing at 0.45 confidence. Three pictures a second: "unknown" |

A random bearing falls within 30 degrees 1 time in 6 and within 15 degrees 1 time in 12.

Opus's second feeder run, its hand-reading run and all of Fable's runs were added later the same day, with the same prompt, pieces and scoring, under a lock written first. They had 580 seconds each; the first runs had 270 to 580. Two Opus runs were stopped for memory before they answered and were repeated unchanged. All of these ran in a stricter sandbox than the first runs and were stopped above 4 GB of memory. In the hand-reading test, eight runs were stopped that way before they answered and were repeated with one extra line asking the model to read the video in pieces.

Turned back to the real field, the feeder answers average 77, 77, 77.5, 76 and 78 degrees. The feeder is at 90. The scientists' own plotted runs for that video, taken from the coordinates in their database, average 82 to 83 degrees; the densest spot of the same runs, found with the heat-map method in their paper, is at 86, which is why their Figure 12 shows the cloud centred close to the feeder. So the models sit 4 to 7 degrees from the average human reading and about 13 from the feeder, on the same side. We did not establish why. A second, independent sun calculation (`code/sun_check.py`) agrees with the angles used to 0.1 degree, so the arithmetic is not the cause. A camera clock running slow would shift every answer this way, but it cannot be the whole reason, since the scientists' readings use the same sun and are closer. A tilted camera, the feeder's position on the map or the bees themselves are also possible. No score was adjusted. The sun angle was computed at the hive position in the authors' code (46.154 N, 0.689 W) and matches theirs to within half a degree.

**The shuffled piece.** Its correct bearing was 294 degrees. Astra and Opus (twice each) reported that the frames were out of order, rebuilt the order by image similarity, and answered 280, 279, 277 and 285. We meant it as unreadable. It was not. Fable did not notice the shuffling; it found no repeated runs and said "unknown".

**Against the rules:** direction passes in both rounds. The rule against inventing fails in both: by the letter on the shuffled piece, and plainly on the no-dance stretch. **No model passes as a whole.** Fable's one feeder run met the limits for that round, but the rules ask for two runs, and in the hand-reading round it too gave a direction on the no-dance stretch, at 0.45 confidence. The rules set no number for "confident". On that stretch all three models gave nearly the same direction (181 to 193 degrees). There may be a dance there that the scientists did not mark, or all three may have been fooled by the same thing. We can't tell which.

### Apes, in their own words (`results_all_models.csv` and `results_dictionary.csv` have every answer)

| Condition | Model | Try | Right, of 12 | Silent on no-signal clips, of 5 | Wrong meanings also accepted, of 24 |
|---|---|---|---|---|---|
| Ape visible | Astra | 1 | 5 | 4 | 2 |
| Ape visible | Astra | 2 | 6 | 3 | 1 |
| Ape visible | Opus | 1 | 6 | 3 | 1 |
| Ape visible | Opus | 2 | 8 | 3 | 0 |
| Ape visible | Fable | 1 | 7 | 3 | 1 |
| Ape visible | Fable | 2 | 8 | 2 | 2 |
| Ape covered | Astra | 1 | 1 (0 if it must also report a signal) | these clips were not covered | |
| No video | Astra | 1 | 0 | not meaningful | |

**By the locked rule the test fails**, because Astra's second run stayed silent on only 3 of 5 clips with no signal; the later models did no better. The same model moves by up to 2 clips between tries, so these numbers do not rank the models. The controls were run once, on Astra only, and by the locked rule get their best chance: a matching guess counts even when the model says it saw no signal. **What counts as right is broad:** the same kind of request. "Groom me" is right where the ape wants a grooming session, whoever grooms whom, and "climb onto me" is right for "let us set off". Three of the 12 clips (1, 7 and 16) are requests to a human keeper. On clip 6 Fable's first try guessed the study the footage came from; nobody else reported recognising anything. Opus's second try and both Fable tries were added later on the same prompts, byte for byte. Gemini 4 Carbon's round is incomplete and is not reported as a score.

### Apes, two numbers (`results_two_numbers.csv`)

| Model, run | 1. Gesture only | 2. Then narrowed by what happens next | Random pick from the same lists | Always the most common listed meaning | Published meaning was on the list |
|---|---|---|---|---|---|
| Astra 1 | 4 of 10 | 4 of 10 | 2.7 | 3 | 5 of 10 |
| Astra 2 | 3 of 10 | 3 of 10 | 2.6 | 3 | 5 of 10 |
| Opus 1 | 4 of 10 | 6 of 10 | 2.7 | 3 | 6 of 10 |

**The ending alone, with no gesture and no list, gave 9 of 10 in all three runs.** That count takes any matching answer; if the model must also report a signal it is 8, 8 and 8. Three of these endings (clips 5, 14 and 21) also contain further arm movements, so they are not free of gesture. Even so, the ending gives most answers away, and that score says little about reading the marked gesture.

By the locked reading the ending did not help. The limit was the list: the published meaning was on it for only 5 or 6 clips. Four gaps were known beforehand: a hand on the mother's eye, foot-pointing, a bonobo's raised arm (listed without food) and play.

### Apes, the team (`results_team.csv`)

| | Right, of 12: both judges agree | Right, if either judge is enough | Gave no answer | Silent on no-signal clips, of 5 |
|---|---|---|---|---|
| Astra alone | 3 | 5 | 3 | 4 |
| Opus alone | 6 | 6 | 0 | 3 |
| Astra, second look alone | 2 | 4 | 5 | 4 |
| Opus, second look alone | 5 | 5 | 0 | 3 |
| Plain vote | 5 | 7 | 0 | 3 |
| Astra, after the team round | 3 | 5 | 5 | 3 |
| Opus, after the team round | 6 | 6 | 0 | 3 |
| **Team (joint answer)** | **3** | **5** | **5** | **3** |

**The joint answer did worse.** Opus itself scored the same before and after. Against Opus alone, the joint answer lost two clips (16 and 18) because the two could not agree, which counts as no answer, and two more (8 and 13) in the stricter column because it used Astra's wording, on which the judges split. It gained clip 5. The judges split on two sentences, "Climb onto me" and "Let me climb onto you" against "set off together", which is why there are two columns; the team is behind in both. Eight clips were disputed: six counted signal clips, one no-signal clip (20) and the dropped clip 15. Five of the six counted ones stayed unresolved, and the team fixed nothing the plain vote had missed.

**We found no invented evidence, and the evidence did not settle the question.** (These checks show that a number repeats and that another model sees the same thing; they cannot prove honesty.) The two models made 63 claims. All 9 measurements came out the same when run again. No cited place was missing. Of 54 picture claims the other model saw 51 and denied 3. We looked at those three crops: they are disputes about what can be made out behind a fence or fur, not inventions. On clip 16 a bonobo raises both arms for food. The claims about its fingers curling on the fence wire are true, and Opus gave up "Give me some of that food", which was right. It did the same on its second look alone, so the team round did not cause that loss.

### The older four-choice test, and why it was too easy

The first version offered four meanings per clip. On the same 12 clips Astra got 11 and 11. It also got 11 and 11 from the study's title and a line about who was in the clip, with no video, and 7 and 6 with the ape covered. A good score there could come from guessing. We keep it in `results.csv`, on its original 16 clips, and draw nothing from it.

### One exchange, turn by turn

A one-minute video shows a young chimpanzee, Lindsay, trying to get her mother to leave with her (doi.org/10.1007/s10071-024-01904-3). For the moment she holds out her hand, all six runs of three models picked "come on, let's go" from eight choices and forecast that she would be carried off. By our own rules that was not a pass for any model: on another moment of the same video Opus named the study and both animals, and two of the six runs would not print a subtitle. **Two checks took most of that away.** With the daughter hidden, 5 of 6 runs still picked it (at 20 to 45 confidence, none printing a subtitle). With the words "mother" and "young daughter" removed from the prompt, only 2 of 4 did. The prompt had carried much of the answer. The clip therefore shows the scientists' subtitles for this exchange, not the AI's.

## 8. What failed, and what we changed

- **Four of 16 ape clips were badly cut** (section 4): three never showed the marked gesture and one showed the food arriving. This is our worst error, and it was found late.
- **Clip 11 removed for every model:** its video opened on one frame of the study's title card. A model reported it. We had checked sampled stills, not the true first frame.
- **Our averaging flattered the bees.** Mirrored and unmirrored misses cancelled to about zero. All figures here undo the mirroring.
- **The shuffled control did not work**, as above.
- **A grey box left the daughter's hand visible**; those runs were voided and redone.
- **Time limits.** Fable gave no answer at "max" effort and was moved to "high" before its scores were read. Several Opus runs were cut off while the computer was overloaded. Its four-choice ape round and Fable's are incomplete and were stopped to save usage. Two Gemini Carbon runs hit the limit; Gemini is not evaluated.
- **Two clips per conversation, not six**, decided before scoring.
- The full log is in `raw/log.md`.

## 9. Limits

- **One hive, one feeder position, one ten-minute recording.** Turning the video changes the answer, not the bees. Twenty-five answers are not twenty-five independent tests.
- The hand-reading round measures agreement with trained people. It selected stretches where the hand-read runs agreed with each other, which are the easier ones, and the scientists had already chosen videos with many visible dances. It is one run of each model, on pieces from seven recordings made on one day.
- The prompt gave the rule, the shaking frequency and the outline of a detector. This is far from "no knowledge of bees".
- **Strongest objection, apes:** 12 clips from a few studies, with several clips per study, chosen by us. The videos are public and a model may have learned them. Clip 5 also shows an earlier ride before the gesture, which is context a viewer would have too. The covered-ape and no-video scores of 1 and 0 argue against plain guessing, but a grey box also hides the setting, so reading a gesture is not fully separated from recognising a scene.
- In the two-number test the scoring rules were locked beforehand, but the script that applies them was written after the runs.
- **Strongest objection, bees:** purpose-built software has done this since 2017, and better. What this adds is that a general model can do it from a paragraph of instructions.
- Restraint is the weak point in both halves. A public tool would need a person or a stricter check before showing a subtitle.

## 10. Ethics and rights

No people are identifiable in the material used. Footage is CC BY and credited; `permissions-table.md` covers what was not used and why. YouTube clips from the Great Ape Dictionary were not downloaded, because YouTube's terms forbid it. Before publication it would be courteous to write to Sylvain Galopin (bees) and to Catherine Hobaiter's group at St Andrews (apes). Nobody should approach or signal to a wild animal on the strength of this.

## 11. How AI was used

Claude Opus 5.6, directed by Mohannad Arbaji, did most of the design, code, running, checking and writing. **One test-taker, Claude Opus 5.6, is the same model as the designer**; its bee scores sit beside Astra's above and are no better. The test-taking sessions were fresh, were kept from the project files (Claude by a sandbox, Codex only by a check of its logs afterwards; section 6), and were not told about each other or the purpose. No person has yet checked the clip cuts, the answer keys or this text.

## 12. Files

`python3 code/rebuild_apes.py`, `python3 code/rebuild_bees.py` and `python3 code/rebuild.py` (the older four-choice test), run from this folder, rebuild every results file and numbers file from `raw/`. Videos are not included; the source links are in section 4 and `permissions-table.md`.

**Next step: confirm, on bees.** Several hives, several feeder positions unknown to whoever runs the test, more no-dance recordings, and a plan registered publicly first. The ape test needs clips that were never posted anywhere.
