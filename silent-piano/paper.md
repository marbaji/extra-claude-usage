# Sound off: naming the piece from a pianist's hands in a 1937 film

*Pilot, 30 and 31 December 2026. Not preregistered. Nothing here has been published or peer reviewed.*

## 1. Summary

We asked whether an AI can tell what a pianist on film is playing with the sound off. A published note reader, trained only on modern overhead video, was adapted on about two and a half minutes of modern piano footage, seen from three cameras, and then frozen. It had never been shown a film. On nine silent shots of Ignacy Paderewski's hands in *Moonlight Sonata* (1937), matched against 1,276 recordings by other pianists, the right piece came first on 7 of 9 shots (4 of 9 if the library holds only an arranged version of the Liszt). Single notes were poor: 38% of those it named were in the soundtrack at that moment, against 13% by chance. On the other film pianist whose piece was in the library, Rubinstein, the same reader failed (352nd). Two of our six pre-set checks on known pianists failed, and our own rule said not to go on to films unless all six passed. We went on, so every film result here is exploratory. In a second test, a general AI model (gpt-6.3-astra) given only the silent keyboard strip, with no note reader and no library, named the right piece on 9 of 14 clips: 4 of 4 modern pianists filmed over the shoulder, 5 of 9 of Paderewski's shots, 0 of 1 of Rubinstein's. Run later on the same clips, Claude Opus 5.6 named 9 of 14 and Claude Fable 5.2 named 8. The main limit: one film, one pianist and two famous pieces, both of which were in the library.

## 2. The question

Reading notes from silent piano video works when the camera is modern, sharp and directly overhead. Films are none of these: the camera sits at a shoulder, hands hide keys, the print is soft, shots are cut. Two answers were plausible at the start: that film angles destroy the reading, or that enough survives to recognise the music. We first measured what the angle costs on pianists whose notes are known, then went to film.

## 3. Earlier work, and what is new

- **Audeo** (Su, Liu, Shlizerman, NeurIPS 2020; we read the abstract, related work, data and evaluation sections) recreated music from silent overhead video, and the app SoundHound named the source of 20-second pieces 74% of the time overall, 86% on the easiest set. So naming a piece from silent hands is not new. Their videos were modern, overhead and by the same pianist as the training videos.
- **V2N** (Kim et al., 2026; repository page read, paper searched for camera limits) and **KeyWise** (Chatzigiannis et al., arXiv 2611.04476; results and method sections read) report about 95% note scores on overhead video of a piano they trained on. KeyWise falls to 6.5 to 15.3% on another data set without adaptation. V2N names unseen camera angles as an open problem.
- **PianoLite** (Liu, Chen, Grüner, Koepke, Technical University of Munich, 2026; repository and project page read, no paper found) is the reader we used.
- **SKY-Piano** (Bae et al., ISMIR 2026; repository page read, paper searched for its video and camera passages) filmed pianists from four sides with every key recorded.

- **A general model naming pieces from silent hands was tried before us.** A task proposed to the benchmark "Vision's Last Exam" (github.com/vision-last-exam, proposal 653, opened 30 December 2026 at 14:26 Eastern, closed) had one of the models we used, GPT-6.3 Astra, name two piano works from silent video of people miming on a desk and a blanket: 1 of 2 on 15-second clips, 2 of 2 on clips over a minute. The titles were not independently established, and the reviewers turned the task down. The same benchmark has had general models transcribe silent piano video since 23 December 2026. We found this on 31 December, after our runs.

What we did not find, in five web searches and that repository on 30 and 31 December 2026: this done on archive film, at a film camera's angle, by a reader never trained on film. That is a report of what we searched, not a claim to be first.

**Whose work is whose.** The reader and its training are the Munich group's. The multi-angle footage and its notes are the SKY-Piano team's. Ours are the adaptation, the keyboard mapping on film, the matcher, the tests and the controls.

## 4. Material

| Material | Use | Licence or status | Left out, and why |
|---|---|---|---|
| SKY-Piano public samples: six performances, five pianists, four cameras | two to adapt the reader, four held out | CC BY-NC-ND 4.0 | low-right camera: no key surface visible |
| *Moonlight Sonata* (1937), Paderewski | main film test: all nine hand shots of 5 s or more, 209 s | British film; no source found says it is public domain; treated as in copyright | none |
| *Carnegie Hall* (1947), Rubinstein | first film test, five shots | copyright registered 1947; renewal not checked | none of the hand shots over 5 s |
| *Detour* (1945) | first film test, two shots | US copyright not renewed, per Wikimedia Commons | |
| *Concert Magic* (1948), Jakob Gimpel | second pianist, three shots | marked public domain at the Internet Archive | two mazurka shots: hands and glare hide so many keys the octave cannot be counted |
| MAESTRO v3 | library of 1,276 recordings, 198 hours, about 856 different titles | CC BY-NC-SA 4.0 | none |

