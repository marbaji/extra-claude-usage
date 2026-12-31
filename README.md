# What I did with my extra Claude usage

Claude doubled everyone's usage for the holidays, so I spent it on questions I've always wanted answered. This is the work behind them: the prompts, the code, the answers I'm allowed to share (wrong ones included), the scores, and what went wrong. [SOURCES.md](SOURCES.md) lists what's missing and why.

| Folder | The question | What happened |
|---|---|---|
| [silent-piano](silent-piano/page.md) | Can AI tell what a pianist is playing with the sound off? | On a 1937 film, the right piece came first on 7 of 9 silent shots, out of 1,276 recordings. 4 of 9 in a stricter version. It failed on a second pianist. |
| [nixon-two-transcripts](nixon-two-transcripts/page.md) | The White House and the investigators typed the same Watergate tapes differently. Which does the sound match? | It sided with the investigators 43 times, the White House 5 times, and said "can't tell" 27 times. |
| [bee-location](bee-location/page.md) | Can AI watch bees dance and put a pin on their food? | All 15 pins landed 47 to 119 meters from food that was 230 meters away, 72 on average. The direction is steadier than the distance: about two minute marks off on a clock face. |
| [bees-and-apes](bees-and-apes/page.md) | Can AI translate ape gestures with the scientists' dictionary and no multiple choice? | Three models got 5 to 8 of 12 right, two tries each. With no video, the one model I tested got 0. (Also here: the bee test of direction only, where three models gave 25 answers, all within 21 degrees.) |
| [shorthand](shorthand/page.md) | Can AI read old shorthand that almost nobody can read anymore? | 11.5% of words wrong on test lines from Astrid Lindgren's drafts, after seeing 122 solved lines. Also proposes readings for unread marks in a Dickens letter. |
| [hockey-crowd](hockey-crowd/page.md) | Can AI find the puck by watching only the fans? | About 15 feet off on average, on one 18-second clip. It also called goals that never happened. |
| [nixon-gaps-failed](nixon-gaps-failed/page.md) | Can AI fill in the words marked "(unintelligible)"? | No. 5 of 46 words, and it made some up. |

In each folder, `page.md` is the one-minute version and `paper.md` is the full write-up.

## How I worked

I didn't paste a video into a chatbot and ask what it saw. Every test went through most of these steps:

1. **Find something with an answer key.** Each question had to have an answer somebody else had already worked out, so the AI could be marked right or wrong. The exceptions: the hockey puck was marked by AI from the rink video and no person has checked it, the notes on the film soundtracks were transcribed by software, and the readings of the Dickens marks are only proposals.
2. **Give the AI what a person would start with.** For the bees that's the rule of the dance, plus a hint about how the shaking shows up on video. For shorthand it's a set of solved lines. For the apes it's the published dictionary of gestures. These languages were already worked out by scientists and volunteers. I wanted to see if AI could put them in the hands of someone who isn't one.
3. **Write down what counts as a pass before running it.** Several of these missed their own bar, and the write-ups say which.
4. **Use models from different companies.** Claude (Opus 5.6 and Fable 5.2), OpenAI's GPT-6.3 Astra and Google's Gemini 4 Carbon, plus specialist tools: PianoLite for the piano, and Whisper, Cohere and Parakeet for the tapes. They answered in separate sessions, and the logs show no sign that any saw another's answers. (In a few tests nothing but the logs would have shown it.) Not every model ran on every test; each paper says who did what.
5. **Try to catch it cheating.** Bee videos were secretly turned, and given a made-up sun position, so knowing the study wouldn't help. Piano clips were flipped left to right. For the Nixon tapes, a computer voice read the White House version of each line, to see if the AI was listening or just remembering the famous transcripts. It chose the White House version 45 times out of 48, and never stuck with the investigators.
6. **Give it nothing to find.** Nonsense marks, resting hands, made-up choices, clips with no signal. Some tests passed this cleanly. In others the AI found something anyway, which was its most common way to fail.
7. **Have them work as a team.** Not to win an argument. Every claim had to point to something the others could check, code checked what it could, and "we can't tell" was a good answer. It helped a little on [shorthand](shorthand/team.md) (six words fixed, none broken). It was no better than a simple vote on the [piano](silent-piano/team.md) and [hockey](hockey-crowd/debate/note.md), and on the [apes](bees-and-apes/page.md) the team did worse than one of the models alone. One of the 63 claims in the hockey test was contradicted by our measurement of the pictures, 5 more were not confirmed, and 28 couldn't be checked.
8. **Have a fresh AI attack the write-up.** For the piano, the Nixon transcripts and the shorthand, a new session that hadn't done the work was asked to break it. They found real mistakes, which were fixed or are listed in the papers. Another one went through this repository before it went public. The review reports themselves aren't here.

Some of the best checks came from looking at the results and not believing them. The first ape test was multiple choice, and I thought that was too much help, so it was redone with the whole dictionary and no choices, and the score dropped. The hockey puck had been marked by one AI and never checked, so two others marked it again, and the first marks turned out to be 17 to 19 feet off. The sound on the piano clip felt off to me, and it was: the sound on this copy of the film runs up to about 0.2 seconds late, so the clip corrects for it.

## What to be careful about

- Claude did most of the building, running and writing. I chose most of the questions (Claude suggested comparing the two Nixon transcripts), threw out weaker ones, set the bar and pushed on the results.
- No outside expert has checked any of this. If you are one, please open an issue. I'd love to be corrected.
- These are small tests. Some rest on one film, one hive or one 18-second clip.
- Two corrections, to the hockey puck and its timing, came after I had seen the results, and both helped them.
- The rules were set before the tests, but only on my computer. Some folders have file fingerprints and some don't, and none of them can prove the dates to you.
- None of these is a first in its field that I know of. The papers list the earlier work I found.

## What's not here

The original videos, tapes, film and handwriting stay with their owners. [SOURCES.md](SOURCES.md) lists where they came from and what was left out. The papers mention a few of those files by name.

## Running it

Each folder has a script in `code/` that remakes its results from the saved answers. The piano one only rebuilds the film results, and it overwrites `results.csv` and `numbers.md` without the part it can't rebuild. You need Python 3, and some need `numpy` and `matplotlib`. The rest of the code is the working scripts as they ran, not a polished package.
