# Frozen before any test dispute was scored

- **Whisper vote** (code/ref.py, code/tune2.py `decide(q,0,2,2)`): votes for a reading only if none of its freely sampled readings scores better than the better of the two, both the plain score difference and the difference after subtracting the silenced score are at least 2, and they point the same way.
- **Witness votes** (code/wit.py): Cohere Transcribe 2.0 (filtered sound) and Parakeet 0.6B v2 (raw sound) each vote if their free transcript has exactly one of the two readings in place.
- **Choice**: the reading with more votes. No votes, or a tie: cannot tell. A "confident choice" in the plan is any choice this rule makes.
- Practice: 31 of 34 right (53 disputes), 1 choice on 30 fakes, 0 on 53 with the wrong sound.
- Test set enlarged before scoring, because second official versions of the April tapes were found: 92 settled disputes, 75 placed; 94 fakes, 81 placed. Conversations: 886-008, 428-019 and exhibits 20 to 26. Screening was by reading only, the same way as before.
- All four conditions in the plan apply unchanged. The test is scored once, after every clip is done.
- Print-only comparison: GPT-6.3 Astra, one run, `test2/print_astra.txt` and `test2/more_print_astra.txt`.
