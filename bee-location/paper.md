# Can a general AI put a pin on the bees' food? A pilot with one hive and one feeder

**Status: pilot, 31 December 2026. Rules locked locally before the scored runs; not registered publicly, not peer reviewed.**

## 1. Summary

An earlier pilot showed two general AI models reading the *direction* of food from bee dances. Here they also had to read the *distance*, which gives a point on a map. They got a dark hive video, the published rule of the dance, a sun bearing and a time-to-distance conversion. On five disguised pieces of one ten-minute recording, all 15 answers landed 47 to 119 metres from a feeder standing 230 metres from the hive (average miss: GPT-6.3 Astra 67 m and 66 m in two runs, Claude Opus 5.6 83 m in one). Pointing at the hive itself would miss by 230 m. On ten pieces from another day, where the shaking lasts much longer, Astra's average shaking time was typically 14% from the scientists' own, but off by 42 to 51% on three. Shown a stretch with no marked dance, both models answered "unknown". Both tests pass the rules set beforehand. **Two main limits.** It is one hive, one feeder, one recording. And the feeder pieces alone do not show that distance was read: a fixed guess of 0.60 seconds, with the models' own bearings, would have missed by only 53 to 55 m. The evidence that the models time dances comes from the second test, one run of one model. All pins fell short and to the same side.

## 2. The question

A dancing bee gives direction by the angle of her shaking run and distance by how long she shakes. Timing is harder than direction: at 230 m a run lasts about 0.6 seconds, and an error of 0.1 seconds moves the pin 70 metres.

## 3. Earlier work

- Galopin, Richard and Touya 2024 (AGILE: GIScience Series, doi.org/10.5194/agile-giss-5-24-2024; read in full): our videos, hand-read. Their database code turns time into distance at 390 m per second.
- Kohl and Rutschmann 2021 (PeerJ, doi.org/10.7717/peerj.11187; main text read in full, supplements not opened): feeders from 0.1 to 1.7 km. Below about 1 km, time = 0.2917 s + 1.4282 s per km. Same species, a central European subspecies; the subspecies in our videos is not stated in what we read. At 100 m, dances averaged 0.41 s with a spread of 0.10 s, about 70 m of distance.
- Carr-Markell and others, correction 2021 (PLOS ONE, doi.org/10.1371/journal.pone.0259603; read in full): distance = 809.4 x time - 206.5, for other bees.
- Riley and others 2005, as cited by Galopin: recruited bees flew 206 ± 53 m for a source at 200 m.
- Wario and others 2017 (PLOS ONE, doi.org/10.1371/journal.pone.0188626) built software that decodes dances automatically. We do not claim to beat it. We ran no new literature search on AI and dance distance, so we make no claim to be first.

## 4. Material

The 21 June 2022 feeder video and seven 28 June 2022 videos (zenodo.org/records/10590029, CC BY 4.0), 60 frames a second. Feeder: 230 m from the hive, bearing 90 degrees **read off the paper's Figure 12**. Pieces are a circle from the middle of the frame, about two minutes long: almost all of the feeder video in five pieces, and the eleven 28 June pieces already cut for the earlier direction test.

**Could this test work at all?** We checked before any AI run. The database holds two end times for each feeder-day run. The final ones average 0.64 s, which gives 244 m by Kohl and Rutschmann, 250 m by the authors' factor and 312 m by Carr-Markell. The first ones average 0.76 s and give 298 to 412 m. Measured against the flicker in the footage, the final marks sit closer to where shaking stops (0.07 s from it, against 0.17 s for the first), so we used those. Turned into pins by our own method, the scientists' readings of the same five pieces miss by 34 m on average (90 m with the first marks; 35 and 86 m when runs are matched to the exact edges of our cuts). The authors knew where the feeder was, and we do not know why they revised the times.

## 5. Method

GPT-6.3 Astra (Codex CLI 0.179.0) and Claude Opus 5.6 (Claude Code 2.1.358), both at "high" effort, web search off, 575 seconds at most. Each run was a new conversation in a folder holding only the video. Models wrote their own code.

