# Crowd and puck: files

The clip and all footage are not in this repository. See [SOURCES.md](../SOURCES.md).

**What was cut.** The models' free-text explanations described individual spectators (clothes, where someone was looking), so they are replaced by "(cut ...)". Everything the scripts read is still there: positions, live-play calls, confidence, goal calls and the status of each checked claim. A few goal calls were read by hand from the text that was cut; they are written in `debate/code/score.py`. The team test's prompts are left out for the same reason.

**What you can rebuild.** `python3 code/build.py` and `python3 debate/code/score.py` (numpy, matplotlib) remake the results files and the chart.
- `paper.md` the write-up; `page.md` the one-minute version.
- `python code/build.py` (numpy, matplotlib) rebuilds `results.csv`, `summary.json` and `figures/path.png` from `raw/` and `data/`.
- `raw/<clip>-<crowd block>-<run>-<model>.json`: each model's full answer. `data/puck_marks.csv`: puck position judged by eye. `data/measured_route.csv`: the fixed rule's output.
- Not included otherwise: footage and face data. The dataset is S-HOCK (Conigliaro et al., CVPR 2015).
