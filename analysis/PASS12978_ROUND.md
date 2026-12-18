# Pass 12978 — A supergravity home for the model: three families need nine 27s, which fixes the base to F₃ and forces a hidden SU(3)

> **Updated by Pass 12979:** supersymmetry breaking by the twist (§2) is excluded for geometric ℤ₃ actions; in the surviving N = 1 version the Higgs can come from the lepton multiplets. Parity's flavour cost is a factor 3.5 once all hyperparameters are optimised (§4).

Claude track. Scripts: `analysis/toe_pass12978_{sites,sugra}.py`. Data: `data/toe_pass12978_*.json`. Test: `tests/test_toe_pass12978.py`.

**Status:** first contact with a gravity-containing framework. The 6D theory is anomaly-free including gravity. Its ℤ₃ compactification to four dimensions is only partly built. Not a theory of everything.

## 1. The 6D completion (item 3)

Pass 12977 needed three 16s and three 10s per family, plus 234 unmotivated neutral fermions. With a singlet each, 16 + 10 + 1 = 27 of E₆, so three families are **nine 27s**. In 6D (1,0) supergravity with one tensor multiplet:

| families | 27s | curve n | opposite curve forces | neutral hypers |
|---|---|---|---|---|
| 2 | 6 | 0 | nothing | 160 |
| **3** | **9** | **+3** | **SU(3), no matter** | **87** |
| 4 | 12 | +6 | E₆ | 76 |
| 6 | 18 | +12 | E₈ | 84 |
| 1 | 3 | −3 | nothing (E₆ sits on the −3 curve itself) | 241 |
| 5, 7 | | 9, 15 | not available with T = 1 | |

- **All gauge and gravitational anomalies cancel** (Green–Schwarz–Sagnotti): H − V + 29T = 243 + 87 − 86 + 29 = 273.
- **The 234 ad hoc fermions are replaced** by 87 neutral moduli, gauginos, the gravitino and the tensorino.
- **Independent check:** the heterotic dual has instanton numbers (15, 9) on K3, with 37 + 30 + 20 = **87** moduli and 15 − 6 = 9 charged 27s.
- The matter rule (n + 6) × 27 and the matterless SU(3) on a −3 curve are known: Johnson–Taylor [arXiv:1605.08052](https://arxiv.org/abs/1605.08052) (table row seen only through a summary) and Morrison–Taylor [arXiv:1201.1943](https://arxiv.org/abs/1201.1943). The anomaly arithmetic here is independent of them.

**Family number.** These bases allow 1, 2, 3, 4 or 6 families. Gauged baryon triality needs 3 | N_g, and SU(2)_L asymptotic freedom with one Higgs doublet needs N_g ≤ 5 (Pass 12975). **Together only 3 survives.** The assumptions are: T = 1, three 27s per family, and κ ≠ 0.

## 2. What the compactification on T²/ℤ₃ requires

With the E₆ colour-centre twist the local group is SU(3)³; one (1, 3̄, 3) vev then gives the left-right group.

- **Supersymmetry can be broken by the twist itself.** Three R-symmetry phases leave no light gaugino. They also leave **no light scalar partners** of the families (control: the supersymmetric phase keeps one per fermion).
- **Cost 1: the Higgs.** The same calculation shows that H_L and H_R cannot come from the nine 27s. They must live at a fixed point. The "Higgs from the same twist" result of Pass 12976 needs an extra bulk scalar that F₃ does not supply.
- **Cost 2: exotics.** The gauginos leave an SU(3)_i³ anomaly of ±3 (or ±6) at fixed points 1 and 2 for *every* phase. Each point needs at least three triplets of each SU(3), with conjugates at the other point. They are vectorlike overall, and equal for the three SU(3)s, so they do not upset coupling unification.
- **Not built:** the ℤ₃ action on the 87 moduli, the local gravitational anomalies, stabilisation of the radius and tensor, and the cosmological constant.

## 3. Three E₈s instead? (item 2)

- One E₈ with three adjoint hypers is excluded: H − V = 496 > 273.
- Several E₈ factors do occur in F-theory, on −12 curves with many tensor multiplets ([arXiv:1204.0283](https://arxiv.org/abs/1204.0283)). Each has gauginos only, hence at most one split family by Pass 12977. Breaking to the diagonal would have to use strongly coupled matter between the curves.

**Verdict:** possible in principle, much less economical. E₆ on F₃ is now the main candidate. The "k ≥ 3 copies" argument then no longer applies, because families come from nine 27s.

## 4. Mass hierarchy (item 1)

If the three-E₈ route held, each family would have its own gauge factor. That structure is flavour deconstruction ([arXiv:1712.01368](https://arxiv.org/abs/1712.01368)), and it suppresses light-family couplings by link factors. Same seven observables, 3150 trials as for the null:

| model | P |
|---|---|
| textbook Froggatt–Nielsen (null) | 0.19 |
| three sites, heavy partners at the Higgs site | **0.043** |
| parity with free charges (Pass 12977) | 0.021 |
| three sites, direct parity-symmetric Yukawas | 0.002 |
| three sites, heavy partners at every site | < 0.001 |
| control: parity dropped | 0.27 |

Best so far with parity, with link factors 0.12 and 0.039. Still four times below the null, and m_u/m_c is five times too large at the median. **The control locates the problem: left-right parity itself is what the quark masses resist.** In the E₆/F₃ model there are no sites, so this mechanism does not carry over. The origin of the hierarchy is still open.

## 5. What W(3,3)'s twist constrains (item 4, exact)

The pair (E₆×SU(3) twist, A₈ twist) is unique up to the Weyl group: all 480 choices form one orbit. Its stabiliser has order 648 = 216 × 3: the Weyl group of SU(3)³ times a ℤ₃ that **cycles colour, left and right**.

- **It does constrain gauge couplings:** g_c = g_L = g_R, i.e. sin²θ_W = 3/8 at unification, protected by this ℤ₃ rather than by SU(5) or SO(10).
- **It does not constrain couplings between families.** It acts inside one family. The hoped-for flavour prediction from the 40 points and lines is not there, at least by this route.

## 6. The forced hidden SU(3)

Its coupling is at least as strong as the visible one, because the two curves differ by three fibres. So it confines at **Λ_h ≥ 10⁵ GeV**.

- At the lower end its glueballs (~6·10⁵ GeV) live ~10¹⁴ s, which would disrupt the cosmic microwave background if they were abundant.
- Decay before nucleosynthesis needs a glueball mass above ~4·10⁸ GeV, i.e. 1/α_h ≲ 35 against 1/α_U ≈ 46. Otherwise the hidden sector must never have been heated.
- Estimates only: one-loop running, m = 6Λ, dimension-6 decay with unit coefficient.

## 7. Neutron EDM (item 5)

The CP-breaking field S may lie anywhere between v′ and the cutoff, so θ from the operator of Pass 12977 spans 10⁻¹⁵ to 4·10⁻¹⁰. **It is not a prediction.** The published two-loop contribution (θ ~ 2·10⁻¹¹, 1–2 orders uncertain) gives d_n ~ 2·10⁻²⁷ e·cm. That is the better estimate, and it is within reach of next-generation experiments.

## 8. Status

Gained: a gravitationally anomaly-free 6D parent, with a checked spectrum, that replaces the ugliest part of the model. Lost: the Higgs-from-the-twist feature, in this version. Open: hierarchy, 4D compactification, Higgs tuning, cosmological constant. Ledger unchanged (A : B′ = 1.53).
