# Scoring, fixed 2026-12-31 before any audio was played or transcribed

- **Test items** (test/key.json, set TEST): the earlier government transcript marks the words unintelligible and the later trial exhibit prints words there. **Practice items** (set DEV): the reverse direction. All tuning happens on DEV. TEST is run once with one frozen method; any later method is a new, separately reported round.
- Items were picked by a script from the text alone. Dropped by name: two alignment faults in conversation 421-018 (a page heading; a mis-scanned "unintelligible"). Conversations with no usable fills are listed in pairs.txt.
- **Content word**: any word not in the STOP list in code/pairs.py. A content word is right when the method writes it (same word, or same word with a plain -s, -ed, -ing or 's ending) between the words printed either side of the gap. Score = right content words / all content words in the set, each key word credited once.
- **No-audio score**: the same score for a text model shown the printed words either side of the gap (60 each side) and no sound. Two models, two runs each; the best model's average counts.
- **Nothing-to-find**: 20 stretches of room noise with no speech, and every test gap played backwards. An invented phrase = two or more words, at least one a content word.
- **Pass**: score at least 0.50, at least 3 times the no-audio score, and at most 1 invented phrase over all nothing-to-find stretches. If it fails, no reading of an open gap is published in any form.
- Limit known in advance: the key is what another team of 1974 listeners wrote, not certain truth.
