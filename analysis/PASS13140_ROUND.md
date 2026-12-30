# Pass 13140 (Claude track)

- closed: rule tables of 13139 (4-6 letters) grown to the end. 18 rules: 5880 texts, 33000 tetrahedra; 20: 6600, 36600; 31: 12360, 69000. Euler 0, greedy building order proves S^3, symmetry group exactly 14400 (upper bound: all flag placements tested to 700 steps; lower bound: orbit of a flag under 6 full symmetries). 120-orbit = 600-cell. 19 rules: exponential growth. Corrects 13139 "may be slightly curved" and the label "stuck". Prior art: {3,3,5} and Frank-Kasper phases (Sadoc, Mosseri, Nelson, Kleman).
- defect/meet: 4^3 cells of Z and A15, 2-3 and 3-2 moves only, cooling .55 -> .12, 120000 trials. A first run started at 1.6 melted the space and is not used. Two extras: 28 runs, lowest 10 (once) and 16 (once), 18 (once). Extra+gap 28 runs, never 0.
- spin: speeds .86603/.31839/.18905. Slab n x n x 1. Bare 1/r (g = .4) failed: scatter larger than the splitting; soft well g 1.2, r0 1.5, m 1.3 agrees with plane wave Dirac to .003 (n=8), .0017 (n=12).
- speed: Fourier mixing spread <= 1e-7, corrections k^2. portions: brute force up to N = 14.
- Parallel be243d648 (L579-L601) and 37ecda5b4 (L602-L628) kept; their L602, L603 treat oscillator defects on A15, a different defect notion.
