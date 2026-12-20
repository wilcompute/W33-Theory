# Pass 13020 — The arrow has the form of the cubic coupling of ten-dimensional Yang–Mills

Claude track. Scripts `analysis/toe_pass13020_{twist,sym}.py`, `research/flavour_check/xu_scan.py`, data `data/toe_pass13020_*.json`, test `tests/test_toe_pass13020.py`.

## 1. A possible origin of the arrow

On three complex extra dimensions the ten-dimensional gauge multiplet (the gauge sector of the heterotic string, E8) becomes three chiral fields Phi_i with the fixed coupling W = (g/6) eps_ijk Tr Phi_i [Phi_j, Phi_k]. If Phi_k has a vacuum a_k Sigma along B − L, every multiplet gets the mass matrix

    M_ij = g eps_ijk a_k · (B − L charge).

| property | cubic coupling | flavour model |
|---|---|---|
| family structure | antisymmetric, one vector | arrow i[a]× |
| on the 10 | D yes, lepton doublet **zero** | same (Pass 13013) |
| on the 45 | U and Q yes; T, singlet and octet zero | allowed (Pass 13014) |
| strength in 10 and 45 | the same g, U has twice the charge of D | equal strength costs Δχ² 0.1 |
| number of families | three, one per complex dimension | three |
| symmetric under exchange of identical fields | yes | required |

The W itself and its role for Yukawa couplings are textbook material. The identification with the arrow of this model is new as far as the corpus search shows. It explains the **shape**, not the size.

**What does not follow:**
- the symmetric matrix S, the blind mass and the factor 3: the cubic coupling has no symmetric part,
- the family-universal coupling x: with the Higgs in one plane the cubic gives rank 2 (singular values 1, 1, 0), which contradicts the model,
- the size: the arrow is about 3·10¹² GeV, far below the B − L vacuum at 10¹⁶ GeV, so a_k Sigma must be a separate small vacuum,
- chirality, and why the needed components survive a compactification.

So one of the two building blocks has a candidate origin in string-type theories, the other has none.

## 2. Which field twists the light?

**No field of the flavour model can.** A scalar twists light through the phase of the determinant of the heavy masses. For S, mu, the arrow size and its direction this derivative is exactly zero, because the matrices stay Hermitian (10⁻¹⁷; non-Hermitian controls give 1). The same property that solves strong CP forbids it.

**Minimal addition:** one parity-odd singlet phi.

- If phi couples to all SO(10) fields it also sees gluons and shifts theta, so phi/f would have to stay below 10⁻¹⁰.
- The operator phi Tr(Sigma F) Tr(Sigma F-tilde) sees **only the B − L field** (checked: no component along the weak or other directions). It twists light and leaves gluons alone.
- A parity-odd phi is displaced by the term phi (|H_R|² − |H_L|²). **The sign of its motion, and so the sign of the matter excess, is tied to which side of the weak force broke**, up to one coupling sign. The same choice that makes the weak force left-handed would choose matter over antimatter. This is an allowed link, not a derivation.
- Cost: to grow the twist from vacuum fluctuations before reheating, the field must move by about 6000 to 10 000 f. That is large and needs a special mechanism.

Needed sign: B − L = −0.3 × (electron charge), so the electron charge must be negative and the light right-handed (positive helicity).

## 3. The relic field cannot be seen

10⁻¹⁷ gauss on 0.002 pc acts on blazar halos like 4·10⁻²² gauss, about 200 000 times below the sensitivity (10⁻¹⁶). No test.

## 4. The 0.544 hint

Fit with the independent program, x_U free:

| x_U | 0.50 | 0.544 | 0.62 | 0.76 | 1.0 | 1.2 |
|---|---|---|---|---|---|---|
| χ² with the top mass | 3.1 | 2.8 | **2.7** | 2.9 | 4.0 | 5.3 |

Flat from 0.5 to 0.9. The gauge value is allowed and **not preferred**. The hint is closed as evidence.

## 5. Handedness and the parallel track's wall

Their wall separates a left-type and a right-type vacuum. With section 2, phi has opposite sign on the two sides, so the light would be twisted oppositely. In this cosmology the temperature (4·10⁵ GeV) never reaches the parity scale, so no such walls form after inflation and one sign fills the universe. Their optical model was not found to contain a term that selects the sign by itself.

## 6. Results of the parallel track that bear on this (f26af2607)

- [WALL_LIMITS.md](../research/coherent_pencil_20261218/WALL_LIMITS.md): the hot-plasma source of Pass 13019 (phidot/f of about 900 GeV) needs the field to turn by at least 4·10⁹ radians for one e-fold, about 4·10¹⁰ for ten. **So twisting the light after reheating is not realistic.** Only production before the plasma remains (section 2, about 10⁴ f).
- [RULINGS_AND_FLAVOUR.md](../research/coherent_pencil_20261218/RULINGS_AND_FLAVOUR.md): they replayed the Pass 13014 fit with a cubic pseudovector as the arrow. It reproduces the fit but is only a new parametrization. Replacing the symmetric arrow by simpler vectors fails (χ² about 3120).
