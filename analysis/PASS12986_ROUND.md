# Pass 12986 — Stress tests of the SO(3) model: neutrinos work, hierarchies can come from powers, but the simplest potential fails and the next order of θ̄ is not negligible

> **Updated by Pass 12987.** The estimate 10⁻²⁵·c in §1 used mass functions that do not decouple. A determinant argument suppresses the term by the second partner mass, giving ~10⁻³⁰–10⁻²⁸ e·cm. The universal mass of §4 is absent for zero modes on a flux-3 sphere.

Claude track. Scripts: `analysis/toe_pass12986_{round,structure}.py`. Data: `data/toe_pass12986_*.json`. Test: `tests/test_toe_pass12986.py`.

## 1. The next order of θ̄ (item 3): a correction

Pass 12985 proved that θ̄ vanishes for a universal coupling at the order computed in [arXiv:2610.39697](https://arxiv.org/abs/2610.39697).

**The zero holds for all two-loop Yukawa diagrams (exact count).** With a universal coupling, a CP-odd quantity needs up and down partners to alternate along the quark line (D-U-D in the up mass, U-D-U in the down mass). Counting Higgs number at every vertex, **no one-particle-irreducible diagram of that type exists.** The same count returns exactly the diagram types listed in that paper (UUU, UDD, DDU and their mirrors), which checks it. The reducible ones are products of Hermitian corrections, whose determinant is real.

**One loop further the argument stops.** A gluon linking the two loops makes U-D-U irreducible. Estimate, with unit loop coefficient c = 1 and modelled mass functions:

| | median | allowed today |
|---|---|---|
| θ̄ | 7·10⁻¹⁰ · c | |
| \|d_n\| | **1·10⁻²⁵ · c e·cm** | 9% at c = 1 |

- It is dominated by the top partner near v′ and does not depend on x_d.
- The median meets the present limit for c ≈ 0.2. The coefficient has not been computed.
- **Withdrawn from Pass 12985:** "100% allowed", and "a neutron EDM above 10⁻²⁷ would disfavour the model". The model is safer than generic ones by one to several orders, not immune. For c between 0.01 and 1 it predicts 10⁻²⁷–10⁻²⁵ e·cm, **within reach of n2EDM.**

## 2. Where could the sizes come from? (item 1)

**Powers of ordinary numbers are enough.** Let the three vectors have random sizes of order one, with no hierarchy put in. Let down-type partner masses scale as size^(2k) and up-type as size^(4k). Only two overall scales are free.

| k | P | relative to no parity (8 settings) |
|---|---|---|
| 1 | 1·10⁻⁶ (2 hits) | 0.02 |
| 2 | 2.7·10⁻⁵ (54) | 0.43 |
| **3** | 3.2·10⁻⁵ (65) | **0.51** |
| 4 | 2.3·10⁻⁵ (47) | 0.37 |

The general idea is known ([von Gersdorff, arXiv:1705.05430](https://arxiv.org/abs/1705.05430)): products of random matrices are hierarchical. What is added is its use with the parity-fixed SO(3) structure.

**The simplest potential does not give the needed directions.** In 6584 minima of the general renormalisable potential for three vectors with separate reflections (random couplings):
- 38% of pairs are parallel, 35% orthogonal;
- 17% have all three pairs at generic angles.

With these directions the quark fit drops to 0–2 hits (≤ 0.02). **Orthogonal vectors give no mixing and parallel ones give massless quarks.** Something beyond this potential must set the directions.

## 3. Neutrinos with their own vectors (item 2): this works

| | P | relative to structureless neutrinos |
|---|---|---|
| quark directions (Pass 12985) | 2–6·10⁻⁵ | 0.1–0.3 |
| own vectors, three | 1.2·10⁻³ | 6 |
| **own vectors, two (rank 2)** | **1.3·10⁻³** (1515 hits) | **7** |

- **Prediction (rank 2): lightest neutrino massless, normal ordering, Σm_ν = 0.057–0.061 eV, m_ββ = 2–4 meV.**
- The gain comes from the mass ratio: two vectors of unequal size give m₂/m₃ ≈ 0.17 easily. The angles remain unpredicted.
- Rank 2 is also what makes N₁ light enough to be dark matter (Pass 12985).
- Σm_ν = 0.06 eV is the minimum for normal ordering. Cosmology below 0.055 eV would exclude it.

## 4. The unwanted universal mass (item 4): a real problem

- **No symmetry can forbid it.** φφ† and |φ|² times the unit matrix carry the same charge under any symmetry. Whatever allows the first allows the second.
- **Size allowed**, relative to the largest partner mass: about 10⁻⁵ for up-type (relative fit 0.24) and 10⁻² for down-type. At 10⁻⁴ for up-type the fit is down to 0.09. A typical loop, 6·10⁻³ for both, gives no fit at all.
- **Possible way out:** singlet messenger fields produce φφ† but no unit matrix at tree level. Loops then bring it back at ~10⁻², too much for up-type quarks, unless supersymmetry protects the mass terms. Superpartners above v′ do not disturb the top-mass prediction (Pass 12979). Not constructed here.
- The same objection applies to the powers in §2: lower powers are never forbidden by symmetry.

## 5. Where could the symmetry come from? (item 5)

| source | verdict |
|---|---|
| E₈ ⊃ SO(10)×SU(4) | triplets of 16 and 10, but a single 45: no up-type partners |
| SO(30) ⊃ SO(10)×SO(3) | a triplet of 54, but no 16 |
| **sphere with magnetic flux** | **flux n gives n families in one multiplet of spin (n−1)/2. For n = 3: three families, one SO(3) vector, real.** |

The sphere links two facts: parity with complete multiplets needs a real family representation (Pass 12984), and on the sphere that means an odd number of families. The counting of zero modes is standard; a recent example is [arXiv:2609.02907](https://arxiv.org/abs/2609.02907). **Obstacle:** the partners are real multiplets, so they carry no flux, and neutral fermions on a sphere have half-integer spin. They cannot form SO(3) vectors without an extra charge.

**Two exact constraints on the partners:**
- With one real multiplet (45, 10) per family, parity and symmetry of the mass matrix make it real, so **there is no CKM phase.** CP violation needs an SO(10) adjoint vev, which couples families antisymmetrically.
- Doubling the partners avoids this but lowers 1/α_G from 26 to 5.5 at one loop, close to losing perturbativity.

## 6. Status

| | |
|---|---|
| stronger | θ̄ = 0 for all two-loop Yukawa diagrams; neutrino sector; hierarchies without hierarchical inputs |
| weaker | neutron EDM not automatically safe; simplest potential fails; universal mass needs supersymmetry or tuning |
| decisive next | the coefficient c; an n2EDM result |

No new commits from the parallel track since Pass 12985. The ledger is unchanged. Not a theory of everything.
