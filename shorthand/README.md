# Reading old shorthand with general AI models: pilot bundle

Clips, source images and some data files named below are not in this repository. See [SOURCES.md](../SOURCES.md).

- `paper.md`: the write-up. `page.md`: the one-minute version.
- `python3 code/rebuild.py` rebuilds `results.csv` and `summary.md` from `data/line_counts.csv` (standard library only).
- `data/line_counts.csv`: one row per hidden line and run: counts of words, right words and edits. No text from Lindgren's drafts.
- `raw/`: the models' answers for the English material. `prompts/`: the prompts, except the one for the no-picture check on the Dickens letter.
- `private/` (not included): **not for publication.** Answer keys (transcripts by the Dickens Code project and the LION dataset) and answers to the Lindgren tests, which contain her text. With it, `rebuild.py` first recounts everything from the raw answers.
- Not included: page images. Sources: dickenscode.org challenge and solution files; LION dataset, Zenodo 8249845.
- The interpreter path in some prompts was shortened to `python3`.
- Hashes made before each stage and a log of every attempt are kept with the project and available on request.

If a run has no row, it was not run or gave no answer; the paper's section 7 says which.
