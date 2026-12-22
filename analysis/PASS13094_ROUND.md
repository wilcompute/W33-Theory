# Pass 13094: the five follow-ups. Tian-Yau cannot host the flavour model; no link assignment repairs the couplings; duality cannot enforce the 2 pi charges

Scripts `analysis/toe_pass13094.py`, `research/flavour_check/modular_step.py`; data `data/toe_pass13094.json`, `modular_step.json`; test `tests/test_toe_pass13094.py`. Paper `papers/toe` v0.2, author Wil Dahn.

## 1. The contradiction between couplings and flavour

One B-L link (5 charge units), one SU(2) and one SU(3) link, sizes from {4, 9, 12, 13, 26, 27, 36, 40, 45}: best worst-case miss 19% (old assignment 22%). Random sets of nine numbers do as well in 98% of 4000 trials. 1/alpha_3 lies between 27 and 34.5 from 1e12 to 3e17 GeV, so colour links of 26 or 27 states (43-45) are excluded. **Decision: keep flavour, drop the hypercharge link.** The coupling values are now unexplained.

**Stronger result from the parallel track** (83fdcba7a, `matter.md`): at one loop F = 1/alpha_Y - 1/alpha_2 - (2/3)/alpha_3 is blind to every partner, whatever its mass. The three link values can then meet only near 9e19 GeV, above the Planck mass. Rederived from the quantum numbers in `toe_pass13094_plane.py`: 8.8e19 GeV (theirs 8.65e19; the inputs differ slightly). They also show that three split vectorlike tens cannot repair it at 3e16 GeV.

## 2. The 2 pi model

| eps at tau = i | step | chi2 |
|---|---|---|
| q = exp(-2 pi) | 6.283 | 3.19 |
| Delta (weight 12) | 6.328 | 8.82 |
| (eta(2tau)/eta(tau))^24 = 2^-9 | 6.238 | 4.09 |
| level 3 | 6.261 | 2.81 |
| level 5 | 6.272 | 2.79 |

The last three all equal q up to small corrections, so their fits are not separate evidence.

**Proposition.** A modular form of SL(2,Z) with a character can be forced to vanish as q^nu only for nu < 1. Proof: the character fixes nu mod 1; for nu >= 1 the weight is k >= 12 nu, and eta^(24 nu0) times an Eisenstein series of weight k - 12 nu0 >= 12 has the same weight and character but lower order.
So duality explains T = 1 but not the charges 1 and 2; a gauged shift explains the charges but not T = 1. No mechanism known.

## 3. Class A re-examined: closed

For every Z3 Wilson line keeping SU(2)L x SU(2)R (243 cases with the bundle shifts):

| D partner matrix | lepton partner matrix | cases |
|---|---|---|
| antisymmetric | zero | 54 |
| one entry per row | symmetric | 108 |
| symmetric | symmetric | 54 |
| zero | zero | 27 |

An antisymmetric M_D never comes with massive lepton partners. Proof in the paper. Leading order only.

## 4. The up-type partner

Not in the 27. Passes 13027-28 already closed the neutral bulk 45 and the three-plane route. With item 3, **Tian-Yau is dropped as the home of the flavour model**; it stays as an existence proof for three families.

## 5. Reading

couplings_from_geometry pp. 16-41 of 62. Useful: Delta(54) with generalised CP gives delta_CP = 0 or pi (p. 39), the same prediction as our draft by another route; exact baryon number and a massless exotic triplet in class A (p. 29), consistent with item 3; repeated evidence that one fixed-point torus cannot give a three-level hierarchy (pp. 21, 40).

Parallel commits a2848c957 and 45fbf44a5: the repaired rank-five bundle is stable for a suitable Kaehler class (now cited); matter energy selects 4-point and then 7-point sets on the 40-point geometry; a lattice scalar has an exact Hamiltonian bracket but the spatial generators do not close.

Also 83fdcba7a: four of the seven selected directions suffice for full control of two qutrits; heavy messengers above 1e6 GeV cannot produce the kinetic-mixing change our common-bath history needs (short by a factor of 38); the exact closure of the lattice shifts contains links across the whole ring.

The flavour draft now states the baryogenesis problem (needs about 50 times our particle's coupling).

## Status

Not a theory of everything. Two routes closed, one choice made.
