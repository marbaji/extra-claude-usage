# I asked AI to fill the holes in the Nixon tapes. It bluffed.

The official transcripts of Nixon's Watergate conversations are full of holes marked "(unintelligible)". I wanted to know if today's speech tools could hear what the typists in 1974 couldn't.

So I looked for holes in one official transcript where a later official transcript does print something. That gave me 32 holes with an answer key. Then I had AI listen. (Claude did most of the building and running, too.)

![Result](figures/result.png)

**What happened:** the best tool got 5 of 46 words. A chatbot that never heard the tape and just guessed from the sentence got about the same. Worse, it made up phrases for 5 of 52 trick clips: 4 were speech played backwards, 1 was near silence.

I had set the pass mark before I started (23 words, and no more than one made-up phrase), so I'm not publishing what it "heard" in the holes nobody has filled. These are real people talking about crimes, and a guess that sounds good is worse than a hole.

**What surprised me:** the words aren't completely gone. I gave another speech model about 35 phrases per hole (most of them borrowed from other holes, so not hard to rule out) and it picked the official one 18 times out of 32. With the wrong sound, zero. So something is still on the tape. Getting it out without already knowing the answer is the part I couldn't do.

If you read an AI transcript of an old, bad recording, be most careful exactly where the human transcript has a hole.

[Paper](paper.md) · [Every run](results.csv) · [Files](README.md)
