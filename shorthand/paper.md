# Can a general AI model read a dead shorthand from a handful of solved lines? A pilot in two systems

**Status: pilot, 30 to 31 December 2026. Not preregistered, not peer reviewed.**

## Summary

We gave general AI models a small set of solved shorthand lines and asked them to read hidden ones. In Thomas Gurney's English shorthand (129 solved lines and a beginner's key), two of three models read 78 to 88% of the content words on hidden pages by the pupil whose lines served as examples, and 57 to 63% of another writer's; the third model read 10% on the one test of that kind it took. In Melin's Swedish shorthand, on the published test lines from Astrid Lindgren's drafts (122 solved lines, no training), GPT-6.3 Astra got 11.5% of the words wrong on the 191 clean test lines from her works other than *The Brothers Lionheart*. The published plain network, trained on 1,224 of her lines, gets 65.2% wrong on the same list; the authors' best system is reported only for both test lists together, at 44.8%. The examples did most of the work but not all: with none, on 40 of those lines, it got 80.5% wrong against 13.2% with them, so it already knew something of the system. Because one of the works is a famous novel, we also cut fresh lines into single words and shuffled them: with no sentence and no book to lean on, Astra got 23.7% wrong and Claude Opus 5.6 got 20.8%. We then pointed the models at 48 marks in a letter by Charles Dickens that his decoders had listed as "impossible" in 2022. Two companies' models propose the same first reading for 30 of them, and a third company's gives the same on 21 of those. **We cannot say those readings are right.** The main methodological finding is a warning: the same two models also agree on 25 of the 48 when they are shown no picture at all, on different words. Agreement between models is not evidence until that control is run.

## 1. The question

Shorthand replaces letters with strokes, drops vowels, and lets one mark stand for several words. Whole archives are unread because nobody alive learned the system. Handwriting recognition normally needs thousands of transcribed lines per hand. The question is whether a general model can do with about a hundred solved lines what a specialist network does with a thousand. The answer was not obvious: the Dickens project's own computer scientists reported that a neural network had helped little and that "it is the human decoders who have been responsible for the breakthroughs so far".

## 2. Earlier work