Watched and not used: *Boogie Woogie Dream* (two pianos at once), two 1946 Iturbi films (keys hidden or too small), a 1940s home movie (a private child, moving camera, no checkable answer), Saint-Saëns in 1914 or 1915 (keys not visible).

**How a piece enters the library.** We took MAESTRO whole and added nothing. A piece that is not in it cannot be named. Both of Paderewski's pieces happen to be in it twice. None of Gimpel's or Iturbi's is, so naming could not be tested on them.

## 5. Method

1. **Flattening.** For each camera, the keyboard is mapped to a flat 800 by 144 grey strip from marks on the picture (key edges, black-key tips), refined by matching an ideal keyboard. No notes are used. The reader sees only this strip.
2. **Reader.** PianoLite transcription weights (`pianolite_transcription_pianovid_r`), adapted for 434 training steps of 8 one-second clips on the first four fifths of two performances from three cameras, with small random shifts, blur and hidden patches. A note starts at a local peak of the onset signal above 0.6. Then frozen: "untaught" below means this version, never shown a film.
   *Held-out performances.* Bach (Petzold), Schubert and Mozart are by pianists the reader never saw. The Chopin prelude is by the same pianist as one of the two training performances, so it is a new piece but not a new pianist. Without it the three camera scores are 82.0, 81.4 and 78.0.
