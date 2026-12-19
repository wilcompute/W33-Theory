# Pass 12994 — Families as one qutrit: three points on CP² fit quarks, charged leptons and neutrinos

Claude track. Scripts: `analysis/toe_pass12994_{rays,patterns,leptons,predict}.py`. Data: `data/toe_pass12994_*.json`. Test: `tests/test_toe_pass12994.py`.
Uses the parallel track's inverse method, `research/coherent_pencil_20261218/` (5ad5d32b1): two Hermitian matrices fix their three common rays, up to sign choices.

## 1. The change

On a sphere with flux 3, the family vector of a point is restricted to a conic (v·v = 0). Three shared points then fail, and Passes 12991–12993 needed an extra local coupling.

**Replace the sphere by CP² with three zero modes.** The modes are the homogeneous coordinates, so a point of CP² *is* a family vector. Three points modulo SU(3) have 12 − 8 = 4 real parameters, as many as the quark mixing matrix. The sphere is the conic inside CP².

- Spin^c fluxes on CP² give 0, 1, 3, 6 … zero modes (already in the repo: 2026-11-19 toric/spin^c note). Three is the first value above one. Three-family sectors on S²×CP² are in arXiv:2609.02907 (abstract read only); SU(3)-triplet fermions from CP^N go back to Watamura (1984).
- The universal coupling is exact again (Schur's lemma for SU(3)). It also makes the mixing formula exact for the light top partner, because the heavy-light matrix splits into 2×2 blocks. **The extra 5% coupling of Pass 12993 is no longer needed.**
- The triplet has Q ~ 3 and Q^c ~ 3̄, so the partner mass terms are φφ† and Hermitian under parity. Family anomalies cancel between the two.

**Price:** Q and Q^c cannot share one 16 with an ordinary SU(3) family triplet (theorem of Pass 12984). The colour-twist orbifold of Pass 12976 already puts them in separate 16s. Combining the two constructions has not been done.

## 2. Quarks

12 of the 16 sign choices have a solution, exact for all mixing data. This is 10 settings for 10 numbers, so it is a fit. But the recovered points show two patterns. Sign choice 12, (−,−,+) up and (+,+,+) down:

| | recovered from data | pattern |
|---|---|---|
| ratio of down-type sizes at points 1 and 2 | 0.98 ± 0.05 | **equal** |
| turning angle (complex) at point 2 | 89.6° ± 3.2° | **right angle** |

**Both imposed exactly: 8 settings, 10 numbers, χ² = 0.34 for 2 degrees of freedom.**

| left out of the fit | predicted | measured |
|---|---|---|
| \|V_us\| | 0.222 (± 0.0055 from m_s/m_d) | 0.225 |
| CP angle γ | 65.5° | 65.9° ± 3° |

The same patterns on sign choices 3, 4 and 11 give χ² = 12.6, 2.5 and 6.1.

**What they mean.** Equal sizes at two points separated by θ give tan²(θ/2) = m_d/m_s and put the down quark at half the angle: this is the old relation θ_C ≈ √(m_d/m_s), now with a geometric reason (points 1 and 2 are equivalent for down-type partners). The right angle is the known α ≈ 90° relation ([arXiv:0910.5127](https://arxiv.org/abs/0910.5127)); here α = 91.7°.

**Weight of the evidence.** Both relations are known in the literature and were noticed here after looking. With broad random inputs both appear in 0.7% of cases (8% and 14% singly, allowing four sign choices). Other patterns could also have caught the eye, so 0.7% overstates the surprise.

## 3. Neutrinos on the same three points

On the sphere this failed (χ² ≥ 134). On CP² it works for every sign choice examined. Charged leptons fix their three sizes; neutrino partners have a Majorana mass Σ n_A φ_Aφ_Aᵀ. Four settings fit two mass splittings' ratio and three angles exactly. **Fitting is not evidence:** 7 of 8 sets of random points do as well. The predictions are the value:

| quark points, sign choice 12, input errors included | 5–95% | random points |
|---|---|---|
| Σm_ν | **59–63 meV** | 62–172 |
| lightest mass | 0.4–2.9 meV | |
| m_ββ | **2.7–3.1 meV** | 3–45 |
| δ_CP | **−110° to +45°** (all 82 solutions; central inputs give 7°, 13° or 280°) | anything |

Normal ordering is assumed in the fit, not predicted. With exact central inputs the four sign choices scanned give 7–21° or 258–284°. In the second group the three neutrino sizes are of order one (0.35 : 0.72 : 1).

## 4. Totals

18 settings (16 with the patterns) for 18 measured fermion masses and mixings, plus four predicted neutrino quantities.

**Tests.**
- A neutrinoless double-beta signal above ~5 meV, or Σm_ν above ~70 meV, excludes the version.
- δ_CP between about 50° and 245° excludes it, including the value 180° near which some global fits sit (DUNE, Hyper-Kamiokande).
- Neutron EDM: with an exactly universal coupling the earlier estimate of 10⁻³⁰–10⁻²⁸ e·cm (Pass 12987) returns. A signal near 10⁻²⁶–10⁻²⁷ would favour the sphere version of Pass 12993 instead. Symmetry-breaking corrections at the points are not computed.

## 5. Open

Why two points are equal for down-type partners and why the turn is a right angle; the six to eight remaining sizes; an explicit higher-dimensional model with CP² (stability, anomalies, parity); gravity and vacuum energy. The finite qutrit rays (stabiliser and Hesse states) are not these points: their angles are too large.

Parallel work read: 24244a108 (even threshold: our 4 : 1 fit of Pass 12993 survives finite partner masses with the same χ²), 5ad5d32b1, 59be9f544. Its lepton calculation used the sphere condition; ours drops it and shares the points with quarks.
