# Nixon tape gaps: files

**Do not quote anything in `raw/` as said on the tapes.** These files hold words that AI misheard or made up, which is what this test was about.

Run `python3 code/rebuild.py` (needs Python 3, numpy and matplotlib) to rebuild `results.csv` and `figures/` from `raw/`. The other scripts in `code/` are the ones used to collect and run everything; they expect the recordings and transcripts, which are downloaded from the Nixon Library, nixontapes.org and the Miller Center. Method names in `results.csv`: the tool, then how the sound was prepared (`band` filtered and levelled, `level` levelled, `clean` noise-reduced, `slow` slowed, `short` less context, `copy2` second digitised copy). Status: a small pilot. No outside expert has checked it.
