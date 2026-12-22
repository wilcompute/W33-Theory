# Pass 13095: Tian-Yau is back for the down quarks and leptons, with a different bundle

Scripts `toe_pass13095_swap.py`, `_index.py`, `_unify.py`, `research/flavour_check/ladder_step.py`; test `tests/test_toe_pass13095.py`; paper v0.3.

**Correction to Pass 13094.** It dropped Tian-Yau for flavour. The no-go holds only for three line bundles. The tangent bundle (Greene, Kirklin, Miron, Ross 1986) escapes it.

## 1. Swap parity on the tangent bundle

Exchange of the two P3 factors inverts the Z3 generator, so it maps Q to Q^c and lambda to itself. The 27^3 form is totally symmetric. Hence singlets even under the swap give symmetric M_D, odd ones antisymmetric, and odd ones do not couple two lepton partners of equal parity. This is the pattern M_D = S + i[a]x with a absent from M_Delta.

Exact couplings from the Jacobian ring mod 997, two random symmetric manifolds (controls: 9 + 7 + 7 deformations, one-dimensional top degree, functional kills every generator):

| | even | odd |
|---|---|---|
| lambda | 6 | 3 |
| independent 7x7 M_D | 6 symmetric, rank 7 | 3 antisymmetric, rank 6 |
| mirror lambda | 3 | 3 |
| net lepton families | **3** | **0** |

So three light lepton families are all even if the mirrors get parity-conserving masses.
**Not shown:** vacuum values, hierarchy of S, the factor 3 in M_Delta (geometry-dependent here), up-type partner (not in the 27).

## 2. Force strengths with the same particles

No link targets. SO(10) gauge bosons at M_X = 1.4e16 and M_LQ = 1.4e15 GeV give exact one-loop unification, 1/alpha = 34, tau(p) about 2e36 yr. Two masses, two conditions: not a test. A shift of one unit changes tau by up to about 100. Scalars neglected. The common value is unexplained.

## 3. E6 repair of the link values

Parallel track: 4b23c11ef needs masses spread by at least 41 each way; 69a9dfb37 and 02ecb2a21 exclude it with actual E6 vacuum fields and with near-degenerate scalars in the supplied sector. Closed for that sector. Item 2 replaces it.

## 4. Scale ladder for the 2 pi step

Discrete scale invariance gives equal steps without charges. Efimov: s0 = 1.006238, step 6.2442, chi2 3.58 (2 pi: 3.19; +-0.05: 6.9). Room for 2.35 steps between 1e12 GeV and the reduced Planck mass. Analogy only: the Efimov ratio is for non-relativistic binding energies, and the value was found after seeing the data.

## 5. Reading

couplings_from_geometry finished (62 pp.). Its headline (40/27/26 links give the three couplings) needs Standard Model running to 1e16 GeV and is incompatible with our partners (13093-94). Its reference list (p. 62) names the 1986 papers that led to item 1. W33 and Holonet books: not started this round.
Parallel: 32932ee82, 69a9dfb37, 02ecb2a21 (tetrahedron, Csaszar and Szilassi surfaces; a Hamiltonian from the Witt algebra with one zero-energy state at each allowed genus). Mathematics, no direct input to the paper.
