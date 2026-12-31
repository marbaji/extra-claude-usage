# Where is the puck? Asking AI that can only see the fans: a pilot

**Summary.** We hid an ice hockey rink and gave four AI models only pictures of the spectators, one a second, and asked where the puck was. One held-out clip had live play (18 seconds). On it, all 14 runs started at the correct end, moved left in mid-clip as the puck did, came back, and ended play just before the listed goal. They missed by 4.6 metres (15 feet) on average on a 60-metre rink; the best guess that never moves, picked with hindsight, misses by 9.4 metres (31 feet). On clips where no goal counted, 5 of 19 runs called one anyway. Two mistakes of ours were corrected after results were seen, a timing error and wrong puck positions, and each correction improved the score: from 10.5 to 7.8 to 4.6 metres. Letting the models argue, or work as a team on checked evidence, did not stop the invented goals. One clip cannot show a general ability, and our own pass rule, which needed three such clips, was not met.

## 1. The question
If a video leaves an event out but keeps the people watching it, can an ordinary AI model work out the event? It is not obvious: heads here are about 40 pixels wide, people glance around, and a crowd watches what matters, which is not always the puck. The original aim was a tennis ball's path. No usable tennis footage was found, so this pilot uses hockey, along the length of the rink only.

## 2. Earlier work
- Kodama et al. 2018 (read in full): 48 people per camera in a tennis stadium looked at a box placed at 22 known spots. One person's gaze missed by 13.99 m; 24 combined missed by 10.39 m.
- Abe et al., Nikon Research Report 2023 (read in full, in Japanese): seven basketball spectators. The ball holder was inside the half of the court the crowd was judged to be watching in 90% of 100 frames, against 50% by chance.
- Takeda et al. 2021 (technical report, read in full): people watching performers on a stage; worked on simulated data, not on their real recordings.
- Setti et al. 2017, the S-HOCK dataset (sections on data, head pose and crowd excitement read): used the known puck position to improve head readings, the opposite direction.

**What is new here, in one sentence:** general AI models, not trained for this, given only crowd frames of a real game and scored on a moving target. Going from a crowd to the play is not new. We found no earlier test of this exact kind in about a dozen web searches on 30 and 31 December 2026, which is not enough to claim a first.

## 3. Material
S-HOCK small release, from the Internet Archive's 2016 copy (the authors' site did not respond). Five 31-second segments from the 2013 Winter Universiade, with crowd cameras (1280x1024) and a rink camera recorded in sync. Segments 118 and 321 were for development; 046, 026 and 345 were held out. Two of the held-out segments turned out to contain no live play (an injury, a face-off wait), so they serve as cases with nothing to find. That leaves one scored clip.

**The puck's true position.** The first marks were made by eye by the Claude session that ran this study, once a second, mostly from the players. They were later checked by two fresh AI sessions (GPT-6.3 Astra and Opus 5.6) that saw only the rink pictures, three for every half second, and not the crowd, the first marks or each other's. The two agreed within 10 feet at all 51 moments both could place, and usually within 1 foot. The first marks were 17 to 19 feet off theirs on average on the scored clip, and wrong at second 13 by about 23 metres. The rule for the new key was locked before the checkers ran: the middle of the marks wherever two of the three lie within 10 feet, all other seconds left out. That keeps 29 half seconds of the scored clip, including the seconds around 8, 9 and 12 when the puck is far left; the seconds between, when it is furthest left, are left out. On 8 of the 29 both checkers say they can see the puck itself. No person has checked the marks; a check sheet exists.

