# I turned the sound off on a 1937 film, and an AI named the piece from the pianist's fingers

When an actor plays the piano in a film, are the hands really playing the music you hear? I wanted to check, so I started with a 1945 film noir called *Detour*, muted it, and gave the shots of the hands to an AI that reads piano keys. It could make nothing of them, and I still can't tell you what those hands are playing.

So I moved on to people who could definitely play, and the one it worked best on was Ignacy Paderewski. He was one of the most famous pianists alive when he starred in *Moonlight Sonata* in 1937, and the camera sits above his left shoulder with every key in view. I muted that too. The AI (built by a group in Munich, then trained a little more on modern piano video, and never shown a film) wrote down the notes it thought his fingers were pressing, and a second program compared that list with 1,276 recordings by other pianists to see which piece it looked most like.

*(Picture left out here: The AI's reading, drawn on the film.)*

In the shot in the clip, it leaned towards Debussy for the first six seconds. At seven seconds it switched to Liszt's Hungarian Rhapsody No. 2 (the one from Tom and Jerry), and it stayed there. Turn the sound on and that is what he's playing. The film has nine shots of his hands that last five seconds or more, and the right piece came first on seven of them.

What surprised me is how badly it reads single notes. Of the notes it wrote down, 38% were really in the music at that moment (blind luck gets you about 13%). A list that is mostly wrong is still closer to the right piece than to 1,000 or so others.

It doesn't always work. I tried the same thing with Arthur Rubinstein in a 1947 film, where the camera is lower, and the right piece came 352nd. The AI also hears notes when the hands are just resting, which was one of two tests (out of six) it failed before I got to the films. My own rule said not to go on to films unless all six passed. I went on anyway, so treat this as a first look and nothing firmer. (The measure I'd locked as the main one was a version taught on some of the film's own shots, with the rest pooled into one answer. It passed too. The seven of nine comes from the version that had never seen a film.) And the Liszt was in my pile of recordings twice, once as written and once in a rearranged version. With only the rearranged one there, seven out of nine drops to four.

Then I tried general AI models, the kind you chat with, and gave them only the muted picture of the keyboard. They had no recordings to compare with. OpenAI's GPT-6.3 Astra and Claude Opus 5.6 each named 9 of 14 clips: all four modern pianists I tried, five of Paderewski's nine, and not Rubinstein. Claude Fable 5.2 named 8. The bar I had set was 8. The Claude models never once said "I can't tell". When they missed, they named the wrong piece, and Opus was 88% sure of one of those.

I also slipped in two traps, clips flipped left to right so the notes would make no sense. On the Liszt, Astra said it couldn't tell. On the Mozart it wrote back "the footage appears mirrored", flipped it, and named the sonata. By the rules I'd set beforehand that counts as failing the trap, which is a little unfair on it.

A University of Washington team did a version of this in 2020, with modern video shot from straight above. And the afternoon before my test, somebody proposed a benchmark where GPT-6.3 Astra names pieces from people miming piano on a desk. I haven't found anyone who has done it with old films. This is still one film and one pianist, so the next step is ten more pianists I haven't looked at yet.

[Paper](paper.md), [files and code](README.md).

**Later I had two of the models work as a team.** It was no better than a simple vote: [what happened](team.md).
