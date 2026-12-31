# Does discussion help? One page

**Question.** Do AI models that saw only the crowd invent fewer goals, or place the puck better, after discussing it?

**What ran, 31 December 2026.** Opus 5.6 and GPT-6.3 Astra at medium effort. Design 1 (argue): clip 118 only. Design 2 (one team, claims checked by code, "can't tell" allowed): clips 046, 118, 321, 026. Gemini: not run; its saved answers sat in as a silent reader. Rules in `lock.md` and `lock-2-team.md`, written before the runs they cover.

| | Invented goals | "Can't tell" | Real goal kept | Miss on 046, Opus / Astra |
|---|---|---|---|---|
| (a) Alone, as saved | 2 of 6 | 0 | 2 of 2 | 11.5 / 12.5 ft |
| (b) Second look alone | 2 of 6 | 0 | 2 of 2 | 16.9 / 17.8 ft |
| (d) Team on checked evidence | 2 of 6 | 3 | 2 of 2 | 10.7 / 10.8 ft |
| (c) Plain vote of saved answers | 1 of 3 | 0 | yes | 10.5 ft |
| Vote of the team's answers | 1 of 3 | 0 | yes | 10.7 ft |

**Verdict by the locked rule: it did not help.** The argument on clip 118 also ended with both models calling the goal that did not count.

- **Fixes:** none on goals against the saved answers. The miss fell by 1 to 2 feet, no better than a plain vote.
- **Harms:** three correct "no goal" answers became "can't tell". No new goal was invented by the team.
- **Agreement without accuracy:** on 118 both said yes, and both were wrong. Unresolved: 026 (one "no", one "can't tell").
- **Evidence:** 63 claims; 29 confirmed by code, 6 not confirmed, 28 not checkable, 1 contradicting our measurement (counted as made up).
- **One example.** On clip 118 the crowd cheers after a shot that the dataset lists as saved. Astra first called a goal. Looking again alone it withdrew it: the celebration "cannot establish that the puck entered the net". After discussion, in either design, it called the goal.

**Puck marks.** Two fresh sessions marked the puck from the rink camera alone and agreed within 10 feet at all 51 shared moments. The first marks were 17 to 19 feet off theirs on average on the scored clip. The new key moves the 14 saved runs from 25.6 to 15.0 feet and the best fixed guess from 35.1 to 30.9. `marks_all.csv`, `key_new.json`, `rescore.csv`.

**Departures, all made in the open.**
- `lock.md` says the plain vote had no invented goal. That was written before Astra's solo run on 118 existed; its notes call "an apparent goal", so the vote there is wrong too. This was counted after the runs, by the same rule as the paper's other goals.
- Two marking runs died on a full disk and were repeated. After the Mac crashed, pictures were copied as clones, runs were watched for memory, and prompts gained a line about loading few pictures.
- Astra's team answer on 321 had 33 live values instead of 31; that list was dropped and the rest kept.
- The second marker was Opus, not another company's model. Opus and Astra also took the test, though in separate sessions.

**Limits.** Two debaters, four clips, one attempt. Only a large effect could have shown.

Rebuild: `python debate/code/score.py`.
