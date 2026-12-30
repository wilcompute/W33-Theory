# Pass 13150 (Claude track)

- sum: ball of n texts by distance |y| (psi(x)^2 + 4 psi(mid)^2 + psi(y)^2)/6 (straight path, Simpson). Strength = slope of cut pairs against R r^2/30. Seed 1 alone gave 1.05 and looked perfect; seeds 2 to 4 did not. Known parts of the excess: density of texts 1 to 1.5 per cent too high where R > 0 (about 4 per cent in curvature), partners per text fall by .03 to .07 per unit R. smooth: same balls in the smooth space. Runs with amplitude .1 and .25 used balls up to 240 texts only (1.20, 1.23 and 1.24).
- greed: goal (cut pairs of a text with partners)/(texts inside)^(2/3), Metropolis with weight 3, 60000 tries; soft hold on the number of pairs was overcome.
- round: full second variation, checked against finite differences (error 1.7e-8, falling as step squared). Order of texts in the prism cut breaks the symmetry of the 600-cell. 80 texts: rest state not finished in time.
- glow: finite elements on the block hole, state of least energy for an even clock, texts with N > 0 kept.
- grow: at size 1.05 no slow solution exists because the block world rests at a slightly larger size.
- both: flat sets are placements in a box; the winding of pairs round the box is taken from the hidden drawing.
- Parallel commits: none after 1415374e7 at the time of writing.
