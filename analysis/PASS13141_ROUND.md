# Pass 13141 (Claude track)

- universes.cpp: C++ rewrite of the 13139 search. Controls: 12-rule world flat, 5880/33000, 12360/69000 reproduced. Three of the older Python tables (20, 26, 33 rules) do not replay because they lack rules in the C++ order; the 6600 world was found again independently. First versions had a bug (lost apex) and gave no smooth world.
- symmetry: every closed size checked: Euler 0, S^3 by building order, exact group order (14400: 120,5880,6600,12360; 576: 168; 240: 194,226,268,406; 120: 148; 100: 125). One table per size.
- bound proof: same-letter families are exchangeable because the growth is forced and S^3 is simply connected; an automorphism is fixed by the image of one ordered family; finite groups on S^3 are orthogonal (geometrization); non-axial finite subgroups of O(4) have order <= 14400. Kinds of families <= rules since each kind gives its own (trio, letter behind).
- open worlds: ball exponents at the largest radius 2.96, 3.07, 3.10, 3.04 (12, 17, 28, 37 rules); ratios per step 2.77 (23 rules), 3.68 (20 rules).
- notes: levels l=0..5 exact; ratio to l(l+2) falls to .87 at l=5 (floor effect). Quotients by 2I: 49 and 55 texts; first group 13 = 1+3+5+4 after lattice splitting.
- copies: splitting/k .00095 at k=.4, .00003 at .1. Light: +-k twice, two near-static.
- shares: spread 0 with complex circulants; without arrow .167 (Z3), 0 for Z2 and Z2xZ2; all turnings equal does not help.
- jumps: T .75 (gap, extra), cycles .80 to .45 (both), price 4 per squared deviation. No detailed balance claimed.
- Parallel tracks read: 37ecda5b4 (L602-L628) and be243d648 (L579-L601) reports; L603, L616 cited.