## 4. Method
- **Direct test.** 31 frames, one a second, cropped to the crowd, no sound, neutral file names. The full prompt is in `prompts/prompt.txt`; it gives the rink's size, the camera's place and the half-second reaction delay, and was tried on one development clip and then frozen. Models: `claude-opus-5-6`, `claude-fable-5-2` and `gpt-6.3-astra` at maximum effort, and `gemini-4-carbon-high`; 31 December 2026; all able to run their own code. A fifth, `gemini-4-neon-xhigh`, was cut off by a usage limit before it answered and counts as not run, as does one Carbon run on the face-off clip. Some planned second runs were skipped to save usage. The models saw all 31 frames at once, so a guess for second 5 could use second 17.
- **Sealing.** The Claude runs could not open the project folder; this was checked by trying to list it and being refused. Astra ran in its own sandbox in a folder holding only the frames; its logs were searched for the dataset's name and for web use, and nothing was found.
- **Fixed rule.** Share of fans facing right minus left, times 28.1 m, read half a second late, capped at 30 m either way. Fitted on the development clips and frozen. The face-finder version first turns its average nose offset into that share (11.8 x offset + 0.21, held within 1.1 either way, fitted on the development clips against the human head labels), so it can pass 28.1 m.
- **Timing correction, made after seeing results.** The picture given as second k shows k + 0.97 s of video, because of how the frames were cut; the rink still behind the mark for second k shows k + 0.23 s. Both were measured by matching pictures to video frames. AI answers are therefore read 0.74 s earlier when scored, on every clip. Uncorrected scores are the last column of `results.csv`.
- **Crowd sections.** Three separate parts of the stand, A, B and C, each filmed by its own camera; B was run twice per model, and is the only section given to Carbon.
- **Simple guesses.** Set in advance: the middle, the development average, a steady beat. Added after seeing results: the best single spot with hindsight, always at the right-hand goal, and a made-up story (start right, drift to centre, return for the goal).

## 5. Results
All rows are in `results.csv`; `python code/build.py` rebuilds them.

| Scored clip 046, average miss in feet | first puck marks | new key |
|---|---|---|
| Always the middle | 71.8 | 52.3 |
| Best guess that never moves, chosen with hindsight | 35.1 | 30.9 |
| Always at the right-hand goal | 43.6 | 48.7 |
| Made-up story (right, drift, back for the goal), average (best timing) | 45.2 (34.1) | 35.2 (25.4) |
| Fixed rule, human head labels | 25.2 | 25.8 |
| Fixed rule, face finder | 37.8 | 39.4 |
| **14 AI runs** | **25.6** (21.4 to 38.6) | **15.0** (9.9 to 23.7) |

Both columns use the timing correction. Without it, against the first marks, the runs averaged 34.3 feet. All rows are in `debate/rescore.csv`; `results.csv` holds the first-marks scores.

![The puck and the AI runs](figures/path.png)

- **Against the simple guesses.** With the new key all 14 runs beat the best fixed spot and every version of the made-up story.
- **Shape.** Every run turns left in mid-clip and returns. Most of the error is there: 31 feet on average between seconds 7.5 and 13, against 10 elsewhere. The runs reach between +4 and -21 m; the puck was at -22 m at second 9 and may have gone further.
- **End of play.** All 14 stop live play after picture 16. The dataset lists a goal at second 17. Most runs say they used that celebration to set their scale; how much this helped was not tested.
- **Nothing to find.** Injury clip, 8 runs: five said no live play in any second (Opus twice, Astra twice, Carbon once). Three invented play: Fable twice (18 and 19 seconds) and Carbon once (18 seconds, with a rush and a goal). Face-off wait, 5 runs: all correct (Opus twice, Astra twice, Fable once).
- **Development clips, new key.** 321: 17.8 to 26.9 feet over four runs, against 28.0 for the best fixed spot. 118, where the prompt was tried: 16.5 feet, worse than the best fixed spot (9.2).
- **Wrong crowd (first puck marks).** The face-finder rule, scored on clip 046 with other clips' crowds, missed by 18 to 36 m against 11.5 with its own. On clip 321 this control failed: two wrong crowds (5.0 and 7.7 m) beat the right one (9.1 m), one of them from a clip with no live play.

No 95% range is given for the AI runs: they all describe the same 18 seconds, so the sample is one.

