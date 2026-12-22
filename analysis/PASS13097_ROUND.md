# Pass 13097: the data choose the version with an up-type partner

Scripts `analysis/toe_pass13097.py`, `research/flavour_check/power_link.py`; test `tests/test_toe_pass13097.py`; paper v0.5.

## 1. Can the two versions be merged? Not through the induced Higgs field

Potential with soft terms: phi_11 = (B - A) v v'/(k S^2) for unequal trilinears, A m^2 v v'/(k^3 S^4) for equal ones (large S). So up masses ~ S^-2 or S^-4 where the partner version has S^-1.

Test with one shared S: up ~ S^-n, down ~ (S + mu + i[a]x)^-1, at 1e12 GeV, no running above, 5% extra errors, 4 numbers for 6 data.

| n | 0.75 | 1 | 1.25 | 1.5 | 1.75 | 2 | 2.5 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| chi2 | 0.6 | 0.2 | 13 | 61 | 116 | 181 | 303 | 356 | 582 |

Random down/CKM data, n = 1: 2 of 40 sets below 5, none as good as the real one (fewer starting points per set than for the real data, so this overstates the contrast somewhat).
**Result:** n = 2 with a shared S is excluded; a separate matrix for up quarks stays possible but predicts nothing. No hidden continuous family symmetry helps: the lepton cubic form at the symmetric point is preserved only by the overall scaling (control: the 3x3 determinant gives 17).

## 2. What fixes the vacuum values

Loop-driven negative squared mass: ln(M/S) = 7.09/kappa^2 (one family, equal soft masses and couplings, no gauge loops). From 2.4e18 GeV the fitted S = 1.5e17, 2.8e14, 5.3e11 GeV need kappa = 1.6, 0.9, 0.7. Large ratios from similar couplings; equal steps not explained.

## 3. Ladder stability

Linearised solutions: level n has n - 1 unstable directions (0, 1, 2, ...). Three families on three levels of one family-blind equation are excluded in the ladder approximation. A single solution with several poles (Blumhofer-Hutter) is not covered. Nothing sets 5/4. **This lead is mostly closed.**

## 4. Normalisations

At the symmetric point the seven Q have seven different discrete charges, so their kinetic matrix is diagonal: 7 positive numbers. For the nine lambda: one 3x3 block and six single entries, 15 real numbers. The values need the periods of the manifold; not computed. **Partly done.**

## 5. Reading

- W33 book to p. 4 (corrections, passes 373-385, contents): finite control and coding results, no physics input.
- Holonet pp. 22-25: its own evidence boundary (p. 24) says Standard Model descent and particle parameters are not established, against its abstract.
- Parallel f07b21f96: an isolated flat SO(10) vacuum with M_LQ/M_X = 0.0999, the ratio needed in Pass 13095 (parameters chosen for it). Now cited in the paper.
