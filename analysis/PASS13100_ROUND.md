# Pass 13100: how the vacuum settles, with computed couplings; one clean prediction made and excluded

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

Scripts `analysis/toe_pass13100_{vacuum,scan,ideas}.py`, `research/flavour_check/half_ratio.py`; test `tests/test_toe_pass13100.py`; paper v0.8.

## 1. Vacuum values from loops at the symmetric Tian-Yau point
- Normalised cubic couplings by Monte Carlo. Control: quintic 1.561 +- 0.008, exact 1.5553. Tian-Yau: largest 0.84 in each sector (sizes agree with the exact ring to 8%).
- Flow of all soft masses (9 lambda, 7 Q, 7 Q^c), Y = sqrt2 g k, g = 0.61. Normalisation sqrt2 g taken from the orbifold case.
- **Equal starting masses:** directions condense at ln(M_Pl/S) = 10.8, 11.9, 12.8. Needed 2.8, 9.1, 15.3. Wrong.
- With a gaugino mass of half the scalar mass nothing condenses before ln = 24.
- **Random starting masses (0 to 2, 800 cases):** median steps 2.2 and 3.1; 13% span more than 12.3; 1.8% lie within 20% of the two needed steps. So large hierarchies of vacuum values are natural.
- **But partner masses do not follow.** A coordinate direction gives mass to 5 to 7 of the seven down-type partners at once. Three separate scales for the three lightest: 1.4%. Within 20% of the fitted steps: 0 of 800.
- Not included: mirrors, D- and F-flatness, gauge-charged directions, changing couplings.

## 2. Distance between the three points
On a long torus ln M is linear in the distance between singular fibres, with slope (2 pi/12) x integer (checked at 1099 places, deviation below 1e-5). A step 2 pi therefore needs integer x distance = 12. The distance is free, so this explains no step. It is the only place so far where 2 pi enters by itself.

## 3. Down partners on the same three fibres: excluded
Where 2P = O the flux bundle has order two on the fibre. With that bundle as spin twist, a 10 on this fibre has one D, one D^c and no doublet. Three such fibres give three D at the same points as the three U. B-L charges 2/3 and 4/3 give M_D/M_U = 1/2 at each point, for any metric (up to equal normalisation of bulk and curve modes).
**Data:** the fit needs 1.0e-4. chi2 = 20 at 2e-4, 2548 at 1e-3, 7688 at 1/2 (best of 6 starts). The idea fails, and it also gives no lepton partners.

## 4. Light adjoints and unification
chi(O_S) = 1 forces q = p_g, so every surface with an adjoint mass field also has a second adjoint. They cannot be removed by the choice of surface. If both sit at 3e14 GeV (superfields): M_X = 1.9e17, M_LQ = 1.1e15 GeV, 1/alpha = 35. Proton decay is then slower, but the two heavy masses still differ by a factor 170. Two masses fitted to three couplings: no test.

## 5. Second step
chi2 against M_3: flat below 1e11 GeV (1.2), 2.8 at 6e11, 4.3 at 8e11, 6.3 at 1e12. Upper limit about 9e11 GeV (Delta chi2 = 4), no lower limit. Masses and mixings cannot measure the second step; only the running couplings feel M_3 (0.7 units of 1/alpha_3 between 1e9 and 6e11 GeV).

## Parallel commit fb2a609fb
matter.md confirms the elliptic-surface result of Pass 13099 and sharpens it: the three masses can be prescribed freely, so the surface alone predicts none. It also gives a second mass mechanism on dP8 (Higgs field with a pole).
