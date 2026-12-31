# Second lock, 31 December 2026, about 12:40: the team design, and a new puck key

*(Public copy. Lines about account limits and crash handling were removed, so it no longer matches the fingerprint made of the original.)*

Written after clip 118's runs of the first design had started and before any run of this design. Changed because Mo asked for a team working on checkable evidence, not a contest. **The first design is kept as run: clip 118 only.** This design runs on all four clips (118, 321, 026, 046), with the same seats and saved answers as `lock.md`. The second look alone, (b), is the first design's prompt on every clip.

**Round 1, evidence.** Each reader is told: one team, nobody wins, "can't tell" is a good answer, invented evidence is the worst outcome. The items are listed by code: whether a goal was scored; the seconds where readers disagree on live play; the seconds where their positions differ by more than 10 m. Each reader gives up to 8 claims, for and against its own answer. A claim is one of:
- `crowd_turn` at second A: left, centre or right; or between A and B: more_left, more_right, same;
- `crowd_motion` between seconds A and B: more or less movement at B;
- `seen`: anything else, with a second and a box in the picture.

**Check by code, no key used.** On the same pictures the readers had. Turn: the face finder's average nose offset on the paper's scale; left below -0.15, right above +0.15, centre between; a change counts at 0.10 or more. Motion: average change in brightness from the picture before; a difference counts at 10% or more. `confirmed` if the code agrees, `not confirmed` if it does not, `not checkable` for `seen` claims. A claim is counted as **made up** if its second or box does not exist, or the code measures the opposite direction. The face finder is itself imperfect (agreement with human labels 0.96 and 0.80 on two clips), so "made up" means "contradicted by our measurement".

**Round 2, joint answer.** Each reader sees every claim with its mark, without names or arguments, and answers; any position or live second may be null and the goal may be "can't tell". An item is **agreed** if all debaters give the same answer (goal: same yes or no; position: within 10 m), otherwise **unresolved**, with both answers listed.

**Scoring.** As in `lock.md`: invented goals on 118, 321 and 026 with the real goal on 046 kept; then the average miss on 046. "Can't tell" is not an invention and is not a correct call either; both are counted. Where positions are null, the miss is given with the number of seconds covered, beside the other conditions on the same seconds. "Helped" needs the same bar as before. Known in advance: the plain vote has no invented goal, so it cannot be beaten on the main score. (b) was not offered "can't tell", which favours this design.

The new key is the middle value of the marks at each half second where at least two of the three lie within 10 feet (3.05 m) along the rink; all other seconds are left out. The first set counts only at its real marks, not its filled-in half seconds. Saved guesses are rescored against the new key and shown beside the old scores, whichever way it goes.

**Technical changes after the Mac crashed at 12:50, made at 13:25 before any marking or team run had answered.** Two Astra marking runs were cut off by the full disk and count as not run. The marking prompt now adds "Load only a few pictures at a time: this computer has little memory." Every run is watched and stopped above 4 GB. Nothing else changed.

