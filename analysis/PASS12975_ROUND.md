# Pass 12975 — A change of frame: one number κ decides proton stability, grand unification and the family anomaly together, and the quartic zero is explained better without supersymmetry

> **Corrected by Pass 12976:** M_t is 172.45 (54) or 172.86 (45) ± 0.40 GeV, not 172.70 ± 0.60 (gauge matching belongs at m_W′, and the quartic threshold is now computed). The conflict of §4 is resolved there.

Claude track. Scripts: `analysis/toe_pass12975_kappa.py`, `analysis/toe_pass12975_higgs_parity.py`. Data: `data/toe_pass12975_*.json`. Test: `tests/test_toe_pass12975.py`.

## 0. What prompted this

All 19 parallel commits of 16–17 December were read in full. Their strongest results are selection theorems: stated requirements force a structure (the binary dichotomy, E₈ from angular finiteness, the braid equation from optimal transfer). Both tracks' attempts to *build a world* fail at the same places. The split family cubic forces m₃ = m₁ + m₂. Multi-metric gravity is unstable in radiation. Level-1 heterotic models have no SM breaking. SU(5) closures miss b–τ. **Almost every one of those attempts assumed grand unification.** This pass drops that assumption and asks what is forced.

## 1. The invariant κ

Take a family-universal gauged phase g = exp 2πi(aB + bL) that allows the Yukawas, with κ = a + b mod 1.

| statement | condition |
|---|---|
| proton absolutely stable (Majorana neutrinos, 2b ∈ ℤ) | κ ≠ 0 |
| SU(2)_L anomaly cancels | N_g κ ∈ ℤ |
| compatible with SU(5), flipped SU(5), SO(10), E₆ (a family in standard irreps) | κ = 0 |
| compatible with SM, left-right, SU(4)×SU(2)×U(1), Pati–Salam, trinification | any κ |

The group rows are exact integer arithmetic over 24 (a, b) values. In every group, compatibility depends on κ alone. For SU(5) the obstruction is the identity Q(u^c) + Q(e^c) = 2Q(Q) of Pass 10965, which evaluates to −κ.

**Consequences**
1. **One family cannot have a gauge-protected proton** (N_g = 1 forces κ = 0).
2. **A gauge symmetry that makes the proton stable, and quarks and leptons sharing an SU(5), exclude each other.**
3. If κ has order 3 and SU(2)_L is asymptotically free, then **N_g = 3**. The anomaly gives 3 | N_g (the Dai–Freed class is −3 mod 9 per family), and asymptotic freedom gives N_g ≤ 5 with one Higgs doublet.
4. Conversely, with three observed families the only non-trivial values are κ = ±1/3. **Any such protector is ternary.** It is baryon triality, unique up to the lepton-parity choice b ∈ {0, ½}.

