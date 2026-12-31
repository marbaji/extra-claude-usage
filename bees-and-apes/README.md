# Subtitle your animal: pilot bundle

The clips, source videos and tool logs are not in this repository. See [SOURCES.md](../SOURCES.md). Lines about account limits were cut from the log and the locked plans, so those files no longer match the fingerprints made of the originals. The prompts are as sent, except that tool paths were shortened and a researcher's email address inside the copied dictionary was removed. The edited prompts, the dictionary and some scripts therefore don't match the fingerprints either. Gemini had not finished the ape test when this was published.

- `page.md`: the one-minute version. `paper.md`: the full write-up. `open-source-design.md`: how strangers could add animals.
- `results_bees.csv`, `results.csv`: one row per answer (bees) or per run (apes).
- `results_all_models.csv`, `results_team.csv`: every ape answer by model, and in the team test, from `raw/all_models` and `raw/team`.
- `results_dictionary.csv`, `results_two_numbers.csv`: every ape answer in the first dictionary test and the two-number test, from `raw/dictionary_test`, `raw/two_numbers` and `raw/with_ending`.
- `raw/`: every finished answer, the answer keys, checksums, some timing logs and the log. `raw/runs.json` and `raw/runs_bees.json` also list the runs that gave no answer.
  - `raw/exchange/moment_e_cov-*` are **void**: the cover left the hand visible. The redone check is `raw/exchange_controls/hidden-*`.
- `prompts/`: the prompts (see the note above on what was changed). `code/`: the scripts.

Rebuild every number and figure, from this folder, with Python 3 and nothing else installed:

    python3 code/rebuild_apes.py && python3 code/rebuild_bees.py && python3 code/rebuild.py

Tool logs are left out because they contain local paths; the searches run on them are described in the paper. Source videos are linked, not copied.

