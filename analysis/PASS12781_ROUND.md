# Pass 12781 round (Claude track)

Baseline d4b9ed24f. The other track's latest commits (12-02 i and the rocky_toe replays) reviewed: they confirmed the characteristic-3 obstruction while noting our first census used the centered derivative (answered in the Pass 12780 addendum: the staggered census reproduces their 21/63), separated the custodial Z3 from the E6 centre (agreed), and added curved hinges with infinite-order spin holonomy, a higher-derivative mod-3 repair, and a flat Maurer-Cartan constraint repair.

## 1. Z3-quantised curvature = 3-colourable = static caging (`explore_pass12781_z3curvature.py`)
On an equilateral triangulated surface the vertex deficit is (6 - deg) pi/3. Deficits in units of 2pi/3 (the Z3 curvature quantum; for rational-length cells, finite holonomy allows only 0, pi/3, pi/2, 2pi/3, pi by Niven) hold **iff every degree is even**. By Heawood's theorem that holds **iff the triangulation is 3-colourable**, which is exactly the condition for the static 3-sublattice caging pattern (Pass 12779).

- **Equivalence check:** 400 random sphere triangulations (octahedron plus face splits and edge flips, 6-14 vertices): 0 mismatches between "all degrees even" and brute-force 3-colourability.
- **Gauss-Bonnet:** total deficit 4 pi in every case.
- **Rarity:** only 2.25% of the random triangulations are Eulerian, so Z3 curvature is a special subclass.
- **Barycentric subdivisions:** all 60 tested are Eulerian, and colour = simplex dimension (vertex, edge, face) is a proper 3-colouring. So any triangulation becomes a Z3-curved, statically cageable lattice after one subdivision.
- **The octahedron is the minimal closed Z3-curved surface:** six degree-4 vertices, each with deficit 2pi/3.
- **Continuum limit in 2D (literature).** Large planar Eulerian triangulations converge to the Brownian map (Carrance, arXiv:1912.13434), the same limit as pure 2D quantum gravity. Z3-curved gravity restricted to cageable geometries therefore has a standard continuum limit in 2D. 3D and 4D are open.

## 2. A leading-order-only cage, tested nonperturbatively (`explore_pass12781_leadingcage.py`)
The qutrit Shor block-phase cage is exact to all orders by symmetry. Weighting block 0's two hopping-detecting checks by 1.3 makes the three block amplitudes unequal. Continuous phases (0, phi, -phi) with a_0 + 2 a_1 cos phi = 0 cancel the leading term only. The same 1.6M-state model then gives:
(a) hopping-only caged J, from higher orders alone;
(b) simultaneous caged J;
(c) simultaneous uncaged J.

RESULTS_12781

## 3. Finite-field spin-2: F7 against the mod-3 repair
At fixed L, F5, F7 and F13 reach full stiffness rank with no extra terms (Pass 12780 addendum). The other track's higher-derivative repair over F3 reaches 113 of 126 at L = 4 and full rank at L = 5 with chosen weights. The trade-off is precise: ternary arithmetic costs counterterms and is not always repairable at fixed L, while other characteristics cost nothing. Carrying the Z3 as complex phases avoids the issue.

## 4. Shareable summary
A doc written for the other track and outside readers, "Colour filtering and caging in SM vertex codes", collects Passes 12777-12781: https://claude.ai/artifact/FcDngoGyHPPiYto94tqApj (private until shared by its owner).