**Disguise.** Every feeder piece was turned by a secret angle, two of five were mirrored, and each got a random sun bearing. Each also got its own conversion: 700 m per second times a secret factor between 0.45 and 2.2. So the right answer differed for every piece, and nobody could copy it from the study. It is a weaker shield for distance than for direction: answering a plain "230 m" everywhere, with the models' own bearings, would still have averaged 122 to 125 m. Scoring undoes the disguise.

**Prompt** (`prompts/prompt.txt`): the rule for direction and distance, this piece's sun and conversion, a bee's size, the flicker rate, a warning that smoothing stretches short runs, and that some recordings hold no dance. It says runs last "from about a third of a second to several seconds". It was tried on two 28 June pieces that are not scored; one sentence on memory use was added later (section 8).

**Locked rules** (`raw/RULES.md`). Main test: in both Astra runs, average miss at most 150 m and at least 4 of 5 pins nearer the feeder than the hive is. Second check: on ten 28 June pieces, rank correlation of at least 0.6 with the hand-read median and a typical miss of at most 25%. The claim needs both.

## 6. Controls

- **Simple guesses:** right distance in a random direction misses by 293 m on average; right direction with a random distance (100 to 1,700 m) by 681 m; the hive by 230 m.
- **No video, rules only** (three runs): all answered "unknown". Each also filled in an arbitrary number, as the format asked. Our scorer treats "unknown" as no pin; the locked rules did not foresee an "unknown" with a number. Taken as pins, they miss by 443, 637 and 1,909 m.
- **No dance marked:** Astra twice and Opus once answered "unknown". In the direction-only pilot, with a different prompt, both gave a direction for this same stretch.
- **Leaks:** Opus ran in a sandbox that blocks the project folder. Codex could not, so its full logs were searched for project paths, the study's name and web use. None was found; the search was shown to catch a planted example. One Opus run listed running processes filtered to its own script.

## 7. Results

Every feeder answer, with the disguise undone. The truth is 90 degrees and 230 m.

| Piece | Astra 1 | Astra 2 | Opus 1 |
|---|---|---|---|
| oak | 77°, 193 m, **60 m** | 78°, 145 m, **93 m** | 76°, 172 m, **76 m** |
| elm | 76°, 206 m, **58 m** | 77°, 206 m, **55 m** | 79°, 146 m, **91 m** |
| fir | 74°, 165 m, **84 m** | 75°, 172 m, **77 m** | 70°, 127 m, **119 m** |
| ash | 75°, 180 m, **73 m** | 75°, 228 m, **60 m** | 76°, 171 m, **77 m** |
| yew | 80°, 184 m, **59 m** | 79°, 210 m, **47 m** | 82°, 184 m, **54 m** |
| **Average miss** | **67 m** | **66 m** | **83 m** |

Each cell: bearing, distance, **miss**. The 95% ranges, resampling the five pieces, are 59 to 77, 53 to 81 and 66 to 102 m. They describe this one recording only.

![Pins](figures/pins.png)

- Every pin fell short: the models timed runs at 0.52 to 0.56 s on average against the scientists' 0.62 s for the same pieces. Pins were 8 to 20 degrees off, always to the north. Averaging all 15 pins still misses by 69 m, so most of the error is shared, not random. We cannot say whether it comes from the models, these bees, the sun angle, or the feeder's bearing as we read it off the figure. If the true bearing were 85 degrees the average miss would be 61 m; at 95 degrees, 85 m.
- Only 5 of 15 stated ranges contained the true distance.
- With the authors' own conversion the averages would be 55, 55 and 58 m.

**Second check (Astra, one run).**

