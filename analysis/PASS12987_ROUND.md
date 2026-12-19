# Pass 12987 — The dangerous neutron term decouples; a flux-3 sphere forbids the universal mass and fixes the form of the partner masses

> **Updated by Pass 12988.** The three-point arrangement of §3 with parity is excluded by |V_ub|. The gaugino sketch of §4 fails in gauged supergravity (R-flux at most 1). The decoupling rate of §1 is now confirmed at two loops.

Claude track. Script: `analysis/toe_pass12987_sphere.py`. Data: `data/toe_pass12987_sphere.json`. Test: `tests/test_toe_pass12987.py`.

## 1. The coefficient c of Pass 12986 (item 1)

**Argument.** Above v′ parity is exact, up to corrections of order v′²/M². Below the second partner, the only flavour objects are one vector u (the light partner's coupling, A = uu†) and Hermitian matrices C proportional to 1/M. Any correction to a light-quark mass matrix linear in C is Y = αC + βAC + γCA + δACA with real coefficients. Since ACA = ⟨u|C|u⟩A, **det Y is real to all loop orders.** So θ̄ is suppressed by the mass of the second partner.

**Checks.**
- 2000 random cases: |Im det/det| < 10⁻¹¹. With two different vectors (control): 0.23.
- Two-loop integral of [arXiv:2610.39697](https://arxiv.org/abs/2610.39697): its dependence on a heavy partner mass dies away as a power and leaves no logarithm. The fitted power is between 1 and 1.7, weaker than the 2 expected, so the rate is not confirmed.

**Estimate.** Second partners lie at ~900 v′ (up) and ~5000 v′ (down). With quadratic decoupling |d_n| ~ 2·10⁻²⁹ e·cm (x_d = 1) or 10⁻³⁰ (x_d = 0.3). With only linear decoupling, ~10⁻²⁸.

**This replaces the 10⁻²⁵·c of Pass 12986**, whose mass functions did not decouple. An EDM above ~10⁻²⁷ would again count against the model. Corrections to the universal coupling (Pass 12985, §2) are then the larger effect. The argument assumes one light partner per sector and no CP phases in the Higgs sector. No three-loop integral was computed.

## 2. Sphere with flux 3 (items 3 and 4)

The three zero modes are v(z) = (1, √2 z, z²)/(1+|z|²), one SO(3) vector.

1. **They are null vectors:** v·v = 0 at every point (checked to 10⁻¹⁶).
2. **A mass located at points gives M = Σ m_A v_A v_Aᵀ**, one rank-one term per point. This is the form assumed in Pass 12985.
3. **The universal mass is absent.** It would be proportional to v·v = 0. In the bulk a mass term is forbidden because the 6D fermion is chiral.
4. **Propagation over the sphere does not spoil this** (checked to 10⁻¹⁵). Terms nonlinear in the point masses are not covered.

**This answers the main problem of Pass 12986**, where no 4D symmetry could forbid the universal mass. The directions are now positions of points, not minima of a potential.

## 3. Do three points fit the quarks?

| arrangement | relative to no parity |
|---|---|
| three points on a mirror circle (parity kept), no CP phase | 0.11 |
| same, plus an SO(10)-adjoint term for CP | 0.045 |
| three points anywhere (parity broken by the arrangement) | 0.19 |
| free directions (Pass 12985) | 0.29 |

**Parity costs something here.** It is kept only if the points lie on a mirror circle, which makes the matrices real, so CP violation needs a separate source. The Cabibbo angle again tends to be low (0.08–0.17). The ratios of the point masses remain inputs.

## 4. A possible gauge origin of the universal coupling (sketch, not a model)

In a 6D supersymmetric SO(10) theory with flux 3 felt by the R-symmetry and by the matter field:

| field | flux | 4D result |
|---|---|---|
| gaugino (45) | 3 | three 45s, one SO(3) vector: **the up-type partners** |
| matter fermion (16) | 3 | three families |
| matter scalar (16) | 3 ± 3 = 0 or 6 | flux 0: **one family-singlet 16, which contains H_L and H_R** |

- This removes the obstacle of Pass 12986: gauginos carry R-charge, so they do feel flux.
- Quark–partner–Higgs is then the gaugino coupling, so it is universal and **x_u = g**. With 1/α_G = 22–28 this gives 0.67–0.76 at M_G and **0.71–0.80 at v′**. The fits need x_u ≳ 0.6.
- Down-type partners (10) have no such coupling, so x_d is free and may be small, as dark matter prefers (Pass 12985).

**Unresolved:**
- The simplest 6D supergravity solution (Salam–Sezgin) allows only R-flux ±1. Flux 3 breaks supersymmetry and needs another background.
- The scalar 16 also contains coloured fields, and its mass on the curved sphere was not computed.
- 6D anomalies need (number of 10s) = (number of 16s) + 2 for the quartic part; the rest was not checked.
- Earlier sphere models reach two SO(10) families ([hep-th/0504033](https://arxiv.org/abs/hep-th/0504033)).

## 5. Supersymmetric version (item 2): not built

Its purpose was to protect the missing universal mass. Section 2 does that without it, so no supersymmetric 4D model was constructed.

## 6. Neutrino masses against cosmology (item 5)

The model predicts Σm_ν = 0.057–0.061 eV (Pass 12986). Found in one search, 95% limits assuming ΛCDM: 0.064 eV (DESI DR2 + CMB, Bayesian) and 0.053 eV (same data, Feldman–Cousins), [arXiv:2503.14744](https://arxiv.org/abs/2503.14744); 0.056–0.072 eV in a December 2026 analysis, [arXiv:2612.25042](https://arxiv.org/abs/2612.25042). These come from search summaries, not from reading the papers. **The prediction sits at the edge of the limits.** The same holds for any model with normal ordering, whose minimum is 0.059 eV. Models with evolving dark energy or curvature relax the limit.

## 7. Status

| | |
|---|---|
| solved in this framework | universal mass; form of the mass matrices |
| improved | neutron EDM estimate, now ~10⁻³⁰–10⁻²⁸ e·cm |
| open | a consistent 6D background with flux 3, CP phase with parity kept, point-mass ratios, Cabibbo angle, coloured scalars, gravity, cosmological constant |

No new parallel commits. Novelty of §§1–2 is provisional. The ledger is unchanged. Not a theory of everything.
