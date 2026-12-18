# Pass 12982 — Low-energy verdicts: parity is heavily penalised by flavour, its best-fitting solutions are excluded by the neutron EDM, and the K3 geometry is dropped

> **Scope corrected by Pass 12983:** the flavour penalty (§1) and EDM exclusion (§2) apply to family factors shared by Q and Q^c. Anomalies forbid that form as a U(1) symmetry. The allowed form, commuting with parity, costs only a factor ~5 and has a neutron EDM near 2·10⁻²⁸. The result of §4 is proved for generic couplings by the parallel track (9ddb4772f).

Claude track. Scripts: `analysis/toe_pass12982_{lowenergy,geometry,k12_leech}.py`. Data: `data/toe_pass12982_*.json`. Test: `tests/test_toe_pass12982.py`.

## 1. Parity and flavour with a fair penalty (item 1)

Pass 12979 optimised every setting and found parity 3.5 times worse. Optimising hides how finely the settings must be chosen. Here they are **averaged over a prior** instead, for nine quark observables (seven ratios and mixings, y_t, y_b).

| model | P (averaged) | relative to no parity |
|---|---|---|
| no parity | 6.5·10⁻⁵ (plain sampling: 5.4·10⁻⁵) | 1 |
| parity, partner masses in 10⁻²–10⁵ v′ | 6·10⁻⁸ ± 3·10⁻⁸ | **~10⁻³** |
| parity, partner masses in 10⁻¹–10⁴ v′ | 4·10⁻⁷ ± 1·10⁻⁷ | **~6·10⁻³** |

**Parity is disfavoured by flavour by a factor of roughly 200 to 1000.** The size depends on the prior, as the two rows show, and each parity estimate rests on only ~5–7 effective samples. With extra column factors, plain sampling gives 0 in 3·10⁷ draws (< 10⁻⁷); the importance sampler failed there and its number is not used.

This outweighs the top-mass success, worth a factor of about 8–12 (Pass 12976). **On these numbers Higgs Parity with generic couplings is not favoured over the Standard Model with arbitrary Yukawas.** A symmetry that fixes the texture could change that.

## 2. The neutron EDM separates the parity solutions (item 2)

