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

RESULTS_12781_LEADING

## 3. Finite-field spin-2: F7 against the mod-3 repair
At fixed L, F5, F7 and F13 reach full stiffness rank with no extra terms (Pass 12780 addendum). The other track's higher-derivative repair over F3 reaches 113 of 126 at L = 4 and full rank at L = 5 with chosen weights. The trade-off is precise: ternary arithmetic costs counterterms and is not always repairable at fixed L, while other characteristics cost nothing. Carrying the Z3 as complex phases avoids the issue.

## 4. Shareable summary
A doc written for the other track and outside readers, "Colour filtering and caging in SM vertex codes", collects Passes 12777-12781: https://claude.ai/artifact/FcDngoGyHPPiYto94tqApj (private until shared by its owner).

## 5. Curvature defects cost caging: a 1/4 bound (`explore_pass12781_curvedcage.py`)
In the static realisation a link is caged iff its endpoints sit in different sectors. On a non-Eulerian triangulation the best achievable is a max-3-cut, and the cost is the minimum number of monochromatic (uncaged) links. Brute force over all 3^N labellings (octahedron, icosahedron, 60 random sphere triangulations up to N = 12):

- **The guess min = n_odd/2 is false.** The icosahedron has 12 odd vertices but needs only 3 uncaged links.
- **Proven lower bound: min uncaged >= ceil(n_odd/4).** An odd vertex has an odd neighbour cycle, which cannot be properly 2-coloured, so some monochromatic edge touches it. Each monochromatic edge xy touches at most four odd vertices: x, y and the apexes of its two triangles. The bound holds on all 62 cases and is tight on 36, including the icosahedron.
- **No geometry-independent upper bound.** One triangulation with 4 odd vertices needs 3 uncaged links. The cost depends on where the non-Z3 curvature defects sit: clustered defects share links, isolated ones do not.
- **Physical reading:** Z3-curved (Eulerian) geometries cage completely; each uncaged link absorbs at most four deficit-pi/3 defects.

## 6. Z3 curvature beyond 2D: only prisms, never equilateral simplices
A regular d-simplex has dihedral angle arccos(1/d). Niven's theorem allows a rational multiple of pi to have rational cosine only for cosine 0, +-1/2, +-1, so arccos(1/d)/pi is irrational for every d >= 3.

- **d = 2 is the only dimension where equilateral geometry has finite-order holonomy.** Every equilateral deficit in d >= 3 gives infinite-order holonomy, a general version of the other track's curved-hinge observation.
- **Layered prism complexes** (2D triangulation x interval) carry Z3-quantised curvature on vertical edges exactly when each spatial slice is Eulerian. Z3 curvature in 3D is therefore foliated (CDT-like), and the 2D Brownian-map result applies slice by slice.

## 7. RPV flavour structure in the three-generation code (`explore_pass12781_rpvflavour.py`)
We checked all gauge-neutral L_i Q_j d^c_k and L_i L_j e^c_k monomials in the [[45,3,3]] code against all 8 c-weighted check rows:

- **Only flavour-diagonal couplings are allowed:** (i,j,k) in {(0,0,0), (1,1,1), (2,2,2)} for both LQd and LLe.
- **Each is dressed by its own generation's right-handed neutrino:** N-power vectors (1,0,0)/(2,0,0), (0,1,0)/(0,2,0), (0,0,1)/(0,0,2).
- **LLe vanishes identically.** The superpotential coupling lambda_ijk L_i L_j e^c_k is antisymmetric in i, j, so the allowed i = j entries are zero.
- **The RPV neutrino mass is diagonal and b-dominated.** m_nu^{ij} ~ sum_k lambda'_ikk lambda'_jkk m_{d_k}^2 = diag(lambda'_111^2 m_d^2, lambda'_222^2 m_s^2, lambda'_333^2 m_b^2). With a common nu^c VEV the nu_tau entry dominates by (m_b/m_s)^2 ~ 2000.
- **Prediction, combined with the Pass 12780 coincidence:** a nu_tau-only RPV contribution of seesaw size, carrying no mixing. All lepton mixing comes from the seesaw, and the tau diagonal entry has an extra non-aligned piece. RPV alone gives m2/m3 ~ 5e-4 against ~0.17 observed, consistent with (not evidence for) the two-contribution picture.