## 6. What failed
- **Tennis.** Commons, the Internet Archive, stock sites and research sets held no match with readable faces and a visible ball.
- **False goals.** Five of the 19 runs on clips where no goal counted called one: Opus and Astra on 118 (the dataset lists a shot and a save, and play restarts with a face-off beside that net, though a player and the crowd celebrate), Fable on 321 (the same), and Fable and Carbon on the injury clip, where applause seems to have been read as a celebration. So a goal call from this method cannot be trusted by itself.
- **More footage.** Seven minutes of volleyball and five of basketball from one school gym: the camera follows the ball, so the framing gives the answer away. A fixed-camera gym: the onlookers were too few and too small.
- **Off-the-shelf head readers.** Three 6DRepNet-family models agreed less with human labels than a simple nose-against-eyes measure (`data/head_reader_comparison.txt`).
- **The pass rule** (`prompts/pass-rule-locked.md`) needed three scored segments. It was not met.

## 6b. Does it help if the models talk to each other?
Two locked designs, run after the main study (`debate/`). In the first, tried on clip 118 only, Opus and Astra argued over their saved answers. In the second they were told they were one team, gave claims that code could check against the pictures, and answered from the marked evidence.

| | Invented goals, clips 118, 321, 026 | "Can't tell" | Real goal kept | Miss on 046, Opus / Astra |
|---|---|---|---|---|
| Alone, as saved | 2 of 6 | 0 | 2 of 2 | 11.5 / 12.5 ft |
| Second look alone | 2 of 6 | 0 | 2 of 2 | 16.9 / 17.8 ft |
| Team on checked evidence | 2 of 6 | 3 | 2 of 2 | 10.7 / 10.8 ft |
| Plain vote of the saved answers | 1 of 3 | 0 | yes | 10.5 ft |
| Vote of the team's answers | 1 of 3 | 0 | yes | 10.7 ft |

By the rule set beforehand it did not help: no fewer invented goals, and no better than a plain vote. On clip 118 Astra, looking again alone, withdrew the goal because a celebration "cannot establish that the puck entered the net"; after either kind of discussion both models kept it. The team said "can't tell" three times; in all three the saved answer had been a correct "no". Of 63 claims, code confirmed 29, did not confirm 6 and could not check 28; one contradicted our measurement. With two debaters and four clips this can only show that no large effect appeared.

## 7. Limits
**The strongest objection:** the models read a cheering crowd, fixed a goal at second 17, and drew a plausible story back from it. One clip with one goal cannot rule that out. The mid-clip swing, also present in the fixed rule, is evidence against it, but it is a single swing. Both corrections, timing and puck marks, helped our result and came after it was known. The first is measured and the second was made by sessions that saw neither crowd nor guesses, under a rule locked beforehand, but a reader should weigh that. The two checkers are also models that took the test. Results are along the rink's length only. Local checksums show the rules were written first; they are not a public registration. The event list, the logs of the leak checks and the checksums are not in this bundle, so those points rest on the session's own account.

## 8. Ethics and rights
The 2017 paper says the data are "free to use for research purposes". No statement about showing frames publicly, and none about spectators' consent to that, was found. This bundle holds no footage and no face data. The volleyball and basketball footage probably shows minors; it was measured locally, never sent to an outside model, and is not included.

## 9. How AI was used
A Claude session designed the test, wrote the code, marked the puck, ran everything and wrote this, directed by Mo. No person has checked the marks or the numbers. The test runs were fresh sessions that were not told about the study. Two of the four test-takers are Claude models, the designer's own family; their scores sit beside the others' in `results.csv`.

## 10. Files
`raw/` answers, `data/` puck marks and measured route, `prompts/`, `code/build.py`, `results.csv`, `summary.json`; `debate/` the discussion test, the new puck key and `debate/code/score.py`, which rebuilds the scores.

**Next: confirm, on new footage, or stop.** It should not be presented as a finding on this evidence.
