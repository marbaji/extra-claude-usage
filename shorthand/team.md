# Do two AIs read old shorthand better as a team?

*Run on 31 December 2026, after the main study. The rules were fixed before the first scored run.*

GPT-6.3 Astra and Claude Opus 5.6 worked together on 24 practice lines of English shorthand with known answers (102 content words). They pointed at strokes on the page, a program checked what it could, and both answered again.

| | Astra | Opus | Average |
|---|---|---|---|
| Each alone | 93 | 92 | 92.5 |
| Second look alone | 93 | 93 | 93.0 |
| Plain merge, done by code | | | 94 |
| Team | 95 | 96 | 95.5 |

**It helped a little, by the rule set beforehand.** They fixed six words on four lines and lost none. One had read "really or apparently", the other "fairly or pretendedly". Together they got "really or pretendedly", which is the published reading. The gain is 1.5 words over a plain merge, with a 95% range of 0 to 4.

**The evidence.** They made 118 claims on the practice lines. A program confirmed 42, found 5 weak, and could not check 71. It found nothing made up among the ones it could check. A confirmed claim isn't a right answer, though: of 39 confirmed claims that named a word, only 18 named the published one.

**On Dickens's letter to The Times they mostly just came to agree.** On the 48 marks nobody has read convincingly, they gave the same word for 30 before and 45 after. On the 30 hidden words with known answers, neither got any better. So that agreement is not evidence that the readings are right. One of their 117 claims on the letter pointed at a spot with no ink.

**This can't be rebuilt from here.** The prompts and answers repeat much of the Dickens Code volunteers' transcript, so they are left out. Two models, one run each. Gemini was not run, and no person has checked it.