| Piece | Astra, s | Hand median, s | Off by | Bearing miss |
|---|---|---|---|---|
| fa | 3.93 | 4.12 | -4% | 7° |
| bi | 4.96 | 4.98 | -1% | 12° |
| du | 2.39 | 2.59 | -8% | 3° |
| cu | 5.11 | 4.45 | +15% | 16° |
| ho | 1.48 | 1.75 | -15% | 2° |
| fo | 4.72 | 4.41 | +7% | 0.5° |
| ha | 4.98 | 3.43 | +45% | 7° |
| he | 1.30 | 2.24 | -42% | 5° |
| de | 4.13 | 4.77 | -13% | 2° |
| ba | 1.21 | 2.48 | -51% | 1° |

Rank correlation 0.75 (about 1 in 100 by chance, one-sided, treating the ten pieces as independent; averaged by recording, seven points give 0.64 and about 1 in 14), typical miss 14%. Against the hand-read mean instead: 0.71 and 23%. **The 25% limit was too easy:** always saying the overall median would typically miss by 23%. The correlation carries this check. The three large misses may come from stretches mixing dances for near and far food, where the model picks one group; we did not verify that. The comparison is with all hand-read runs in the piece, not the same runs, so it mixes timing with which dances were picked. It shows shaking times being told apart, not places being found: nobody knows where that food was, and most of these times lie beyond the 1 km where the conversion holds.

## 8. What failed, and what we changed

- **The computer ran out of memory at about 12:50 and restarted.** Two Opus runs were lost and repeated. Two earlier runs whose code each held nearly 10 GB are the suspected cause. Afterwards one sentence asking for low memory use was added to the prompt, and a watch stopped any run above 4 GB (none was stopped). Four of the 15 feeder answers (Astra 1 and Opus 1 on oak, Opus 1 on elm and fir) used the old prompt, kept in `prompts/`.
- The order of runs was changed for speed after the first two, and after the restart they ran one, then two, at a time. The later runner could have given a run slightly less than the locked 480 seconds; no run was cut off by its limit. A script name that clashed with a Python module was changed after the last.
- Our own check script later used 69 GB of memory because it kept every video frame, and was stopped by hand. It was rewritten to hold one frame at a time.
- An independent reading of this bundle by a fresh GPT-6.3 Astra session (the same model as one test-taker) reproduced every headline number and led to the fixed-guess comparison above and several softer sentences.
- The hand-read positions for the feeder video are on a different pixel scale (1920 by 1080); caught before use.

## 9. Limits

- **One hive, one feeder, one ten-minute recording.** Fifteen answers are not fifteen independent tests. The disguise changes the numbers, not the bees.
- On feeder pieces the true shaking time is always about 0.6 s. A machine that always said 0.60 s would do better there than the models did. Only the second check speaks against that, and Opus never took it. Our main pass rule should have included this comparison.
- The ten pieces were chosen because hand-read directions agreed. One comes from the same video as a tuning piece (a different stretch), another from the other tuning video.
- **Strongest objection:** the models were given the rule, the conversion, the flicker rate and the sun. What they did is find and time the dances. Purpose-built software exists for that.
- The conversion was measured on other bees in other country. The choice of conversion alone moves the hand-read distance between about 240 and 340 m, counting Kohl and Rutschmann's refit of von Frisch and Jander's 1957 data.

## 10. Ethics and rights

No people appear. Footage CC BY 4.0, credited. Aerial photo: IGN BD ORTHO, Licence Ouverte 2.0. It would be courteous to write to Sylvain Galopin before publishing.

## 11. How AI was used

Claude Opus 5.6, directed by Mo, did the design, code, running, scoring and writing. One test-taker is that same model; it scored worse than the other. The test sessions were fresh and were not told of each other or the purpose. No person has yet checked the cuts, the key or this text.

## 12. Files

`python3 code/rebuild.py` rebuilds `results.csv` and every score from `raw/`. `code/score.py` is the locked original; `rebuild.py` is the same scoring, reading the hand times from a file. The full session logs are not in the bundle. `code/clip_pins.py`, `code/clip_pins2.py`, `code/extras.py`, `code/review_numbers.py`, `code/review_endmarks.py` and `code/feasibility.py` need the videos and database from Zenodo.

**Next step: confirm,** with several hives and several feeder distances unknown to whoever runs the test.
