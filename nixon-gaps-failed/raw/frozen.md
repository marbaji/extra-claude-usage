# Frozen 2026-12-31 before any test gap was run through a scored method

- **The scored method: Cohere Transcribe 2.0 (8-bit), "band" preparation** (150 to 3800 Hz filter, levelled loudness), first digitised copy, sound only. It had the best practice score (6 of 36). Words between the printed neighbours are taken by code/extract.py.
- Reported beside it, not eligible to pass: Parakeet raw, Whisper large v3 raw, Gemini 4 Neon (low), Gemini 4 Carbon (low, test gaps only).
- Nothing-to-find clips: 20 quiet stretches (ETEST) and the test gaps played backwards (RTEST).
- Second question, stated now: in code/rank2.py, does the real sound put the official words first more often than another gap's sound swapped in (measure "all")? Practice: 12 of 16 against 3 of 16. This does not count towards the pass rule.
- Known before running: practice results make a pass very unlikely. The test is run so that the answer is measured, not assumed.
- Exposure: code/locate.py ran Parakeet over whole tapes to find the gaps, and three test gaps were placed by reading its words around them. No test key was compared with any output.
