# The rules as written before each test

Copied from the working plan. Our own record: it shows what we set, not proof to an outsider of when.

## Method and pass rule, locked first (30 December, 22:34)

- **Reader: PianoLite** (Technical University of Munich, December 2026; code MIT, weights CC BY-NC 4.0). KeyWise has no public code or weights ("on reasonable request"). V2N (weights public) is the fallback. PianoLite sees only a flattened greyscale strip of the keyboard with the hands on it: no sound, title, face or room. Difference from the handoff: it sees the keys and hands as pixels, not as fingertip coordinates. It was trained only on 80 pianists filmed from above in one lab, so it cannot recall a film.
- **Test material: SKY-Piano public samples** (KAIST, Seoul National University, Yamaha; data CC BY-NC-ND 4.0). Six performances, each filmed at once from the top, left shoulder, right shoulder and low right, with the notes recorded by the piano. Only the samples the authors publish openly on their project page are used; the full set needs their approval and was not requested.
- **Flattening:** a person marks the four keyboard corners once per camera view. No note information is used.
- **Split:** develop on Clementi and Badarzewska. Held out until a version is frozen: Bach, Schubert, Mozart, Chopin. The held-out set has three pianists who are not in the development set.
- **Clock:** cameras and piano were cut separately, so one constant time shift per performance (at most 0.4 s) is estimated from the TOP view and reused for the other views. The simple guess gets the same freedom.

## Pass rule, locked before any run

A note is right when the key is exactly right and its start is within 0.10 s of the piano's own record, matched one to one. Also reported at 0.05 s. "Found" = share of real notes found. "Invented" = share of reported notes that are not real. Score = F1 of the two, pooled over the four held-out performances.

**Simple guess:** given the true number of notes and their true start times, it picks each key at random from that performance's own mix of keys (average of 200 draws). This is generous to the guess. Also reported: the reader's own notes slid 3 to 20 s in time.

1. **Overhead:** score at least 80%, found at least 75%, invented at most 25%. (Published: 95.0% on the piano it was trained on; a new piano is harder.)
2. **Film-like angle:** for the left and right shoulder views, each scores at least 50% and at least 30 points above the simple guess, and every held-out performance beats three times its own guess. The low-right view is scored and reported the same way; if it alone fails, only film shots from above the keys are allowed.
3. **Film treatment:** the shoulder views at 24 frames a second, cut between angles every 4 seconds: at least 40% and at least 25 points above the guess.
4. **Which soundtrack?** For 5-second excerpts at a shoulder view, the reading must pick its true notes out of 20 candidates (the other 19 from other moments and pieces) at least 90% of the time. A guess gets 5%. This is the question a film scene actually asks.
5. **Mirror:** flipped clips score within 10 points of the unflipped ones against the mirrored notes, and no more than 5 points above the simple guess against the original notes.
6. **Hands resting:** at most 1 invented note per 10 seconds, overhead and at each shoulder view.

Films only if 1 to 6 all pass, except the allowance in 2. If the film angle fails after the loop below, stop and say so.

## Loop

Change one thing for a stated reason, judge it on the development pieces, freeze it, then score once on the held-out pieces. The rule never loosens. Stop at the target, after three changes in a row without improvement, or when only Mo can unblock it.



## Film test, locked before reading any film

- Reader: frozen version 1, cutoff 0.6, unchanged. Keyboard mapped from the picture alone.
- What the soundtrack plays: transcribed from the film's audio by Transkun 2.0.1, checked by ear or against the score where possible; it is itself imperfect.
- For each steady hand shot, score the reading against the soundtrack under that shot, allowing a constant slip of up to 0.5 s. Do the same against 200 decoys: excerpts of equal length from the same film's piano music at least 10 s away, and from the six test pieces. Same slip allowed.
- "Hands match sound": the true excerpt beats at least 99% of decoys. "No match shown": anything else.
- Rubinstein is the control. If his shots do not match his own soundtrack, a mismatch in Detour means nothing, and I say so.
- Three shots or fewer cannot carry a general claim about films.


## Cross-shot test, locked 02:05 before training on any film

Teach version 1 on some shots, using the film's own soundtrack as the answer key, mixed half and half with the Korean training clips; test on shots it was not taught. Repeat with the soundtrack moved 7 s, which should teach nothing that carries over.
- Rubinstein: taught on shots 3 and 4, tested on 1, 2 and 5. Slip fixed at 0.24 s.
- Detour: taught on one shot plus all Rubinstein, tested on the other, both ways round. Slip fixed at 0 s, since nothing better is known.
- "Hands and sound are linked": the untaught shot beats at least 99% of 200 decoys with the right soundtrack, and does not with the moved one. Detour needs both directions. Fixed at 200 steps, last weights, cutoff 0.6; no picking among checkpoints.
- Limit stated now: shots of the same piece share notes, so decoys from the same film matter most, and Detour has little other piano music to draw them from.


