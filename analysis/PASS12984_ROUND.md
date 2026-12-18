# Pass 12984 — Exact parity makes the family group O(3), which fits inside SO(10): the tension of Pass 12983 is gone

> **Corrected by Pass 12985.** §4 is withdrawn: arXiv:2610.39697 contains larger terms with x⁻¹. For charges (1,0,−1) the median is 5·10⁻²⁵ e·cm and only 8% of models are allowed. The full SO(3) version, with a universal coupling, gives θ̄ = 0 at that order. The theorem of §1 stands.

Claude track. Scripts: `analysis/toe_pass12984_{family_o3,edm_tests,leptons}.py`. Data: `data/toe_pass12984_*`. Test: `tests/test_toe_pass12984.py`.

The starting point was the user's tomotope papers: two different facets that share one face and live on real (reflection) groups. The question it raised: which family groups are *real*?

## 1. Theorem (item 1)

**Let parity act on three complete multiplets (16 of SO(10) or 27 of E₆) as ψ → Uψ†, with P² = 1. Then every family symmetry that commutes with P is a subgroup of O(3).**

Proof. ψ → gψ commutes with P iff gUgᵀ = U. P² = 1 gives UU* = 1, so U is symmetric. A symmetric unitary matrix is U = VVᵀ. In the basis V, the condition is ggᵀ = 1 with g unitary, so g is real. ∎

Consequences:
- The largest connected family group is SO(3), with the three families as its vector.
- A single U(1) must have charges **(1, 0, −1)** up to normalisation, the same for quarks and leptons. Exhaustive check: of 728 charge vectors with entries up to 4, 24 commute with P, all of this form.
- All gauge anomalies of the family group cancel, because the representation is real.
- For trinification multiplets, lepton charges are still (a, 0, −a), but quark charges only need to sum to zero.

**Correction to Pass 12983.** It concluded that intact SO(10) multiplets are excluded. That was wrong. It assumed parity maps family i to family i, and it kept only non-negative charges. With (1, 0, −1), parity exchanges families 1 and 3 and equal charges on Q and Q^c are allowed. **The stated "main open problem" does not exist.**

## 2. Does it fit? (items 1 and 5)

| | P | relative |
|---|---|---|
| quarks, no parity | 6.3·10⁻⁵ | 1 |
| **quarks, (1,0,−1), intact SO(10)** | **1.0·10⁻⁵** (three runs: 1.20, 0.97, 0.95) | **0.16**, with no choice of charges |
| quarks, (3,2,0), split multiplets (12983) | 2.4·10⁻⁵ | 0.37, or 0.06 after paying for the choice |
| leptons, no family charge | 2.3·10⁻⁴ | 1 |
| **leptons, (1,0,−1), same ε as quarks** | 1.7·10⁻⁴ | 0.72 |
| leptons, best free charges | 1.2·10⁻³ | 5 (inverted ordering) |

- ε = 0.03–0.07. One charge pattern now serves quarks and leptons.
- **Leptons neither gain nor lose** from the symmetry. Their best case needs the lepton-number-breaking term to carry one unit of family charge.
- **Second correction to Pass 12983:** "leptons need different charges by a factor 800" was an artefact. The electron had been tied to one particular charge, and the mass window assumed a strong hierarchy. On equal footing quark-like charges are ~8 times below the best free choice.
- **Neutrino prediction of this pattern** (598 accepted points): normal ordering, Σm_ν = 0.063–0.070 eV, m_ββ = 0.05–0.6 meV. Without family charges: 0.069–0.097 eV and 4–17 meV. **A neutrinoless double-beta signal above ~5 meV would count against the pattern.**

## 3. Mass hierarchies are blocked (item 2)

**No family symmetry that commutes with exact parity can explain why the top is heavier than the up quark**, as long as it is unbroken or broken only by small corrections:
- Abelian: for each family i, the term coupling Q_i to its parity partner Q^c_σ(i) is neutral, so no mass is suppressed.
- Non-abelian (irreducible in O(3)): the invariant is Q·Q^c, so all three masses are equal.

The parallel track found an instance independently (334d9116b): S₃ permuting three octads gives singular values |a+3b|, |a|, |a|, with two masses equal. S₃ acting by permutations is real, so it is one of the groups the theorem allows.

So hierarchies must come from **large** SO(3) breaking or from outside symmetry. The fits need partner masses (3, 10³, 6·10⁵) v′ for up-type and (10², 5·10³, 2·10⁵) v′ for down-type, put in by hand. CP violation also needs SO(3) breaking: the imaginary part of a Hermitian Yukawa matrix is an SO(3) vector.