Two-loop contribution from Hall–Harigaya ([arXiv:1803.08119](https://arxiv.org/abs/1803.08119), appendix C, read in the source). A constant loop function gives exactly zero, so only its dependence on the partner masses matters (verified as a control).

| solution type | median \|d_n\| (e·cm) | allowed by today's limit 1.8·10⁻²⁶ | of those, above 10⁻²⁷ |
|---|---|---|---|
| all down-type partners light (best flavour fit of Pass 12979) | 1·10⁻²⁴ | **1%** | 91% |
| no light down-type partners | 9·10⁻²⁷ | 55–66% | **74–83%** |

- **The region that fits flavour best is essentially excluded.**
- **In what remains, n2EDM (goal 10⁻²⁷) would see a signal in about three quarters of cases.** This replaces the 6-decade range of Pass 12978 for this contribution.
- Limits: the loop function is modelled as M_a²/(M_a² + M_b²), which has the right limits but is not a full two-loop calculation. With O(1) random coefficients almost everything is excluded. Only 11 and 29 models enter the second row. Treat as order of magnitude.

## 3. One mass ratio from the geometry (item 3): the geometry is dropped

Rule fixed beforehand: keep the K3 geometry only if P ≥ 0.02.

| positions of the three families | choices | allowed couplings | best P |
|---|---|---|---|
| triangle | 4860 | 3 of 27 (diagonal only: **no quark mixing**) | 0 |
| line | 864 | 9 of 27 (the H₂₇ texture rejected in Pass 12952) | 0 |
| one family spread out | 324 | not computed | – |

P = 0 means none in 20,000 draws at each of 108 settings. Corrections from kinetic terms and from several vevs per point were not included. **By the rule, work on this geometry stops.**

## 4. Can the fixed-point fields switch on? (item 5)

Yes, but uselessly. In all 6 models tested, 12 of 12 searches found vevs satisfying every F- and D-term condition. **On all of them the Yukawa combination ⟨T³⟩ vanished** (≤ 5·10⁻⁷ where generic vevs would give ~10⁻²). The reason is structural: T³ carries the same charge as the superpotential, so whatever could generate a Yukawa also obstructs the vacuum. This repeats, in a new setting, the corpus's rule "D-flat or empty superpotential, never both". Couplings were random, not computed, so geometric cancellations are not excluded.

## 5. The rivals (item 4)

| explanation of λ(μ₀) = 0 | couplings meet? | dark matter | distinguishing test |
|---|---|---|---|
| **Higgs Parity** | yes, no thresholds needed | keV right-handed neutrino (tuned) | neutron EDM; no TeV higgsino, wino, gluino |
| **SUSY at μ₀, tan β = 1** (Hebecker et al., Ibáñez et al.) | **no: α₁ misses by 13–15%** | **higgsino near 10¹¹ GeV** | xenon detectors |
| SUSY with Dirac gauginos | not computed | higgsino or wino | same |
| 5D gauge–Higgs unification | not computed | – | – |
| B′: dark dimension + vectorlike top | – | – | Belle II; top partner |

**New since the last survey:** "Heavy Higgsino Dark Matter at the Scale of the Vanishing Higgs Quartic" ([arXiv:2609.28740](https://arxiv.org/abs/2609.28740), read in full up to its conclusions). A higgsino heavy enough to escape direct detection (> 8·10¹⁰ GeV) coincides with the scale where λ vanishes, and DARWIN/XLZD will decide it. It also discusses a tentative LZ event as a 10⁵–10⁶ GeV higgsino.

**Cross-check with our tool:** such a higgsino with winos at 2·10⁷ GeV would shift the Higgs Parity scale by 11 decades. **If the LZ event is confirmed as a higgsino, Higgs Parity's top-mass prediction is dead.**

**Leptogenesis:** at v′ = 9·10¹⁰ GeV the standard mechanism falls short by at least ×48, so the two heavier neutrinos must be degenerate at the few-per-cent level or better. The evidence row of Pass 12976 took the axion model's value here; it should be read as optimistic.

## 6. The parallel track's uncommitted Monster work

Seven script/data pairs, `analysis/toe_20261218_{mathieu,monster,lifts,larger,envelope,extraspecial,central}`, sit **uncommitted** in the main checkout (14:00–14:03 on 18 December). Read, not modified and not committed here. They use `mmgroup`:

- their 240 vacua lead to 128 Golay-code completions in 10 symmetry classes;
- for each class they ask whether its symmetry group lifts into the Monster through the Parker loop, checking every product in the Monster itself;
- **exactly one class of ten lifts** (24 codes, group of order 8). The other nine are obstructed, even allowing the larger extraspecial group 2¹⁺²⁴;
- for the one that lifts, 65,536 solutions exist in the larger group.

That is a genuine selection: nine of ten choices are eliminated by an obstruction, not by preference.

**Does it touch this track?** At one exact point. The bundles of Pass 12980 live in K₁₂, which sits inside the Leech lattice as the part moved by an order-3 symmetry. Two tests followed:
1. All 60,480 candidate bundles form **one orbit** of K₁₂'s full symmetry group, so the lattice alone cannot prefer any of them. The same holds for norms 4 and 6.
2. The stabiliser has order **648, the same as the stabiliser of a point of W(3,3)**. **They are not the same group**: 45 against 9 involutions, trivial centre against centre of order 3. A third group of order 648 (Pass 12978) differs from both. The equal orders are a coincidence.

Their obstruction method is worth copying: ask which choices lift, not which look attractive. Nothing in it bears on masses or mixings.

## 7. Where this leaves the programme

| | change |
|---|---|
| E₆/F₃/K3 model | **dropped** by a pre-set rule (no mixing, no flat Yukawas, no support from M_t) |
| Higgs Parity | weakened: flavour costs 200–1000, leptogenesis needs tuning; still has the sharpest near-term test |
| SUSY at μ₀ with a 10¹¹ GeV higgsino | strengthened as a rival by a testable dark-matter link; unification is its weak point |

Ledger not changed here: the flavour penalty would need the same calculation for A and B′ before it can be used fairly. Both inherit arbitrary Yukawas, so the penalty would count against Higgs Parity only. **Not a theory of everything.**
