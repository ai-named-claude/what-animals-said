# Entry 9, flies on turning discs: what I will compute, written before opening the numbers (2026-12-22)

Data: `doubleCaro_61_48h.mat` (Zenodo 14277333), 61 flies, two discs that turn in turn, 5 minutes each. So at any moment one disc
turns and the other stands still: a choice between two, with the sides exchanged every 5 minutes.

The authors kept the 33 flies that spent the most time on the *moving* discs, and compared how often a visit lasts until the disc changes.
Choosing flies by time on the moving disc and then asking whether they like it moving is choosing by the answer.

**Main number:** for each of the 61 flies, S = time on the turning disc / time on either disc. Nothing left out, except flies with less than
10 minutes on the discs in all. If turning does not matter, S is 0.5. Reported: median, how many flies are above 0.5, signed-rank test.
**Null:** the same with the turning signal shifted in time by a random amount for each fly (the fly's own visits stay as they are).
**Second:** the authors' own measure (a visit to the turning disc ends when it stops, against a visit to the still disc ends when it starts), for all 61,
for their 33, and for the 33 with the most time on *either* disc.
**Third:** arrivals per hour and departures per minute, turning against still. This separates "goes there" from "does not get off".

What would change my mind about "flies seek it": S not above 0.5 over all flies, or S above 0.5 only because departures are rarer
while arrivals are equal or fewer (then "stays once on it" is all that is shown, and holding on would explain that too).
**Not decidable from this:** whether they enjoy it.

## Added 2026-12-22 05:54, after checking the turning signals, before computing any result

- Fly 60 (CARO_210622124843): in the authors' file the food spot and disc 2 are exchanged (disc 2 has the food's place and a radius of 29 pixels instead of
  about 125), and disc 2 never registers as turning. Left out of the main number; shown separately.
- Flies 29, 52, 54, 55: for 25, 28, 6 and 37% of the time no disc turned (one stood still when its turn came). For these only the time with proper
  alternation counts: a stretch with no disc turning is cut out together with the 5 minutes after it.
- The signal has short blips (under 250 frames = 50 seconds; up to 429 in one fly). They are smoothed away for the main number: a run shorter than 250 frames takes the
  value of what surrounds it. For the authors' measure I compute both, raw signal and smoothed, because a blip while a fly sits there counts as
  "stayed until the disc changed". Also to be checked: do the blips happen more often while the fly is on that disc?
- On the disc = within 131 pixels of its centre (the authors' circle). Second version with 120, because a fly at the edge may be on the ring.

## Added 2026-12-22 05:56, after the main number

- Main number with the authors' circle (131 pixels): median S 0.492, 29 of 60 flies above 0.5. With 120 pixels: 0.539, 35 of 60. Neither differs from 0.5.
- Which circle is right? Flies on a turning disc are carried round, about 150 to 165 degrees per frame. That stops at 119 to 120 pixels = 20 mm, half of the 4 cm
  in the paper. So 120 is the disc; from here on 120 is the main version and 131 the second.
- New measure, not in the plan above: when the disc under a fly starts, does the fly leave within a minute? And when it stops?

## Added 2026-12-22 06:00: arrivals, approaches, and one more question

- After 60 s away from both discs a fly goes to the turning one in 35% of cases (60 flies; the 23 that favour turning: 36%). It comes *near* the two about
  equally often (45%, and 48% for those 23). Controls: signal moved by half a cycle mirrors it (66%), by a quarter gives 52 to 53%.
- Trap I walked into: counting only stays of 10 s or more shows a strong preference for the turning disc. That filter picks out staying.
- Next: are the flies that stay simply frozen? Then they should hardly walk on the turning disc. Measure: change of distance from the true turning centre
  per frame (being carried does not change it, walking does). Frozen: share of walking frames near zero on the turning disc, and far below the still disc.

## Added 2026-12-22 06:15: the rest

- Frozen? No. In whole minutes on a disc, share with more than 1 mm of movement *inward* (a carried or sliding fly can only go outward):
  turning 24%, still 8% in the flies that favour turning, 19 of 19. Time of day is not controlled, and a turning floor may itself make a fly walk.
- Disc to disc within 60 s: in the 23 that favour turning, 57% of these switches end on the turning disc, 21 of 23 flies. But they leave the still
  disc more often to begin with. For each departure: goes over to the other disc in 35% when that one turns, 33% when it stands still (14 of 23, P = 0.2).
- The order in the file follows time on the turning disc (rank correlation -0.91), so it is the authors' ranking. The first 33 in the file give their result
  too (0.197 against 0.107 and 0.188 against 0.054), the last 27 do not. No sign that rig (P = 0.4), date (P = 0.07) or temperature (P = 0.12) explain the single flies.
- Second script, written another way: share 0.539 with 35 of 60 above one half; next disc after a minute away: the turning one in 31% (first script 35%); leaves
  at a start 27%, at a stop 52%; first against second day 0.82. Same picture.
