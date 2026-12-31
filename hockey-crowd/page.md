# I hid the hockey game and showed AI only the fans

**What I tried.** Fans turn their heads to follow the puck. So I cut out the rink, kept the crowd, and asked AI: where is the puck?

![The puck and the AI runs](figures/path.png)

**What happened.** One of my three test clips had live play, 18 seconds of it. All 14 tries started at the correct end of the rink, noticed play swing away and come back, and ended play just before the goal. They were off by about 15 feet on average, on a rink 197 feet long. A guess that never moves, even if you pick the best spot afterwards, is off by 31.

**What surprised me.** On another clip the fans celebrated and a player raised his stick, but the match record shows a save, not a goal. The AI called a goal. It read the celebration correctly, and the celebration misled it.

**Then I let them talk.** I had two of the models argue, then work as a team on evidence they could check. It did not help. They kept the goal that never was, and a plain vote did just as well.

**The catch.** The puck was marked by two AI sessions from the rink video, and no person has checked those marks. It is one clip, and the test I set in advance needed three. AI also makes things up here: on a clip where play had stopped, 3 of 8 tries described play that was not happening, and on clips with no goal, 5 of 19 tries called one. I also found two mistakes of mine after seeing the results, one in the timing and one in where I had marked the puck. Fixing both helped the score (it was 34 feet, then 26, then 15), and the paper shows every number.

[The full write-up](paper.md)