## 4. Neutron EDM with the published calculation (item 4)

[Hisano et al., arXiv:2301.13405](https://arxiv.org/abs/2301.13405) computed θ̄ in this model. Two-loop θ̄ vanishes exactly; the leading term is Im Tr(A_d[A_u, A_u]) at three loops. This is the same order as our W_R–gluon estimate, which is two loops in the mass matrix.

**Control:** our code gives 44.0% and 33.8% of their benchmark points above the limit. They publish 42.1% and 32.2%.

| | median \|d_n\| (e·cm) | allowed today | > 10⁻²⁷ | > 10⁻²⁸ |
|---|---|---|---|---|
| (1,0,−1), published structure, loop function = 1 | 1.7·10⁻²⁹ | 100% | 1% | 15% |
| (1,0,−1), W_R–gluon estimate | 9·10⁻²⁸ | 99% | 48% | 92% |
| (3,2,0), published structure | 9·10⁻³¹ | 100% | 0.1% | 1% |

**The two contributions differ by a factor ~50 and neither has a computed O(1) coefficient.** The honest range is 10⁻²⁹–10⁻²⁷. Pass 12983 quoted only the larger one. The EDM is safe, but n2EDM is less decisive than claimed there.

## 5. Other tests (item 3)

- **K⁺ → π⁺ + invisible.** If U(1)_F is global, its Goldstone boson couples to s̄d with strength 0.04–0.14. The 2016–2024 NA62 data require F > 1.6·10¹² GeV ([arXiv:2503.05865](https://arxiv.org/abs/2503.05865)), so f > (0.7–2.2)·10¹¹ GeV. **A breaking scale equal to v′ = 9·10¹⁰ GeV is about at the limit.** If the symmetry is gauged there is no such signal.
- **Unification.** Adding three families of partners in complete 45s and 10s lowers 1/α_G from 41 to 24–28. It stays perturbative. Complete multiplets do not move the M_t prediction (Pass 12979); splitting them by a factor 2 moves it by ~0.1 GeV.

## 6. What the tomotope itself gives

The automorphism group of the tomotope (order 96) was rebuilt from the published permutations.

| | |
|---|---|
| structure | three normal four-groups meeting trivially; six triplet representations, all real; one sextet |
| facets | tetrahedral and hemioctahedral groups, both S₄, sharing the S₃ of their common triangle |
| allowed by the theorem? | yes: every triplet is a real S₄ representation |

Take the common triangle's rotation as the charged-lepton symmetry and one reflection as the neutrino symmetry. The columns of mixing it can fix are:
- from the shared S₃ alone: (0, ½, ½), excluded because θ₁₃ ≠ 0;
- from either facet: also (⅔, ⅙, ⅙) and (⅓, ⅓, ⅓).

(⅔, ⅙, ⅙) gives sin²θ₁₂ = 0.318, which is 1.05σ from JUNO's 0.3092 ± 0.0087. (⅓, ⅓, ⅓) is off by 3.6σ.

**Scope.** This is ordinary S₄ phenomenology, already in the corpus from W(3,3) (Passes 11243–11254). The tomotope contributes a natural choice of subgroups, not a new prediction. What it did contribute is the idea behind §1.

## 7. The parallel track

- 5ab3c530a, aad42e40f: the six special vectors among 128 Golay completions form an octahedral graph, also detected by the tomotope's flag codes. Six vertices should not be confused with the three classes of a hemioctahedral facet.
- b936dc86c, 334d9116b: a unique invariant two-qubit form, and a conditional energy criterion selecting 4 of the 128 completions.
- Their note says their sign characters are not our family charges. Agreed; no identification is made here.

## 8. Status

| | |
|---|---|
| proved | parity + intact multiplets ⇒ family group ⊂ O(3), charges (1,0,−1), anomaly-free |
| removed | the conflict between family symmetry and SO(10); the factor-800 lepton problem |
| weakened | the neutron EDM as a decisive near-term test |
| blocked | explaining mass hierarchies with any such symmetry |
| open | origin of hierarchies, light Higgs, dark matter and baryogenesis tuning, gravity, cosmological constant |

Two searches found SO(3) family symmetry with left-right models ([arXiv:0901.0233](https://arxiv.org/abs/0901.0233)) and with SO(10) and an axion ([arXiv:1805.08048](https://arxiv.org/abs/1805.08048)), but not the statement that parity *forces* O(3). The proof is short, so it may well be known. The ledger is unchanged. Not a theory of everything.
