## Stage A: does it work on real spectators at all? (hockey, now)

Question: from the crowd camera alone, where along the rink is the puck?

- Develop on segments 118 and 321. Score on 345, 026 and 046, which are not looked at until the method is fixed.
- Answer key: puck position along the rink, marked from the rink camera every half second and locked by checksum before scoring. Moments when the puck cannot be found are marked unknown and left out for every method.
- Measured route: head direction per fan, seat position, crossing point or a mapping fitted on the development segments only. The set's own human head labels are run as well, as a ceiling, and reported separately: they are not AI.
- Direct route: each model gets the crowd crop with no sound, neutral file names and no rink, and gives a position every half second.
- Simple guesses: always the middle; a steady beat with timing fitted on the development segments; and the average development position.
- **Pass: average miss at least 25% smaller than the best simple guess on each of the three scored segments.**
- **Nothing to find:** the same method scored against the wrong segment's puck must not pass, and a stretch with play stopped must not give a confident moving path.
- A pass here means only that the idea has legs. It is not the tennis result.

## Stage B: tennis (needs footage)

- Score: average distance from the real ball in feet, ten times a second, on at least three rallies not used for tuning.
- Simple guesses: always the middle of the court; a ball that swaps ends on a steady beat, with the beat fitted on the practice rallies.
- **Minimum:** side of the court right at least 80% of the time and at least 10 points above the steady beat; hits placed within 0.3 s at least 60% of the time and above the steady beat. Not worth publishing alone.
- **Target:** average miss at least 25% smaller than the better simple guess on each of three or more rallies, and the point winner right on enough points to be under a 5% chance of luck (for example 9 of 11).
- **Nothing to find:** a between-points clip must come back as "no ball in play" or low confidence.

