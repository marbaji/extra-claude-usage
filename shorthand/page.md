# I showed an AI 122 lines of Astrid Lindgren's shorthand. Then it read 191 it had never seen.

*A small pilot. Nobody outside has checked it yet.*

The author of *Pippi Longstocking* drafted her books in Swedish shorthand, on 670 notepads that were long considered undecipherable (Heil, Nauwerck and Hast, 2021). In 2023 researchers trained a neural network on 1,224 of her lines. On her lesser-known works it got **65% of the words wrong**; their best version, measured over all their test lines, got 45% wrong.

**What I tried.** I gave a general AI model 122 solved lines, with no training, and the researchers' own hidden test lines.

**What happened.** On 191 lines from her other works it got **11.5% of the words wrong**. The same lines on which the network got 65% wrong.

On her most famous novel it did even better, which made me suspicious: maybe it just knew the book. So I cut fresh lines into single words and shuffled them. With no sentence to lean on it got **24% wrong**, and a second company's AI got 21%. So most of it is reading strokes, and the sentence does the rest. When I fed it scrambled nonsense marks, it left every line blank.

Did it learn from my 122 lines, or did it already know this shorthand? A bit of both. With no examples it got 81% wrong on a set of lines where, with them, it got 13% wrong.

**Then I got greedy.** In 2022 the volunteers who read a Charles Dickens shorthand letter published 48 marks they called "impossible". AIs from three companies, working apart, read one stretch the same way in five runs out of six:

> because **it states without a word of comment** a plain and simple fact

*(Picture left out here: Dickens's marks joined to the proposed words.)*

**What surprised me.** I ran it again with no picture at all, only the sentence with gaps. Two of them *still* agreed with each other on 25 of the 48 marks, mostly on different words. So two AIs agreeing proves very little. What counts more is that with the ink, both moved to the same new words. (Those runs also had the key, the examples and tools, so the ink isn't the only difference.)

Are those words right? I don't know. They are proposals, and the people who can judge them are the ones who spent years on that letter. Volunteers had already suggested some of them.

One of the three AI models I tried failed on the English test: 10% of the words, where the other two got about 80%.

**Later I had two of the models work as a team.** They fixed six words and broke none, but on the unread Dickens marks they mostly just came to agree: [what happened](team.md).

[The paper](paper.md) · [Data and code](README.md)

*Letter: The Morgan Library & Museum, MA 107.43. Image and partial transcript: The Dickens Code. No handwriting or text of Lindgren's is shown here, because it is in copyright.*
