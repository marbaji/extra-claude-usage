# Subtitle your animal: design of the open source project (design only, nothing created)

**What a visitor sees.** A short clip of an animal. A line is drawn along the part of the body that is speaking. A subtitle appears. Then the clip plays on, and the other animal either does what the subtitle said or it does not. Under the clip: the study the subtitle comes from, and how often it held.

**What a visitor can do.** Look up a movement, check their own clip against it, or add an animal.

**The rule that sets it apart.** No subtitle without a published study. "Unknown" is a real subtitle, and is shown the same way as any other.

## One entry

One text file per movement, one folder per species. Every field is required; "none" is allowed only where stated.

| Field | What goes in it |
|---|---|
| Animal | Common and scientific name, and which population was studied |
| Movement | What the body does, plainly enough that a stranger could spot it |
| Easily confused with | Look-alikes, and how to tell them apart |
| Subtitle | A few plain words, or "unknown" |
| Study | Link, and the sentence, table or figure that supports the subtitle |
| How often it held | Count, not adjective: "55 of 61" |
| How sure | One of the four levels below |
| When it does not apply | Other meanings, other settings, other populations |
| Example | A clip whose licence allows copying, with credit; otherwise a link only |
| Points to draw | Which body points the line joins, so the drawing is the measurement |
| Test passed | How software did on it, on how many clips, beside a simple guess; "none yet" is allowed |

**How sure**, decided by the evidence and not by the contributor:

1. **Checked against the world**: the message was compared with a fact outside the animals, such as where the food was.
2. **Checked against the reply**: researchers counted how the other animal responded, over many cases.
3. **Seen in few animals**: one family, one group, or a handful of cases.
4. **Unknown**: seen and named, but the meaning is not established. Subtitle: "unknown".

## Sample entries

### 1. Honeybee: the waggle run
- **Animal:** western honeybee, *Apis mellifera*.
- **Movement:** the bee runs in a straight line on the comb while shaking her body side to side, circles back, and repeats.
- **Easily confused with:** other shaking on the comb. The run repeats in the same direction; a single shake does not.
- **Subtitle:** "Food this way", with a compass direction and a rough distance.
- **Study:** Wario and others 2017, *Automatic detection and decoding of honey bee waggle dances*, PLOS ONE, doi.org/10.1371/journal.pone.0188626. Bees were trained to a feeder 342 m southwest of the hive.
- **How often it held:** the average of 571 dances pointed within 2.35 degrees of the feeder. Dances near that direction still spread by about 11 degrees each, so one dance gives an area and not a flower.
- **How sure:** 1, checked against the world.
- **When it does not apply:** without the time and place, there is no compass direction, because the angle is read against the sun.
- **Example:** Movie S1 of doi.org/10.1073/pnas.2518687123 (CC BY).
- **Points to draw:** head to tail during the run, and a vertical line; the angle between them.
- **Test passed:** the study's own software, average error 2.92 degrees with a spread of 7.37. General AI, told the rule (pilot, December 2026): 25 of 25 answers from three models within 21 degrees of a feeder, all from one recording; 29 of 30 within 30 degrees of the scientists' reading on other videos, 27 of 30 within 15. A random bearing is within 15 degrees 1 time in 12. All three also gave directions where scientists had marked no dance.

### 2. African savannah elephant: trunk fling
- **Animal:** *Loxodonta africana*, Addo and Marakele parks, South Africa.
- **Movement:** the trunk is flung toward another elephant, with the force only on the way out.
- **Easily confused with:** a trunk swing or a trunk flip, which have no single outward throw at the other elephant.
- **Subtitle:** "Move away."
- **Study:** *Elephant gestural communication during agonistic interactions*, Animal Cognition 2026, doi.org/10.1007/s10071-026-02108-7, supplementary Table S7.
- **How often it held:** "move away" in 55 of 61 successful uses; "stop that" in the other 6.
- **How sure:** 2, checked against the reply.
- **When it does not apply:** the study covers disputes only, and counted uses that worked. "Move away" was the outcome in 80% of all its successful cases, so this gesture adds a little to that and not a lot.
- **Example:** Supplementary file 2 of the same paper (CC BY).
- **Points to draw:** base of the trunk to its tip, at the start and end of the throw.
- **Test passed:** none yet.

### 3. Chimpanzee: hand over mother's eye
- **Animal:** eastern chimpanzee, *Pan troglodytes schweinfurthii*, Ngogo, Uganda.
- **Movement:** a youngster puts a hand over its mother's eye.
- **Easily confused with:** grooming around the face, where the fingers pick at the hair.
- **Subtitle:** "Carry me, let's go."
- **Study:** *Idiosyncratic gesture use in a mother-infant dyad in chimpanzees in the wild*, Animal Cognition 2024, doi.org/10.1007/s10071-024-01904-3.
- **How often it held:** between this mother and daughter, 15 of 21 uses came with setting off together (11 starting, 4 resuming). The other 6 came with affection, nursing, feeding or play. When it got no reply, she repeated or added to it in about half the cases (7 of 13).
- **How sure:** 3, seen in few animals. It was mostly one daughter, Lindsay, and her mother Beryl, who has only one eye. The authors think that is why it worked.
- **When it does not apply:** any other chimpanzee. This is close to a private family word.
- **Example:** Supplementary file 2 of the same paper (CC BY).
- **Points to draw:** shoulder, elbow and wrist of the youngster, and the mother's eye.
- **Test passed:** no. In a small pilot on one clip (four choices), one AI read it right and one read it as play.

### 4. What "unknown" looks like
- **Movement:** a pet dog or cat "saying" a sentence, or a baby's cry turned into English.
- **Subtitle:** "unknown", until someone brings a study that compared the movement with what happened next. An entry like this is refused if it carries a sentence and no study.

## How a stranger adds an animal

1. Copy the blank entry and fill it in.
2. Link the study, and quote the sentence or table that supports the subtitle.
3. Add a clip only if its licence allows copying. Otherwise add a link. Clips from YouTube are linked, never copied.
4. An automatic check refuses an entry with a missing field, a dead study link, a sureness level that does not match its evidence, or a clip with no licence.
5. A person reads the study's sentence beside the subtitle. A subtitle that says more than the study does is cut back or becomes "unknown".
6. Anyone may challenge an entry with a newer study. The old subtitle stays visible in the history.

**Wild animals first.** No advice to approach, imitate or signal to an animal.

## What exists already

ElephantVoices has an excellent elephant catalogue, all rights reserved. The Great Ape Dictionary has ape examples and lends footage on request. GesturalOrigins publishes a coding method for apes. One search found no open project covering several species that strangers can add to; that is not a full review.

## To decide before anything is created

The repository itself, its name and licence, and who reviews entries.
