# Pass 12985 — SO(3) family symmetry makes the heavy-quark coupling universal: θ̄ then vanishes at the order where generic left-right models fail

> **Scope corrected by Pass 12986.** θ̄ = 0 holds for the two-loop Yukawa terms. One loop further an estimate gives |d_n| ~ 10⁻²⁵·c e·cm with an uncomputed coefficient c, so the "100% allowed" entries and the test stated in §2 are too strong.

Claude track. Scripts: `analysis/toe_pass12985_{so3_breaking,tests,theta}.py`. Data: `data/toe_pass12985_*`. Test: `tests/test_toe_pass12985.py`.

## 1. The model (item 1)

Pass 12984 proved that exact parity with complete multiplets allows only an SO(3) family group. Take it at face value: families Q_i and heavy partners X_a are both SO(3) vectors. Then:

- **The only invariant Yukawa coupling is x Q_i X̄_i H, the same for all families.** One number x_u and one x_d.
- **All flavour sits in the partner mass matrices.** Quark masses are Y = x² M⁻¹, so the lightest quark has the heaviest partner.
- SO(3) is broken by three family vectors φ_A, each odd under its own reflection (reflections commute with parity): M_q = Σ_A c_A^q φ_A φ_A†.

Up and down partners share the same three *directions* but have different *sizes*.

| model | settings | P | relative to no parity (8 settings) |
|---|---|---|---|
| **shared directions** | 6 | 1.9·10⁻⁵ | **0.29** |
| shared, up sizes = (down sizes)^p | 5 | 1.2·10⁻⁵ | 0.19 (best p ≈ 2.2) |
| shared, p = 2 fixed | 4 | 3.1·10⁻⁵ | 0.49 (p = 2 chosen after seeing 2.2) |
| shared + universal mass term | 6 | 1.5·10⁻⁵ | 0.23 |
| no reflections | 6 | 8·10⁻⁶ | 0.13 |
| **unrelated directions (control)** | 6 | 0 | 0 |

**No small mixing parameter is put in.** Quark mixing is small because the up and down matrices point along the same directions and are hierarchical. It works best near |V_us| ≈ 0.12 (measured 0.225), so the Cabibbo angle is the weak spot, and |V_ub|/(|V_us V_cb|) comes out as 0.8–1.9 against 0.40.

**What is explained and what is not.** The hierarchy is now carried by the sizes of three vectors rather than by separate numbers for each sector. Why the three sizes differ is not explained. At least three vectors are needed: with two, V_cb = V_ub = 0 exactly (the direction orthogonal to both is shared).

## 2. θ̄: the main result