**Prior art.** Discrete gauge symmetry: Krauss–Wilczek, Ibáñez–Ross. The multiple-of-three result: García-Etxebarria–Montero ([arXiv:1808.00009](https://arxiv.org/abs/1808.00009)), and in this corpus Passes 12778 and 12782. The SU(5) identity: Pass 10965. New here, as far as the corpus search shows: κ as the single controlling invariant, the group classification, and point 3's use of asymptotic freedom.

**Scope.** Order 3 is an input (the ternary substrate). Nothing here derives κ ≠ 0. "Standard irreps" matters: see §4.

## 2. The substrate's ℤ₃ read as baryon number

The grading behind W(3,3) is e₈ = sl₉ ⊕ Λ³ ⊕ Λ³* (80 + 84 + 84). Its ℤ₃ generator is exp(2πi F/9), where F counts 9s. If the 9 carries colour, 9 = (3_C, 3), then sl₉ is quark–antiquark, Λ³ is three quarks, and **the ℤ₃ is exp(2πi B/3)**. The colour singlets of Λ³ are a 10 with B = 1.

This ℤ₃ is anomalous in (E₈)₁ (class 1 mod 3) and cancels only for 3 | k copies (Holotrade 68df33f). Baryon triality is anomalous per family with a class of the same order. **Two separate calculations give "multiples of three". No map between them is constructed, and two random ℤ₃ classes are both nonzero 4/9 of the time, so this is a reading, not evidence.**

## 3. The quartic zero without supersymmetry

Higgs Parity (Hall–Harigaya, [arXiv:1803.08119](https://arxiv.org/abs/1803.08119), [arXiv:1905.12722](https://arxiv.org/abs/1905.12722)): an exact L ↔ R parity with Higgs doublets H_L, H_R has an accidental SU(4), so λ(v_R) = 0 at tree level. Hence **v_R = μ₀**. With spacetime parity it also addresses strong CP without an axion. This programme had listed it as "a known mechanism" (Passes 12730, 12922, 12936) without building it.

Two-loop running with the NNLO-calibrated SM pipeline below v_R:

| Higgs content | M_t from exact unification | M_U (GeV) | τ(p → e⁺π⁰) | status |
|---|---|---|---|---|
| **doublets (Higgs Parity)** | **172.70** | 3.0·10¹⁶ | ~5·10³⁷ yr | allowed |
| bidoublet + triplets (Passes 12783–12790) | 172.72 | 2.3·10¹⁵ | ~1.5·10³³ yr | **excluded** (Super-K 2.4·10³⁴) |

**Error budget for the doublet case:** α_s ±0.35, one-loop λ threshold ±0.46 (coefficient taken as O(1)), GUT threshold ±0.18 per unit of α⁻¹. Total **M_t = 172.70 ± 0.60 GeV**, against PDG 2026 172.60 ± 0.27 (0.2σ).

- **This is a replication** of Hall–Harigaya's published prediction with 2026 inputs, not a new prediction.
- **Chance coincidence:** v_R from the couplings and μ₀ from M_t agree to 0.15 dex within a ±0.42 dex error. For a log-uniform v_R the probability is about 6%.
- **Fragility:** an incomplete SU(2)-singlet top partner at v_R destroys the meeting. A complete SO(10) multiplet shifts M_t by only 0.001 GeV. The result therefore assumes complete multiplets.
- **Corrects Passes 12783–12790:** their left-right content is excluded at two loops; doublet content is not.

Compared with the programme's SUSY tan β = 1 closure, this needs no superpartners, no tan β, and, according to 1905.12722, gives an acceptable m_b/m_τ, which is where the closure failed (Passes 12950–12951).

## 4. The conflict, and the one known way out

§3 favours couplings that meet, usually read as SO(10), hence κ = 0. §1 with a ternary protector needs κ = ±1/3. Both cannot hold with each family in one 16.

**Way out (argued, not built):** an orbifold SO(10) in which Q, Q^c, L, L^c come from different 16s. Couplings still meet, the bulk gauge bosons do not connect a family's zero modes, and the constraint on κ reduces to the left-right row of §1. Level-1 heterotic models do not provide this: they obey the SU(5) identity (Pass 10965, 215 of 215).

| branch | κ | proton | n–n̄ | coupling meeting |
|---|---|---|---|---|
| Higgs Parity SO(10), 16s intact | 0 | ~10³⁷–10³⁸ yr | allowed, unobservable | explained |
| Higgs Parity + triality, split 16s | ±1/3 | stable | forbidden | explained if bulk SO(10) |
| Higgs Parity + triality, no unification | ±1/3 | stable | forbidden | 6% coincidence |

**All three predict no proton decay at Hyper-K. One observed p → e⁺π⁰ or n–n̄ event excludes κ ≠ 0, and a p → e⁺π⁰ signal near 10³⁵ yr excludes the whole table.**

## 5. What this is not

It is not a theory of everything. It contains no quantum gravity, no derivation of the parity or of κ ≠ 0, no flavour hierarchy, no dark matter candidate and no cosmological constant. The ledger is unchanged (A : B′ = 1.53). A Higgs Parity row needs its dark-matter, baryogenesis and strong-CP entries built before it can be compared under the change policy.
