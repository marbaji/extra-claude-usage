# How the bee keys were made
The turns, mirrors and false sun bearings came from the system's random source, so rerunning gives a different key; the ones used are in `raw/bees_*/key.json`.
- Feeder: angle on the comb = 90 (feeder) minus the real sun bearing at the middle of the piece, computed with the Python package `astral` at 46.15390619890339 N, 0.6890196830553591 W, Europe/Paris, for 21 June 2022 from 12:49:15. If mirrored, take the negative. Answer = false sun bearing + that angle + the turn, modulo 360.
- Hand reading: the same, with the circular mean of the scientists' "clear" run angles in the piece (central circle, at least 15 runs, agreement 0.84 or more) as the angle on the comb.
Turns were redrawn until the five feeder answers were at least 35 degrees from each other and from 90.
