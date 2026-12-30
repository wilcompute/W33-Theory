# Pass 13143 (Claude track)

- expand: torus 4^3. Births over all loops up to 7; deaths by contraction. Single moves only, no combined re-dealing. End 433, 434, 435 of 448.
- charge: Bloch blocks, carriers at their centres, 12 Gauss points per axis with cubic crowding, one octant (four octants and y-z exchange checked equal at one random point). First version covered 4 of 8 octants, slope .017 (files _6, _8 not kept). Slope .0341 .0339 .0339 .0343 .0326; the last shows the grid limit. Constant .0793 (+-.0004). The constant depends on the choice where a trio or family feels the field (centre).
- matter: constituent masses for light quarks, one loop, W without floor constant; Planck length for the floor unit. 11.99 = sum of squared charges needed with one mass for all: not used, a coincidence until shown otherwise.
- wishes.cpp: 1000 texts, T 1.2 to .15, two seeds; L = .02 .05 .1 .3 1; one run each at 2000 and 4000. Heat test L = 0, 250-300 sweeps, 450 for the cooled ones. Runs at T >= 2.2 did not finish and are not used; they were collapsing.
- count: hollow sizes 4, 5, 6 cells (radius 1.55, 1.95, 2.35; m R about 4.8). Table = size 6, means over 4, 8, 4 levels. The lowest four split by .124, .131, .043 (in units of 1/R): not yet a clean trend.
- gaps: exact pair table for neighbours and next neighbours, zero beyond (checked only that next neighbours are mostly 0). Two gap problem at total momentum zero, 6^3 and 8^3 cells; t = .02 .1 .3. At t = .3 in A15 the pair is at best weakly bound.
- Known: Fendley-Schoutens-de Boer models, clique homology hardness, induced charge, dynamical triangulation phases, Kaehler-Dirac copies.
- No parallel commits since 37ecda5b4.
