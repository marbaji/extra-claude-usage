# The White House and the investigators typed the same tape differently. I let AI listen.

In 1974 Nixon's White House published its own transcripts of the Watergate tapes. Investigators had typed up the same tapes, and in lots of places the words don't match. Take 16 April 1973. The investigators have Nixon saying they'd gain nothing by "pissing on the Dean Report". The White House version says "dumping".

So who heard it right? I gave three speech models the disputed seconds and let them pick a side, or say they couldn't tell.

![Result](figures/referee.png)

**What happened:** on 75 disputes where both of the investigators' transcripts agree against the White House, the AI took a side 48 times and sided with the investigators 43 times. (Those two transcripts share a draft, so that's strong evidence, not gospel.) A chatbot reading the same sentences without the sound got 27, which is barely better than a coin.

**Why I believe it a bit:** we tried to fool it. Two made-up answers at the same 75 spots: it refused all but one. Sound from the wrong part of the tape: quiet in all but 5. Then the good one. Maybe it just remembers the famous transcripts? So we had a computer voice say the White House version of each line instead. It chose the White House version 45 times out of 48 and never once stuck with the investigators.

**What surprised me:** the same kind of AI was useless at filling in words nobody could hear ([that one bluffed](../nixon-gaps-failed/page.md)). Give it two candidates and permission to say "can't tell", and it's a decent referee.

It isn't proof of what anyone said, and I'm not saying why the versions differ. People mishear bad tapes. The House committee published its own side-by-side comparison back in 1974, so credit for spotting the differences goes to them. (Claude did most of the building and running.)

Watch it, 39 seconds (clip not in this repository) · [The ten that matter most](ten.md) · [Paper](paper.md) · [Every decision](results.csv)