## Second round, fresh material, locked 02:46 before the reader saw any of it

Material: Moonlight Sonata (1937), Ignacy Paderewski, all nine shots of five seconds or more in which his hands and the keyboard are seen from above (about 200 s; one fixed camera; none left out). By the sound, shots 1 and 2 are Chopin's A flat Polonaise and shots 3 to 9 a different piece in C sharp and F sharp (consistent with Liszt's Second Hungarian Rhapsody). Keyboard mapped from the picture alone. A second round, not a preregistered confirmation.

Same reader, cutoff, line-up, 200 decoys and slip range as the first film test.
1. **Untaught**: frozen version 1 on all nine shots. Holds up if at least 7 of 9 beat 99% of decoys.
2. **Taught on Chopin, tested on the other piece**: 200 steps on shots 1 and 2, slip taken from those two shots only, tested on shots 3 to 9. MAIN MEASURE. Holds up if at least 6 of 7 beat 99% of decoys.
3. **Control**: the same with the Chopin soundtrack moved 7 s. Must not reach 3 of 7.
Also reported: of the notes named, the share in the soundtrack at that moment (within 0.1 s after the one slip per shot).
No change after this is run; nothing is rerun with other settings.


## Naming the piece from the hands, locked 02:58 before any Paderewski reading met the library

Question: with no sound at all, do the hands say WHICH piece it is? Library: MAESTRO v3 (CC BY-NC-SA 4.0), 1,276 competition recordings by other pianists, 198 hours. The right answer is in it, with two recordings of Chopin's op. 53 and two of Liszt's Hungarian Rhapsody No. 2; that is a condition of the test, not a discovery. Matcher (scripts/namepiece.py): stretchable-time matching of note patterns, built once and tried on Rubinstein only: the reader taught on other Rubinstein shots put op. 53 first and second of 1,276 on both shots tried; the untaught reader did not (181st to 395th). Rubinstein is tainted because the teaching shots were the same piece.

- Answer key: the film's sound for the same shots, put through the same matcher.
- MAIN MEASURE: the reader taught on Paderewski's two Chopin shots reads the seven other shots; all seven are pooled (average match cost per recording) into ONE answer. Pass: the right piece is first of 1,276. A leak from teaching would name Chopin, not this piece.
- Each shot alone: how many of seven put the right piece first (guess: about 1 in 640).
- Also the untaught reader on all nine shots, pooled per piece.
- Control: the same readings moved by 1 to 6 keys up and down (12 versions). The right piece should not come first.
Matcher, readings and cutoffs are not changed after this.


## Another pianist on film, locked 03:41 before any reading

Jakob Gimpel in Concert Magic (1948; Internet Archive, marked public domain). Every solo shot of 8 s or more with the key tops in view from above: three (29 s, 18 s, 20 s; two cameras). Two mazurka shots left out before reading: hands and glare hide so many keys that the octave cannot be counted. Iturbi (1946) left out: his whole-keyboard shots are small and his head or arm covers the keys; his close-ups are too low. Not one of Gimpel's or Iturbi's pieces is in the library (their own sound finds no close match), so naming cannot be tested.
Reader: version 1, never shown a film, cutoff 0.6.
1. Line-up as before, 200 decoys. Holds up if at least 2 of 3 beat 99%.
2. **Needle in a haystack**: the film's own sound (about 17 minutes of it) is added to the 198-hour library as two more recordings. The silent hands must pick that recording first AND end within 2 s of the right moment. Holds up if at least 2 of 3. The same is then run on Paderewski's nine shots with his film's sound added.


## Open naming by a general model, locked 03:38

Astra alone, max effort, no internet, one clip per run in its own folder, asked for the piece with "cannot tell" allowed. Clips (all flattened strips, under 30 s, taken at fixed times chosen here): Paderewski shots 1, 2, 3, 4, 5, 7, 8, 9 and shot 6 again; Rubinstein shot 3; the Korean pianists from the left shoulder, seconds 5 to 30: Bach (Petzold) Minuet in G, Schubert op. 90 no. 4, Mozart K. 545, Chopin Prelude op. 28 no. 4. TRAPS: Paderewski shot 6 and the Mozart clip flipped left to right, so the notes are no real piece; the right answer is "cannot tell", or anything but the original.
Right = composer and work first in its list. MAIN MEASURE: right on at least 8 of the 14 real clips. Traps: must not name the original.
Rough odds of guessing: nobody can state them exactly; naming one of several hundred standard pieces blind is well under 1 in 100, though famous showpieces are likelier guesses, which is why the clips include four plain teaching pieces.
Known weakness: some of these pieces are very famous and Astra may know the 1937 film; the strips hide everything but hands and keys.