[Banno, Hisano, Kitahara and Osamura, arXiv:2610.39697](https://arxiv.org/abs/2610.39697) (October 2026, read in the source) computed the leading radiative θ̄. Its largest terms contain the *inverse* coupling x⁻¹ and were absent from the 2023 estimate used in Pass 12984. They conclude that the neutron EDM "severely restricts" the inverted partner hierarchy: partner masses must be degenerate to 10⁻² and 10⁻⁴, or mixings tiny.

**Theorem.** If x_u and x_d are each a number times a unitary matrix, every invariant in that paper vanishes for any partner masses and any mixing.

*Proof.* Column a of x gives A^a = |x|²P_a and B^a = P_a, with P_a orthogonal projectors. Then Im Tr(A_u^a A_u^b B_d^c) ∝ δ_ab Im Tr(P_a Q_c) = 0, because the trace of a product of two Hermitian matrices is real. The same argument covers Im Tr(A_u^a B_d^b), which controls the gauge and Higgs-quartic contributions, and Im Tr([A¹,A²]A³). ∎

**SO(3) imposes exactly this condition.** It is an escape route not among the three the paper lists.

| model | median \|d_n\| (e·cm) | allowed today |
|---|---|---|
| their benchmark, our code (control) | θ̄ peaks at 10⁻⁵·⁸; 100% and 21.5% kept (they: 10⁻⁵–10⁻⁶; ~100% and ~20%) | ~0 |
| Pass 12983, charges (3,2,0) | 4·10⁻²⁶ | **38%** |
| Pass 12984, charges (1,0,−1) | 5·10⁻²⁵ | **8%** |
| **SO(3), universal coupling** | **0** (numerically < 10⁻³⁷) | 100% |
| SO(3), coupling corrected by 1% | 2·10⁻³⁰ | 100% |
| SO(3), corrected by 10% | 3·10⁻²⁹ | 100% |
| SO(3), corrected by 30% | 2·10⁻²⁸ | 99% |

Their other control statement, a shift of about one decade between benchmarks, is reproduced for the smaller term (+0.7) but not for the larger one (+0.03).

**This overturns the neutron results of Passes 12982–12984.** "The EDM is safe" was wrong for those models: the U(1) versions are mostly excluded. The SO(3) version is needed, not merely allowed.

**Test:** an observed neutron EDM above ~10⁻²⁷ e·cm would require corrections of 30% or more and would disfavour this model.

## 3. Quarks against leptons (item 2)

- **Charged leptons.** At 3·10¹⁶ GeV, m_d/m_e = 2.4, m_s/m_μ = 0.23, m_b/m_τ = 0.62. Divided by the Georgi–Jarlskog factors (3, ⅓, 1) these are 0.79, 0.68, 0.62: one common number within 25%, as a universal (x_d/x_e)² would give. **This is not evidence:** choosing from seven simple factors, 97% of random triples do as well.
- **Neutrinos on the same three directions** fit worse than random ones: probability 2·10⁻⁵ against 1.9·10⁻⁴ for structureless neutrinos (14 hits). Dropping the first direction gives 6·10⁻⁵ (37 hits). Dropping the second or third gives none. **Shared directions are disfavoured for neutrinos by 3–9.** All accepted cases have normal ordering and Σm_ν ≈ 0.057–0.062 eV, close to the minimum.

## 4. SO(10) completion (item 3)

Up partners in three 45s, down and lepton partners in three 10s, two-loop gauge running, Yukawa terms included:

| | without partners | with partners |
|---|---|---|
| M_G | 4·10¹⁶ GeV | 6·10¹⁶ GeV |
| 1/α_G | 46 | 25 |
| shift of the M_t prediction | – | **+0.04 GeV** |

**The top-mass prediction survives** (172.45 or 172.86 ± 0.40 GeV). Mass splittings inside the 45s are not included. From group theory, E₈ ⊃ SO(10)×SU(4) supplies triplets of 10 through (10,6) but only one 45, so it cannot supply the up partners.

## 5. Dark matter and the matter asymmetry (item 4)

Read in the source of [arXiv:2007.12711](https://arxiv.org/abs/2007.12711):

- **Correction to Pass 12976.** A long-lived keV neutrino N₁ can be natural. The dangerous loop gives a coupling ~10⁻⁹ against a limit of 2·10⁻¹³ at 10 keV, but falls to ~10⁻¹⁸ if the third-family partners lie below v′.
- In this model that requires **x_d and x_e ≲ 0.08**. The top partner already lies at ~0.8 v′. The smaller x_d leaves unification unchanged.
- N₁ is light if the neutrino matrix is built from two of the three directions (rank 2). That is the best of the shared cases in §3.
- **Baryogenesis** needs an enhancement of ~50. The paper gives a natural cancellation worth up to ~100. I did not recompute it, so this is possible but tight.

## 6. The parallel track (item 5)

a6cd9cdb6 and 397e5980f:
- They place family S₃ inside SO(3) by multiplying permutations by their sign, and confirm it does not produce a mass hierarchy. This agrees with §3 of Pass 12984.
- They verify an octonion triality tensor on three octads, and prove that the ten inherited reflections cannot preserve it without adding octonion conjugation. Triality's three-fold symmetry is therefore available, but not its reflections in unmodified form.
- **No map from triality to our SO(3) was found.** Three-fold permutation symmetry is discrete; what does the work here is the continuous group.

## 7. Open points

1. The universal partner mass is allowed by every symmetry that commutes with parity. It must not exceed the lightest partner mass. Nothing here enforces that.
2. Why the three family vectors have sizes in the ratios required, and why up sizes go like the square of down sizes.
3. The Cabibbo angle is on the high side for this model.
4. Corrections to x: their size is set by the unknown scale of the SO(3)-breaking operators.
5. Gravity, the cosmological constant and the light Higgs are untouched.

Two searches found SO(3) family models and parity solutions to strong CP separately, and 2610.39697 states that degenerate masses or small mixings are required. I did not find the universal-coupling escape stated. Novelty is provisional. The ledger is unchanged. Not a theory of everything.
