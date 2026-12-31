## English shorthand (Gurney): share of content words read right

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

## Swedish shorthand (Melin), Astrid Lindgren: words wrong (word error rate, lower is better)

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

## Dickens to The Times, 1859: 48 marks listed as "impossible" in 2022, mixed with 30 hidden known words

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
