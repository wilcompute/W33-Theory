# Pass 12979 — An RG invariant makes the top-mass prediction independent of everything above v′; a fixed-point theorem kills supersymmetry breaking by the twist

Claude track. Scripts: `analysis/toe_pass12979_{lefschetz,invariant,flavour_opt}.py`. Data: `data/toe_pass12979_*.json`. Test: `tests/test_toe_pass12979.py`.

## 1. The invariant (item 5; exact at one loop)

Above the left-right scale define

  **K = 1/α_{B−L} − 3/α₂ + 2/α₃.**

Its one-loop running is zero, and it vanishes separately for gauge bosons, for each family, for each H_L + H_R pair, and for the superpartners of each. Unification sets K = 0. Therefore K = 0 at *every* scale down to v′, and the left-right scale is fixed by Standard Model couplings alone:

  **5/α₁ − 9/α₂ + 4/α₃ = 0 at μ = m_W′**, which gives m_W′ = 2.8·10¹⁰ GeV.

Combined with λ(v′) ≈ 0, this is the top-mass prediction. It does not depend, at one loop, on:
- the unification scale, the number of families or the number of Higgs pairs;
- whether there are superpartners, or where they are;
- the Kaluza–Klein tower of Pass 12976, where gauge and Higgs parts are slowed by different factors but each has K = 0.

**Two-loop check:** moving superpartners from absent to m_W′ changes M_t from 172.875 to 172.894 GeV. M_U moves from 3.0 to 1.9·10¹⁶ GeV.

**It explains an old coincidence.** A bidoublet contributes −1 to dK/d ln μ and the two SU(2) triplets +1. So the "wrong" content of Passes 12783–12790 also has K = 0, which is why Pass 12975 found the same M_t (172.70 and 172.72) for both. A light bidoublet *or* triplets alone would break the prediction, as would an octet.

Prior art: the prediction is Hall–Harigaya's. I did not find K written down in the parts of their papers read here, so treat the formulation as provisionally new.

## 2. The compactification test (item 1): one version is dead

In the heterotic dual the nine 27s are H¹(K3, V) with V an SU(3) bundle, c₂ = 15. The ℤ₃ acts on K3 × T². Three split families need **all nine to share one phase** at the E₆ point, i.e. |tr| = 9.

- **Superpartners removed by the twist** (Pass 12978, R-phase 1) means the ℤ₃ preserves the K3 two-form. Such a map has exactly six fixed points, and the holomorphic Lefschetz formula gives |tr| ≤ 6. At most 5 of the 9 needed pieces survive, hence **at most one complete family. Excluded.**
- **Supersymmetric twist** (K3 × T²/ℤ₃ a Calabi–Yau threefold): the ℤ₃ fixes curves as well, and the bound disappears. Numerical solutions exist for 16 of the 25 fixed-point types, with bundle degrees such as (0, −9, 9) on the fixed curve. This is a necessary condition only: no bundle is constructed.
- The family-splitting translation is fine: characters (3, 3, 3) follow from the simplest action at the six points.

All formulas were calibrated on the trivial bundle. Scope: geometric ℤ₃ actions with an SU(3) bundle. Non-geometric actions, or families from fixed points, are not excluded.

**Consequence.** The surviving version has N = 1 supersymmetry at 1/R, with superpartners somewhere between v′ and 10¹⁶ GeV. Section 1 says this does not disturb the top-mass prediction. The breaking mechanism is missing: gaugino condensation in the hidden SU(3) would need 1/α_h ≈ 1.9, i.e. strong coupling, to lift superpartners above v′.

## 3. Home for the Higgs (item 2)

- In the supersymmetric version each family's lepton multiplet (1, 3̄, 3) keeps a light scalar with exactly the quantum numbers of H_L, H_R and the field that breaks SU(3)_L×SU(3)_R. **The Higgs can be a scalar partner of the lepton multiplets**, so no extra field is needed. Nothing yet explains why one pair is light.
- It cannot be an extra-dimensional gauge component: the E₆ bosons outside SU(3)³ are all coloured.

## 4. The fixed-point triplets (items 2 and 3)

- A colour triplet that is neutral under L and R has **electric charge 0**. It cannot mix with quarks, so it cannot repair the quark masses. The colourless triplets have charges ±1/3 and ±2/3.
- **They cannot be avoided.** For every SU(3)³ representation that fits into E₆ the summed cubic anomaly is 0 mod 27 (449 representations checked). The gauginos need ±9 or ±18. So only fractionally charged fields can cancel it. This agrees with the known result that such string models contain fractional charges (Wen–Witten, Schellekens).
- **Testable statement:** particles with fractional electric charge exist at ~10¹⁶ GeV, unless the gauge group is the non-supersymmetric SO(10) version. With T_RH ~ 10⁸ GeV none would be produced. Finding a light one would contradict the model.

## 5. Parity versus the quark masses (item 3)

Every hyperparameter was made continuous and optimised, for the null as well. This removes the dependence on integer charges and on how many were tried.

| model | best P (two independent optimisations) |
|---|---|
| no parity constraint, 6 parameters | 0.307, 0.306 |
| parity, 13 parameters | **0.088**, 0.083 |

**Verdict: parity costs a factor of about 3.5.** That is a mild disadvantage, not an obstacle, and it replaces the factors of 400, 9 and 4 quoted in Passes 12976–12978. The best point has one very light down-type partner and link-like factors 0.11 and 0.035. The hierarchies are still inputs, and parity uses more of them (13 against 6).

## 6. The hidden SU(3) (item 4)

- With T_RH ~ 2·10⁸ GeV, the value needed for neutrino dark matter, gravity alone produces ~10⁻¹⁶ of the dark matter in glueballs. **The hidden sector is harmless**, provided the inflaton does not decay into it.
- It would be *all* of the dark matter for T_RH ~ 3·10¹³ GeV, but glueballs at the lower mass limit live only ~10¹⁴ s. **So it is not a dark-matter candidate in this model.**
- Order-of-magnitude estimate: energy fraction (T_RH/M_Pl)³.

## 7. Status

| | |
|---|---|
| strengthened | top-mass prediction: now protected by an invariant |
| excluded | supersymmetry breaking by the twist, with geometric action |
| surviving version | E₆ on F₃, supersymmetric ℤ₃ compactification, superpartners above v′ |
| missing | an explicit bundle, supersymmetry breaking, the light Higgs pair, the mass hierarchy, the cosmological constant |

Not a theory of everything. Ledger unchanged (A : B′ = 1.53).
