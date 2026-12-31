# Movie piano: files

Clips, source images and some data files named below are not in this repository. See [SOURCES.md](../SOURCES.md).

- `page.md`: the one-minute version. `paper.md`: the full write-up, failures included.
- `what-the-ai-read-liszt.wav`, `what-the-ai-read-chopin.wav`: the notes the AI read off the hands, played on a plain synthetic piano, wrong notes included.
- `results.csv`: one row per scored item. `numbers.md`: most numbers in the paper, printed; the ones copied from saved outputs say so.
- `raw/`: note lists read from the hands, answer keys, match costs against all 1,276 recordings, model answers.
- `ask-first/` (not included): five note lists derived from SKY-Piano, whose licence forbids sharing altered versions. Do not release without the authors' yes. `code/rebuild.py` needs them.
- `prompts/`: what the general models were asked, word for word.
- `code/rebuild.py`: `python3 code/rebuild.py` remakes `results.csv`, `numbers.md` and the two charts from `raw/` and `ask-first/`. Without `ask-first/` it skips the known-pianist section and rebuilds the film results. Needs numpy and matplotlib.
- `code/experiment/`: the scripts as run. Folder names are replaced by WORKDIR, SCRATCH, MODELDIR and PIANOLITE_REPO. They are the working scripts of one night, not a package.

Not included, and where to get it: PianoLite code and weights (github.com/Timbermorph/PianoVid-R, weights CC BY-NC 4.0); SKY-Piano samples (github.com/joonhyungbae/skypiano, CC BY-NC-ND 4.0); MAESTRO v3 (magenta.tensorflow.org/datasets/maestro, CC BY-NC-SA 4.0); the films (Internet Archive items MoonlightSonata_627, ch882345234211, Detour, concert-magic). The weights we adapted are not shared: their licence position needs the authors.

Rights for anyone posting this: *Moonlight Sonata* is a 1937 British film and probably still in copyright; the clip is a short annotated excerpt. No SKY-Piano picture is included. The match costs come from MAESTRO, so reuse is non-commercial.