| Work | What it did | How much we read |
|---|---|---|
| Heil and Nauwerck, "Handwritten Stenography Recognition and the LION Dataset", arXiv 2308.07799 | Made the Lindgren dataset. Plain network: 51.9% of words wrong on one novel, 65.2% on other works, 55.1% together. Best system: 44.8% together | Abstract, data, metrics and results sections |
| Heil, Nauwerck and Hast, "Shorthand Secrets", IRCDL 2021 | First recognition work on Lindgren's drafts; says her 670 notepads were long "considered undecipherable" | Abstract and introduction |
| The Dickens Code (Claire Wood, Hugo Bowles and volunteers), dickenscode.org | Read the pupil's notebooks and most of the 1859 letter by hand, 2021 to 2025 | Solution posts, some only in part, and the transcripts we used |
| Bowles and Wood, "Decoding Dickens: Social Stenography and the 'Tavistock' Letter", in *New Approaches to Shorthand*, De Gruyter 2024, pp. 243 to 273 | Method and partial transcription of the 1859 letter | The transcription, the passages on earlier attempts, the conclusion |
| Assessment of handwriting engines, Springer 2025, doi 10.1007/s42803-025-00100-0 | Compared engines on a dataset of 19,010 lines of a modern German shorthand; best character error 9.29% | The shorthand sections |
| JUrban/gb1 on GitHub (Paul Bernays's logic lectures, Gabelsberger shorthand) | A trained recogniser plus language models that read page images, December 2026; about one word in seven wrong on unseen pages of one notebook | The README's status section |

So AI has read shorthand before, and language models have been used on shorthand images before. **What we found no example of**, in about a dozen web searches on 30 and 31 December 2026, is a general model reading shorthand after being shown only about a hundred solved lines, with no further training, scored on hidden lines in more than one system.

## 3. Material

- **Gurney, pupil's hand.** Notebook pages by Arthur Stone, Dickens's pupil (Free Library of Philadelphia), with the volunteers' line-by-line readings. 129 lines shown as examples; hidden: two pages (34 lines), then ten fresh texts (197 lines, in five sets; the tables show how many each model read, and the rest were not run). One text was left out beforehand because it copies a printed book.
- **Gurney, another hand.** 28 short notes by the painter George Chinnery (Victoria and Albert Museum).
- **Melin.** The LION dataset (Zenodo 8249845, CC BY-NC-ND 4.0). Examples: 122 lines drawn at random from the training list; none shares a run of five words with a line in the first hidden sets. Hidden: 40 lines of *The Brothers Lionheart*; 40 other lines of it cut into single words; and the dataset's complete list of clean lines from other works (191 lines, all scored).
- **Letter from John Forster to Richard Bentley, 22 October 1838, in Dickens's shorthand** (V&A) and **Dickens to the editor of The Times, May 1859** (Morgan Library, MA 107.43), from the images the Dickens Code published for solvers.
- Tried and set aside: an 1861 trial judge's notes. They read well, but he wrote the same evidence out in longhand, so little hangs on it.

## 4. Method

Models: GPT-6.3 Astra (codex-cli 0.179.0), Claude Opus 5.6 and Claude Fable 5.2 (Claude Code 2.1.358), all at the highest effort setting, 30 to 31 December 2026. Gemini 4 Carbon took only the letter to The Times and its controls. Its other planned runs, and all of Gemini 4 Neon's, hit a usage limit or had not finished at the time of writing: "not run", not failures.

Each run was a fresh session in a new temporary folder with the solved lines, the key (Gurney only), the hidden line images and Python with Pillow and numpy. Models could cut, enlarge and compare marks. Claude ran under a system sandbox that blocked the project folder (a test read was refused). Astra ran in its own sandbox and its logs were searched for the project folder, the answer keys and web access; none was found. Sessions did not know of each other or of the design. Prompts are in `prompts/`.

Scoring, fixed before the scored runs. English: words matched in order against the published reading, counting content words; light stemming; gaps in the published reading ignored. The locked scorer wrongly counted six small words (have, there, these, this, those, were) as content; the tables give corrected counts with the first ones beside them, and no conclusion changes. Spelling variants ("judgment") count as wrong. Swedish: word error rate as in Heil and Nauwerck. One figure was recomputed with the jiwer library and agreed. Ranges are 95% intervals from resampling lines within one run. Lines from one page are related, and runs, texts and example sets also vary, so the true uncertainty is larger. Keys, prompts, scorers and images were hashed before each stage.

## 5. Controls

| Control | Result |
|---|---|
| Same answers scored against the wrong lines | 1 to 4% |
| Marks turned at random and shuffled (12 lines) | Astra offered no words at all |
| Can the model recite the text? | Letter to The Times: neither can; Opus recalls its first sentence and a few single words. Lindgren: Astra said it could not; Opus gave one famous sentence and declined the rest. A refusal does not prove absence, hence the next row |
| Single words, shuffled | Astra 23.7% wrong, Opus 20.8%. Astra, on words that never occur in the examples: 55 of 104 right |
| No solved examples given (Swedish, Astra) | Other works, 40 lines: 80.5% wrong without, 13.2% with. Shuffled words: 59.4% without, 23.7% with. The model knew part of the system beforehand |
| Letter to The Times with no picture | See section 6.3 |
| Check that answers are not in the examples | Built after a leak we caught; tested with a planted leak |

## 6. Results

All runs are in `results.csv`; the tables below are produced by `code/rebuild.py`.

#### English shorthand (Gurney): share of content words read right

| Hidden material | Lines | Model | Run | Right | 95% | As first scored | Of all words given, right | Marked certain, right | Wrong-line baseline |
|---|---|---|---|---|---|---|---|---|---|
| Test 1, same writer | 34 | GPT-6.3 Astra | 1 | 96/114 (84%) | 77 to 91 | 101/119 | 84% | 191/207 | 4% |
| Test 1, same writer | 34 | GPT-6.3 Astra | 2 | 89/114 (78%) | 70 to 86 | 94/119 | 84% | 165/176 | 4% |
| Test 1, same writer | 34 | Claude Fable 5.2 | 1 | 11/114 (10%) | 5 to 15 | 14/119 | 22% | 17/34 | 0% |
| Test 1, same writer | 34 | Claude Opus 5.6 | 1 | 91/114 (80%) | 72 to 87 | 96/119 | 77% | 184/214 | 4% |
| Test 2, another writer | 28 | GPT-6.3 Astra | 1 | 50/79 (63%) | 46 to 80 | 52/82 | 76% | 59/61 | 1% |
| Test 2, another writer | 28 | Claude Opus 5.6 | 1 | 45/79 (57%) | 42 to 69 | 47/82 | 63% | 51/62 | 1% |
| Round 2, fresh texts | 197 | GPT-6.3 Astra | 1 | 773/962 (80%) | 77 to 84 | 807/1002 | 88% | 1517/1622 | 1% |
| Round 2, fresh texts | 39 | Claude Opus 5.6 | 1 | 184/209 (88%) | 81 to 94 | 195/221 | 90% | 394/422 | 1% |
| Dickens 1838 letter, agreed words | 10 | GPT-6.3 Astra | 1 | 14/31 (45%) | 26 to 62 | 17/34 | 44% | 17/25 | 1% |
| Dickens 1838 letter, agreed words | 10 | Claude Fable 5.2 | 1 | 13/31 (42%) | 18 to 71 | 16/34 | 38% | 23/26 | 1% |
| Dickens 1838 letter, agreed words | 10 | Claude Opus 5.6 | 1 | 19/31 (61%) | 48 to 80 | 22/34 | 42% | 35/57 | 2% |
| Dickens 1859 letter, published words, no context given | 15 | GPT-6.3 Astra | 1 | 43/68 (63%) | 49 to 75 | 45/70 | 67% | 93/103 | 1% |

Round 2, only the texts every listed model read (1): GPT-6.3 Astra 188/209 ; Claude Opus 5.6 184/209

Nonsense marks (12 lines): GPT-6.3 Astra run 1: 0 words offered

#### Swedish shorthand (Melin), Astrid Lindgren: words wrong (word error rate, lower is better)

| Hidden material | Lines | Model | Words | Word error | 95% | Character error | Published network (its best, both lists together: 44.8%) |
|---|---|---|---|---|---|---|---|
| The Brothers Lionheart, whole lines | 40 | GPT-6.3 Astra | 335 | 3.6% | 1.7 to 5.7 | 1.8% | 51.9% plain; best system not split by list |
| The Brothers Lionheart, whole lines | 40 | Claude Opus 5.6 | 335 | 2.4% | 0.9 to 4.2 | 0.5% | 51.9% plain; best system not split by list |
| Same book, single words shuffled | 40 | GPT-6.3 Astra | 342 | 23.7% | 20.0 to 27.4 | 14.6% | not tested; whole lines 51.9% |
| Same book, single words shuffled | 40 | Claude Opus 5.6 | 342 | 20.8% | 17.0 to 24.3 | 10.7% | not tested; whole lines 51.9% |
| Same shuffled words, NO solved examples given | 40 | GPT-6.3 Astra | 342 | 59.4% | 53.7 to 64.8 | 45.3% | - |
| Her other works, first 40 lines | 40 | GPT-6.3 Astra | 257 | 13.2% | 8.4 to 18.5 | 10.2% | - |
| Same 40 lines, NO solved examples given | 40 | GPT-6.3 Astra | 257 | 80.5% | 74.7 to 86.2 | 79.2% | - |
| Her other works, paper list | 191 | GPT-6.3 Astra | 1249 | 11.5% | 9.3 to 13.8 | 7.8% | 65.2% plain; best system not split by list |

#### Dickens to The Times, 1859: 48 marks listed as "impossible" in 2022, mixed with 30 hidden known words

| Condition | Model | Run | Hidden known words right |
|---|---|---|---|
| picture | GPT-6.3 Astra | 1 | 26/30 |
| picture | Claude Opus 5.6 | 1 | 27/30 |
| picture | Gemini 4 Carbon | 1 | 26/30 |
| picture, hardest words hidden | GPT-6.3 Astra | 1 | 27/30 |
| picture, hardest words hidden | Claude Opus 5.6 | 1 | 27/30 |
| picture, hardest words hidden | Gemini 4 Carbon | 1 | 26/30 |
| no picture, sentence only | GPT-6.3 Astra | 1 | 19/30 |
| no picture, sentence only | Claude Opus 5.6 | 1 | 19/30 |
| no picture, sentence only | Gemini 4 Carbon | 1 | 18/30 |

Astra and Opus, first run each: the same first answer on 30 of 48 unread marks with the picture and on 25 without it. Agreed with the picture and guessed by neither model without it: 27.

Gemini 4 Carbon, with the picture: gives the Astra-Opus answer on 21 of the 30 marks where those two agree.

Gemini 4 Carbon, without it: gives the Astra-Opus answer on 12 of the 25 marks where those two agree.

All four picture runs of Astra and Opus give the same first answer on 26 of 48 unread marks.

### 6.1 English
Astra (two runs) and Opus (one) do well on the pupil's hand and clearly worse on a different writer. Fable read 10% after more than three hours, though on the 1838 letter it was level with Astra; one run cannot say more.

### 6.2 Swedish
In whole lines of the famous novel both models get 2 to 4% wrong. That figure should not be quoted alone, since context and perhaps memory of the book help. The shuffled-word figure is the nearest we have to a measure of reading strokes alone. The published network was never run on shuffled words, so the two cannot be compared directly. We tested 40 whole lines of the novel and 40 cut ones; the other 394 lines of that list were not tested.

### 6.3 The 48 marks in Dickens's letter to The Times
The Times had refused Dickens's advertisement. The project published 48 marks in his shorthand copy that nobody had "yet transcribed convincingly", with volunteers' suggestions for many. We mixed them with 30 marks already read, unlabelled, and asked for all 78.

- **The hidden known words are mostly guessable.** With the picture: 26 and 27 of 30. Without it: 19 and 19. On the words the project itself found hardest: 27 of 30 for both models, and they miss the same three with the same words ("it right" for "obliged", "anything" for "something", "set right" for "restored"). Those are either shared mistakes or better readings; either way they show that two models can agree and differ from the experts.
- **Agreement is not evidence by itself.** With no picture the two companies agree on 25 of 48, on a fluent sentence, mostly in other words: "it is the mere statement of a plain and simple fact". With the picture they agree on 30. The rise from 25 to 30 is within chance; the change is in which words they agree on. The two conditions also differ in more than the ink: the picture runs had the key, the examples and tools. 27 of the 30 are guessed by neither model without the picture. All these counts use first answers. Counting a second picture run for each model, all four runs give the same reading on 26 of the 48.
- **A third company, asked last, mostly concurs.** Gemini 4 Carbon got 26 of 30 hidden words in each picture version and 18 without. Its first picture run gives the Astra-Opus reading on 21 of the 30 marks. All six picture runs agree on 18 marks, 13 of which no model guessed without the picture.

| Marks | Proposed reading | Status |
|---|---|---|
| Line 10, marks 27 to 32 | because **it states without a word of comment** a plain and simple fact | New as a phrase. Five of six runs; Gemini's first run read only parts of it. The project had suggested "words" for 31 and "come/came" for 32. By eye the last mark shows only c and m, so "comment" rests partly on the sentence |
| Line 2, marks 1, 2, 5 | from a **circumstance** that **occurred** at the Times advertisement **office** yesterday | The first two were volunteers' suggestions; "office" is new |
| Line 3, marks 6, 7, 9 to 12 | **There was** ... **taken to that office** in the usual way | Several suggested before; "there" and "office" are new. All six runs, though "office" in this line can be guessed without the ink |
| Line 15, marks 46 to 48 | I am sure I may **ask at** your **hands** to have it restored | "Ask" and "hands" are new. All six runs |
| Lines 5, 13 and 14 | No usable reading | Low confidence, runs differ |

One outside fact fits: writing to Edmund Yates on 29 March 1859 about the same court judgment in The Times, Dickens used the words "without a word of comment" (*Letters*, vol. 2, Project Gutenberg 25853). We found it after the first answers were saved. It is not proof: a model may know that letter, though neither offered the phrase without the picture.

What it would add about Dickens, if his experts accept it: a sharper view of how he argued with The Times, not a new event.

### 6.4 The 1838 letter
Nothing new. The models recover 42 to 61% of the agreed words and, in the gaps, phrases the volunteers had already proposed.

## 7. What failed

- **Leak, development run.** A reference line had swallowed a paragraph about a hidden page. The run scored 86% and was thrown out.
- **Leak, judge's page.** His longhand report was copied into two "blind" folders. Both runs void.
- **A nonsense page that was not nonsense.** We flipped a real page; the models noticed, turned it back and read it. Replaced.
- **Two Lindgren runs started without examples** through a scripting mistake. Stopped, void, repeated.
- **One Opus run lost** (blind read of the 1859 letter): we stopped it by mistake. Not repeated.
- **Queue faults** cost about eighty minutes; Google's runs hit a usage limit twice.
- **Two-run rule not met by Opus.** Our rule asked for two passing runs. Only Astra has two; Claude runs were cut to one to save allowance.
- **Wrong benchmark, corrected.** We first compared with the paper's plain network (51.9%) and not its best (44.8%).

## 8. Limits

An independent reader's strongest points that remain open: restricted answer keys mean outsiders cannot rescore the Swedish results without the dataset; the nonsense test exists only for the English system; the hard-word test has no matched run without the picture.

The strongest objection: these are public texts, some printed, and the models' training data is unknown. The shuffled test answers this for reading strokes, not for the whole-line scores. Next: one run per set in most cells; one example set, so luck in the choice of examples is unmeasured; the published network was not given a language model, while ours are language models; the published network's best figure covers two lists together and ours are separate; the readings of the 48 marks have no answer key.

## 9. Ethics and rights

Lindgren's text is in copyright. Neither her words nor her handwriting are in the public part of this bundle, and nothing unpublished of hers should be read or shown without her estate. The Dickens images belong to the Morgan Library and the V&A, and the transcripts to the Dickens Code; its volunteers are credited for readings they suggested first. Before anything is public, the first people to ask are Claire Wood and Hugo Bowles.

## 10. How AI was used

Claude (Opus 5.6) designed the tests, wrote the code, ran the models, scored them and wrote this paper, directed by Mo Arbaji, who chose the targets and rejected weaker ones. One test-taker is therefore the same model as the designer; its scores stand beside the others' and it does not come out clearly ahead. The sessions that took the tests were fresh, could not open the project files and did not know about each other; folders and logs were checked, which is how the two leaks were found. An independent AI reader, given only this bundle, recomputed the numbers and found the scoring bug and several overstatements, now corrected. No person has yet checked the readings, the code or this text.

## 11. Files

`README.md` explains what is here, what is withheld and why, and how to rebuild every number.

**Next step: confirm.** A second study with the method frozen and registered in advance, several random example sets, two runs per model, and an untranscribed page chosen and scored by the people who can judge it.
