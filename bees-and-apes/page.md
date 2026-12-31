# I showed AI a video of bees dancing in the dark. It pointed to their food.

**What I tried.** When a bee finds food she goes home and dances the directions for the others. Biologists worked out how to read it decades ago: she shakes her body while running in a line, and the angle of that line, measured from straight up, is the angle between the food and the sun. Reading it by hand is slow. In the study I borrowed from, the scientists stepped through the videos in slow motion.

So I explained the dance to two AI models, told them what the shaking looks like on video and where the sun was, handed them two minutes of silent, murky beehive footage, and asked where the food was. They wrote their own code to find out. The scientists had put out a feeder 230 meters away, so there was a right answer.

![Where the AIs pointed, and where the feeder was](figures/bees.svg)

**What happened.** I cut one recording into five two-minute pieces and got 15 answers. Every one landed within 3 to 19 degrees of the feeder. I had secretly turned each piece by a different amount first, so knowing about the study would not have helped. On ten more pieces, filmed a week later, one of the models came within 15 degrees of the scientists' own reading every time, usually about 5.

**What surprised me.** I shuffled the frames of one piece so the dance would be unreadable. Both models noticed, put the frames back in order, and read the dance anyway.

**The catch.** All 15 feeder answers come from one ten-minute recording of one hive. They also miss on the same side, by about 13 degrees. And by the rules I set beforehand, the test failed, because I also required the models to stay quiet when there was nothing to read. I gave one of them a stretch where the scientists had marked no dance, and it gave me directions all the same.

**Apes.** I also gave three AIs silent clips of chimpanzees and bonobos gesturing, at each other or at a keeper, plus the dictionary scientists have published of what those gestures mean. They got no multiple choice. They had to say in their own words what the ape was asking for (the right kind of request was enough: food, play, grooming, sex, setting off together), and each clip was cut before the response. Out of 12 clips, in two tries each:

| | First try | Second try |
|---|---|---|
| GPT-6.3 Astra | 5 | 6 |
| Claude Opus 5.6 | 6 | 8 |
| Claude Fable 5.2 | 7 | 8 |

Astra with the dictionary and no video got 0. With the gesturing ape covered up it got 1, a guess on a clip where it said it saw no signal. So it was reading something from the picture. A bonobo raises an arm and Astra says "Throw me some food." A young chimpanzee puts a hand on her mother's face and it says "Carry me on your back again."

They missed about half, and all of them put words on clips where the scientists say nobody was asking for anything, so this one failed my own rules too. I also started with 16 clips and had to drop four because of my own cutting. In three the gesture wasn't in the clip at all, and in one you could see the food already flying in.

I tried two ways to help. First I let them see what happened next, but only to choose between the meanings the dictionary lists for the gesture they had named. Astra stayed at 4 and 3 of 10, and Opus went from 4 to 6. Often the right meaning wasn't on the list. (If you skip the gesture and only show what happens next, both get 9 of 10, because the ending gives it away.)

Then I had Astra and Opus work as a team: go back to the video, bring evidence the other could check, and settle on an answer together. I found nothing made up. They gave 63 pieces of evidence. The nine that were measurements all gave the same result when I ran them again, and the other AI disagreed with only three. Their joint answer still did worse than Opus alone, partly because they couldn't agree: of the eight clips they had disagreed on, they left five unsettled. Opus itself scored the same before and after.

Elephants told me nothing: the published dictionary says "move away" for almost every gesture, and the AI got all four clips right without the video too.

The idea is a project anyone can add an animal to, with one rule: no subtitle without a published study behind it. "Unknown" counts as a subtitle.

[The full write-up](paper.md) · [How you would add an animal](open-source-design.md)

A later test asked for the distance as well as the direction: [bee-location](../bee-location/page.md).
