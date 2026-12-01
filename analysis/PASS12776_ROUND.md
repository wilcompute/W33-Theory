# Pass 12776 round (Claude track)

## 1. The balanced SM code can be made local (`explore_pass12776_gadget*.py`)
The other track's fifth check r has weight 14. Split it into pieces joined by a chain of ancilla qutrits: checks r_1 + y_1, r_2 - y_1 + y_2, ..., r_m - y_{m-1}. Their sum is still r, and k = 1 is kept.

| largest piece | ancillas | random partitions balanced | deconfined | best g_m/J | largest X check | largest Z check |
|---|---|---|---|---|---|---|
| 7 | 1 | 61/61 | all | 12-29.1 | 8 | 5 |
| 5 | 2 | 61/61 | all | 16-29.1 | 8 | 5 |
| 4 | 3 | 47/61 (13 become (4,3)) | all | 58.2 | 8 | 5 |
| 3 | 4 | 46/61 (15 become (4,3)) | all | 29.1 | 8 | 6 |

With pieces of 7 or fewer sites, the largest X check is 8, the same weight as the original sign-bit checks. The 14-body problem is therefore gone.

**Keeping the holomorphic invariants.** r vanishes on site 0, and the four holomorphic logicals have nonzero r-overlap on {13,14}, {1,12,14}, {3,10,14} and {6,7,14}. Every piece must annihilate each of these logicals, so all 8 sites {1,3,6,7,10,12,13,14} must sit in one piece. The minimal split that keeps all four invariants at weight 3 is therefore **8+6** (no 7+7, 5+5+4 or 4+4+3+3 split works, confirmed by search). The 8+6 split gives:
- 16 qutrits, (dA, dB) = (3, 3), C_m = 4
- g_m/J between 16 and 29.1
- all 4 holomorphic invariants as weight-3 logicals
- largest X check 9, largest Z check 5

This is an SM-labelled, balanced, deconfined vertex code whose checks are as local as the original ones, to within one site.

## 2. Width-3 Potts diagnostics (`explore_pass12776_potts.py`)
| torus | V | g*/J | steepness | order-parameter jump | chi/V |
|---|---|---|---|---|---|
| 2x4 | 8 | 2.390 | 0.359 | 0.083 | 0.413 |
| 2x5 | 10 | 2.404 | 0.356 | 0.078 | 0.387 |
| 2x6 | 12 | 2.410 | 0.352 | 0.076 | 0.377 |
| 3x3 | 9 | 2.559 | 0.369 | 0.082 | 0.412 |
| 3x4 | 12 | 2.614 | 0.353 | 0.078 | 0.389 |

At fixed width, all three sharpness measures fall slightly as V grows. There is no first-order signature up to 12 sites, so the literature's first-order 2D transition must be weak, with a correlation length longer than about 4 sites. The 3x5 run (Pass 12775 job) was still running when this round was committed.

## 3. Exact single-vertex couplings (`explore_pass12776_vertex_exact.py`, `_restricted.py`, `_round.py`)
For the matter term, the problem reduces exactly to cosets F_3^15 / rowspace(S_A): 3^10 cosets for the balanced code, 3^11 for the original. The lowest level in each translation-momentum sector gives g_m(g). For J, use the exact 27-state problem on one hopping support with doubled penalties.

**Balanced code.** The exact g_m/J stays at or above 8.96 for all g/Delta from 0.05 to 0.5. In the like-for-like (restricted) estimate the minimum is 3.66, still above 2.61. The code is deconfined nonperturbatively.

**Original SM code.**
- Exact g_m exceeds perturbation theory by up to 20x near g/Delta = 0.25. On a single logical's own support the enhancement is only up to 2.7x; the rest comes from excursions onto other sites.
- Crossing of the band g*/J = 2.36-2.61:

| estimate | C_J = 1/4 | C_J = 1 |
|---|---|---|
| perturbative | 0.31 | 0.44-0.45 |
| restricted (like for like) | 0.25-0.26 | 0.40-0.42 |
| full (lower bound) | 0.19 | 0.24 |

**Correction to Pass 12773.** Pass 12773 said the topological regime needs g/Delta >~ 0.3-0.4. Nonperturbatively the threshold is g/Delta ~ 0.2-0.4. At that point g_m ~ 0.01 Delta, so the vertex still encodes. The SM code is not confined to the Higgs side; it needs moderate g/Delta.

## 4. The 0.5 transfer ceiling explained (`explore_pass12776_lowdin.py`, `_isolate.py`)
Use the exact Brillouin-Wigner effective Hamiltonian on all 243 flat configurations (block CG on the 531441-dim space).
- The detuning is exactly eps = 0, and t_ab = -1.141e-3.
- f_a couples with nearly equal strength (|t| ~ 1.14e-3) to b and to 5 off-resonant flat states: the vacuum, detuned -0.0123, and 4 others detuned +0.006 to +0.009.
- The resulting maximum transfer is 0.565, matching the measured 0.52-0.56.
- The resonant cluster on its own would transfer 0.985.

**Correction to Pass 12774.** The "6 decoupled pairs" picture came from truncating to the 12 multiplet states; the pair is not isolated.

Adding diagonal single-qutrit phase fields (lambda = -0.02 on link values; no two-qutrit cost) detunes the off-resonant partners:
- 2 fields: 0.935 transfer at t = 1578, about 2.5e5 two-qutrit gates at dt = 0.2
- 4 fields: 0.982 transfer, about 2.6e5 gates

For comparison, Ramsey costs 6.7e5 and the Pass 12775 bare transfer 3.2e5.

## 5. The baryon operator has exactly the portal's coefficient (`explore_pass12776_coeff.py`)
- In the untwisted code and under every twist, every gauge-neutral holomorphic weight-3 logical has hopping coefficient C = 1/3 exactly, syndrome pattern (1,3,4) and K/J = 169/32.
- Under the colour twists, C(d^c d^c u^c N)/C(L Q d^c N) = 1 exactly. Equal code-level coefficients put both operators at the same scale.
- p -> pi+ N with tau > 3.9e32 yr gives Lambda_uddN > 1.2e15 GeV (W0 = 0.1 GeV^2, unit coefficient), consistent with arXiv:2306.12578. A colour-twisted code therefore makes the L Q d^c N portal unobservable.
- The untwisted code has no d^c d^c u^c N logical. **The colour-sign checks are what forbid the Delta B = 1 operator.**

**Correction to Pass 12775.** Pass 12775 gave O_uddN the s-pattern (2,3,3). In the twisted code it is (1,3,4).

## Corrections
- Pass 12773: the "g/Delta >~ 0.3-0.4" threshold is perturbative; the nonperturbative threshold is 0.2-0.4 (section 3).
- Pass 12774: the 12-fold multiplet is not 6 decoupled pairs (section 4).
- Pass 12775: O_uddN has s-pattern (1,3,4) in the twisted code, not (2,3,3) (section 5).

> Corrected in Pass 12777: class-sum C_J -- the balanced 15-qutrit code is not deconfined (R = 0.98), the original code never reaches the band (section 3 crossover withdrawn), gadget deconfinement holds for pieces <= 5 and for the 8+6 split (R = 6.04).