3. **Answer key for the held-out performances.** The keys come from the piano's own record. One time offset per performance is chosen to fit the overhead reading to the key, because camera and piano clocks were cut separately; a single fixed offset for all gives 83.1, 83.2 and 79.3. Its public version rounds start times to an eighth of a second, so exact times were taken from the audio (Transkun 2.0.1), limited to 0.11 s from the record.
4. **Score.** A note is right if the key is exact and the start is within 0.10 s, one to one. The score is F1. The simple guess is handed the true rhythm and picks keys at random from that piece's own mix.
5. **Film line-up.** The reading of a shot is scored against the film's own sound under that shot, allowing one constant slip of up to 0.5 s, and against 200 decoy excerpts with the same freedom, about half from elsewhere in the same film's music and half from the six modern pieces. A match means beating at least 99% of decoys. The modern pieces are easy decoys, so after review we repeated it with same-film decoys of similar note count.
6. **Naming.** The reading is matched to every library recording by stretchable-time alignment of note patterns. No film sound is used. The matcher was built once, tried on Rubinstein, and locked before any Paderewski reading met the library. Rubinstein is playing Chopin's Polonaise op. 53, which is also Paderewski's Chopin piece, so only the Liszt was new to the matcher. Pooling averages the match cost over the shots of one piece, which uses our knowledge of which shots belong together. The answer key is the film's own sound put through the same matcher.
7. **General models.** First, one run each of gpt-6.3-astra and claude-opus-5-6 at maximum effort, and gemini-4-carbon-high, on three strips: 5 s of Mozart with known notes, 2.5 s with nothing pressed, and Paderewski shot 6. Then, locked separately, 16 single-clip runs of gpt-6.3-astra on 31 December 2026: fourteen real clips of 13 to 30 s (the four held-out performances, all nine Paderewski shots, and Rubinstein's third shot, chosen because the specialist read it best) and two mirrored ones, in shuffled order, each in its own folder. Models got the strip as video, as numbers and as picture sheets, could write and run Python, had web search off, were not told who was playing or where the clip came from, and could answer "cannot tell". A first Google run was cut off by a usage limit before answering and was rerun unchanged. Google's model was not given the 16-clip test. Claude Opus 5.6 and Claude Fable 5.2 took it once each on 31 December and 1 January, under a lock written first, with the same prompt and the same clips (rebuilt after a restart; all 16 match the locked fingerprints). Two differences: Astra had the picture sheets attached to its message and Claude opened the same files itself, and Claude ran in a stricter sandbox with a 4 GB memory limit. Five Claude runs were cut off before answering and were repeated unchanged.

Computer: Apple M1 Max. PyTorch 2.16 (MPS); Transkun under PyTorch 2.6. Code in `code/`, prompts in `prompts/`.

## 6. Controls

- **Nothing to find.** Stretches of 1.5 s or more with no new note. The reader failed this at both shoulder views (section 7).
- **Mirror.** Flipped clips must give flipped notes. They did, though less accurately; scored against the original notes they were, taken together, below the simple guess (Mozart alone was above it at the shoulder views). The reader is not reciting music it knows.
- **Wrong soundtrack.** Teaching the reader on film shots with the sound moved by 7 s carried nothing over: 0 of 10 later shots matched. It is a weak control, because a reader taught nonsense goes nearly silent.
- **Moved keys.** The same readings moved by 1 to 6 keys should not name the piece.
- **"It recognised the film."** The reader's input has no face, title or sound, and it was never trained on film.
- **Leak check for the general models.** Claude and Google's model ran in a sandbox shown to block the project folder. Astra's own sandbox allows reading elsewhere, so all 16 logs were searched instead: no reads outside the clip's folder, no network use, no mention of the film, the pianists or the data set. One log contained sound; it was the model's own note list turned into audio. The logs, with folder names and blocks of encoded sound removed, are in `raw/models/logs/` (not included here); a search of them cannot prove nothing was read. Other clips and earlier answers were on the same disk, so this rests on the logs, not on a barrier.

## 7. Results

`python3 code/rebuild.py` prints most numbers below from raw note lists and match costs. The mirror, film-cut, resting-hands, 58 of 58, moved-key, haystack, second-method and stricter-decoy figures are copied from saved outputs and marked as copied. Rubinstein's 352nd place is in `raw/naming_control.json`; the Mozart note counts come from the answers in `raw/models/` (not included).

**Known pianists: the six checks set in advance**

| Check | Needed | Got | |
|---|---|---|---|
| overhead | score 80 | 83.2 | pass |
| shoulder views | 50 each and 30 above the guess | 83.3 and 79.3, guess 13 | pass; the low-right camera cannot be read |
| shoulder views treated like film | 40 | 79.8 | pass |
| pick own notes out of 20 | 90% | 100% | pass |
| mirrored clips | lose at most 10 points | lost 17.5, 6.7, 12.1 | **fail** |
| hands resting | at most 1 invented note per 10 s | 0.7, 4.5, 3.8 | **fail** |

**Known pianists, in detail** (four held-out performances, 2,351 notes)

| Camera | Score | Found | Invented | Simple guess |
|---|---|---|---|---|
| overhead | 83.2 | 1,855 of 2,351 (78.9%) | 12.1% | 13 |
| over left shoulder | 83.3 | 1,900 of 2,351 (80.8%) | 14.1% | 13 |
| over right shoulder | 79.3 | 1,761 of 2,351 (74.9%) | 15.7% | 13 |
| shoulder views at 24 pictures a second, cut every 4 s | 79.8 | 1,805 of 2,351 (76.8%) | 16.8% | 13 |

Resampling whole performances gives ranges of roughly 70 to 94; four performances are too few for a real range. The fastest piece scored lowest (66 to 73). At each camera, 58 of 58 five-second excerpts were matched to their own notes among 20 candidates.

**Two of our six locked checks failed.** With hands still, the reader invented 0.7 notes per 10 s overhead but 4.5 and 3.8 at the shoulder views, against a limit of 1. Flipped clips lost 17.5, 6.7 and 12.1 points against a limit of 10. Our own rule said to stop there. We went on to the films anyway, so everything on film is exploratory. The locked main measure for naming was the reader taught on the Chopin shots, with seven shots pooled into one answer; it passed. The 7 of 9 is from the untaught reader, shot by shot, which the rule listed only as an extra.

**Film shots against their own sound**

| Film | Reader | Shots beating 99% of decoys | Same, stricter decoys | Named notes in the sound | By chance |
|---|---|---|---|---|---|
| Rubinstein | untaught | 4 of 5 | 4 of 5 | 160 of 841 (19%) | 9% |
| Rubinstein | taught on two other shots | 3 of 3 | not run | 157 of 267 (59%) | not run |
| *Detour* | untaught | 0 of 2 | 0 of 2 | 30 of 357 (8%) | 8% |
| *Detour* | taught on Rubinstein and the other *Detour* shot | 1 of 2 | not run | 5 of 18 | not run |
| Paderewski | untaught | **9 of 9** | **9 of 9** | 973 of 2,563 (38%) | 13% |
| Paderewski | taught on his two Chopin shots | 7 of 7 | not run | 514 of 905 (57%) | not run |
| Gimpel | untaught | 2 of 3 | 2 of 3 | 231 of 1,015 (23%) | 8% |

The note shares are counted after choosing the best slip of up to 0.5 s; "by chance" gives the same reading, shifted in time, the same choice. The one *Detour* pass rests on 4 right notes out of 12 named, against 33 places in the film to draw decoys from. For Gimpel the count is the same under stricter decoys but the shots differ: shot 2 drops to 98.5% and shot 3 rises to 99.5%. We do not believe the *Detour* pass, and it shows that a nearly silent reader can pass the 99% rule.

**Naming the piece among 1,276 recordings, sound off**

| Reader | Single shots, right piece first | Pooled |
|---|---|---|
| untaught | 7 of 9 (ranks 1, 1, 8, 13, 1, 1, 1, 1, 1) | Chopin's Polonaise op. 53 first; Liszt's Hungarian Rhapsody No. 2 first |
| taught on Chopin, tested on Liszt | 6 of 7 (ranks 1, 7, 1, 1, 1, 1, 1) | Liszt first |

![Ranks](figures/naming.png)

The Liszt is in the library twice: the standard version and Horowitz's arrangement of it. With only the standard one the score stays 7 of 9; with only the arrangement it falls to **4 of 9** (ranks 1, 1, 11, 19, 1, 1, 74, 35, 4). Two of the wins, shots 7 and 9, are narrow (match cost 0.567 against 0.576 for the best wrong piece, and 0.554 against 0.575). On the piece that was new to the matcher, the Liszt, the count is 5 of 7. With all nine shots averaged and no grouping by piece, the two pieces still fill the first four places.

Treating the nine shots as independent would give a 95% range of 45 to 94%. They are not independent. At the level that matters, films and pianists, the sample is one.

*Control.* With keys moved, the right piece came first in 0 of 12 versions of the taught Liszt reading, and in 1 of 12 versions of the untaught Chopin reading (two keys down). That one is a failure of the control: rhythm and shape carry part of the answer. The taught Liszt reading moved up five keys still ranked 2nd. For single untaught shots, run after review, the right piece came first in 8 of 108 moved versions, against 7 of 9 unmoved. That is far above luck (about 0.2 of 108), and it happened on five of the seven winning shots, three times on shot 8. So the single-shot control is weak too: some of what the matcher recognises is rhythm and hand shape, not only which keys.

*Second route.* A cruder matcher that shares no code and ignores tempo put both pieces first when pooled, but only 3 of 9 single shots. So the pooled result also holds with a second matcher, on the same readings and library; the 7 of 9 depends on the first.

*Rubinstein.* The untaught reader did not name his piece (352nd). Taught on other shots of the same piece, it did.

**Hidden in a haystack.** With the film's own sound added to the library, the hands should find that recording and the right moment within 2 s. Gimpel: 0 of 3 (one chose the right film but ended 2.1 s off). Paderewski: 2 of 9; in five more his film came second to another pianist's recording of the same piece, which our rule counted as a miss.

**General models name the piece, given only the silent strip** (one try each)

| Clips, right piece first | GPT-6.3 Astra | Claude Opus 5.6 | Claude Fable 5.2 |
|---|---|---|---|
| modern pianists, over the shoulder (Petzold, Schubert, Mozart, Chopin) | 4 of 4 | 4 of 4 | 4 of 4 |
| Paderewski, 1937 | 5 of 9 | 5 of 9 | 4 of 9 |
| Rubinstein, 1947 | 0 of 1 | 0 of 1 | 0 of 1 |
| all real clips (locked bar: 8) | **9 of 14** | **9 of 14** | **8 of 14** |
| said "cannot tell" on a real clip | 3 | 0 | 0 |
| mirrored clips not named as the original | 1 of 2 | 2 of 2 | 1 of 2 |
| right when 85% sure or more | 9 of 9 | 9 of 10 | 5 of 5 |

Paderewski shots 3, 7 and 8 and the Rubinstein shot beat all three. Opus passed both mirrored clips by naming other pieces, at 80% and 72%, which is not restraint. The Claude answers are in `raw/models/naming_scored_claude.json`. The rest of this section is about Astra.

All nine answers it gave on real clips at 85% confidence or more were right. We chose that cut-off after seeing the answers, so it is an observation, not a tested claim. Of the five misses, three were "cannot tell" and two were wrong names at 44% and 36%. If clips were independent the 95% range would be 39 to 84%; they are not. Paderewski shot 6 had been named in the first test too, so one clip was seen twice in separate runs, right both times.

*Traps.* The mirrored Liszt clip gave "cannot tell". The mirrored Mozart clip was named, which fails our rule. Its answer begins: "The footage appears mirrored". It undid the mirror. We report it as a failure of the locked rule and think the rule was naive.

*Reading notes.* On 5 s of Mozart (48 notes) Astra had 41 right within 0.10 s, Google's model 40 and Claude 35; all three reached 47 once one constant slip of about 0.1 s was allowed, a correction made after seeing the answers. The specialist reader had 48 with 2 invented. None of the three invented a note in the empty clip. On Paderewski's piece Astra was right; Claude said Liszt's Hungarian Rhapsody No. 6 (72% sure) and Google's model Liszt's *La Campanella*, 98% sure. Both had the composer and not the piece, and the second shows that a model being sure is not evidence.

## 8. What failed, in order

1. The first automatic keyboard fit squeezed the picture onto the black keys only. Replaced by hand marks and a small fit.
2. The published reader without adaptation scored 58 to 63% overhead and as low as 4% at the shoulders. Two causes were ours or the data's: side cameras up to 0.36 s out of step (measured from motion and fixed) and start times rounded to an eighth of a second (fixed from the audio). A camera clock running 0.1% off was corrected with the factor the data's authors document. All of this was settled on the two development pieces.
3. Weights that the authors had adapted to a second piano did worse here, and most brightness changes did not help.
4. In *Detour* our first key count was three white keys off, and in *Carnegie Hall* the first map drifted by up to one key. Both were caught by eye and fixed from the picture before any reading.
5. *Detour* did not match its sound untaught, and taught it passed on one shot of two on the strength of four notes, short of the two we required. Sources say the close-up hands belong to the composer who recorded the music, so the likely fault is the reader, not the actor. We cannot say what those hands play, which was the question this project began with.
6. The haystack test was badly designed for Paderewski, as described above.
7. On the mirrored Mozart, Astra and Fable both saw the trap for what it was; the trap was too simple.
8. We first believed naming a piece from silent hands was new. Reading Audeo showed it was not.

## 9. Limits

- One film with one pianist carries the headline. Rubinstein and Gimpel are weaker, and the low cameras did worst, though we did not test camera height on its own.
- Both pieces are famous, long and in the library twice. A rare piece would not be named.
- The general models were tested once per clip, three models from two makers. What they were trained on is unknown, so they may have seen similar footage; the strips were made for this test. Each was tried on one Rubinstein shot and missed. The four modern pieces are among the best known in piano teaching.
- The reader mostly gets single notes wrong on film. It recognises music; it does not transcribe it.
- The film's sound was transcribed by software, which makes its own mistakes.
- **The strongest objection:** the first film we tried after Rubinstein happened to have an unusually good camera position, and we report its result as the headline. True: the Paderewski shots were chosen because all the keys were in view. The rule for including shots was fixed before reading, and no shot was dropped, but a film without such a view would have failed. *Detour* did.
- All six adaptation and test performances share one piano, room and camera set-up.

## 10. Ethics and rights

The pianists on film are public figures shown performing. The SKY-Piano participants are anonymous, with faces masked by the authors; no frame of them is in this bundle, and their licence forbids sharing altered versions, so the authors should be asked before any picture of that footage is shown. Five answer keys are note lists derived from that data set; they sit apart in `ask-first/` and must not be released without the authors' yes. The reader's weights, SKY-Piano and MAESTRO are for non-commercial use. The clip uses a short annotated excerpt of a 1937 film that is probably still in copyright.

## 11. How AI was used

Claude (Opus 5.6) did most of the design, code, running and writing, directed by Mohannad Arbaji, who set the question, the bar and the demand for controls. A second Claude session reviewed the plan and results in Mo's place overnight. An independent AI reviewer worked from this bundle, reproduced the arithmetic and found fourteen problems, then rechecked the corrections and found several more; we have corrected or disclosed each one. (One of its first commands also listed file names from the project folder; it reports opening none.) No person has yet checked the keyboard maps, the numbers or this text. The models that took the tests ran as fresh sessions with no access to the design. One of them, Claude Opus 5.6, is the same model that designed the test; its scores stand beside the others' in section 7. It got the film piece wrong in the first test and named 9 of 14 clips in the second.

## 12. Files

`results.csv`, `numbers.md`, `raw/` (note lists, match costs, line-up records, model answers and logs, and the rules as written before each test, and checksums with file times; these are our own records and prove nothing to outsiders), `ask-first/` (five note lists from SKY-Piano, not for release), `code/rebuild.py` (rebuilds most numbers and both charts; copied figures are marked), `code/experiment/` (the scripts as run, with folder names removed), `prompts/`, `figures/`. The films, SKY-Piano, MAESTRO and the reader's weights are not included; the README says where to get them.

**Next step: confirm.** Freeze this reader and matcher, register the plan publicly, and test at least ten filmed pianists nobody here has looked at, chosen by a written rule about camera position, with pieces checked beforehand to be in the library.
