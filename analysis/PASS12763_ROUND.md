# Pass 12763 (Claude track): the Standard-Model qutrit code rebuilt from scratch (6.25ε³ and threshold 0.230 reproduced), its logical errors as four-fermion operators, three generations, the no-jump eye, an essay

- **Scripts:** `analysis/explore_pass12763_round.py` and `analysis/explore_pass12763_ops.py` → `data/explore_pass12763_*.json`.
- **Tests:** `tests/test_toe_pass12763.py` (4 pass).
- **Essay:** `analysis/ESSAY_where_ternary_matters.md`.

## 1. The SM code, independently built
- **Generator rows:** from the 15 SO(10) spinor weights (νᶜ removed), the sign bits s₁…s₄ plus the all-ones logical row, over GF(3). The charge-valued rows q mod 3 did not work.
- **Triorthogonality:** a search over coefficients c_j ∈ {1, 2} found 2 patterns making the matrix weighted-triorthogonal; the first is (1,1,2,1,2,2,1,1,2,2,1,2,1,1,2).
- **Code parameters:** dual(G₀) has dimension 11 and dual(G) dimension 10, so k = 1. Full enumeration of the 3¹¹ dual vectors gives **Z-distance 3**.
- **Exact distillation curve** from the weight enumerator, with Z-noise ε/2 per non-identity power:
  - **50 logical weight-3 patterns on 25 supports**, so **ε_out ≈ 6.250 ε³**;
  - **threshold 0.2298**.
- **Verdict:** this is an exact, independent reproduction of Prakash–Ramya's 6.25ε³ and 0.230 (against 35ε³ for qubit 15-to-1). The coefficients used in Pass 12762's pipelines are now verified.

## 2. Minimal logical errors as four-fermion operators
- **Labelling:** the qudits map to fields as Q × 6, u^c × 3, d^c × 3, L × 2 and e^c × 1. Signs come from the pattern values (1 = ψ, 2 = ψ†), and νᶜ's power is the logical inner product.
- **Gauge-neutral operators:** **14 of the 50 patterns, on 7 of the 25 supports, are gauge-neutral** (Y = Q = T₃L = 0 and colour-neutral) and conserve both B and L:
  - (L L)(e^c νᶜ), on 1 support;
  - (L Q)(d^c νᶜ), on 3 supports;
  - (Q u^c)(L̄ ν̄ᶜ), on 3 supports.

  These are lepton–quark scalar four-fermion operators of the SMEFT type.
- **Not neutral:** the other 18 supports carry net Y and colour in this convention. They are not gauge-invariant as written, so the convention is flagged and no stronger claim is made.

## 3. Three generations
- **Z₃ family charge:** a Z₃ family charge f ∈ {0, 1, 2} over the 48 = 16 × 3 weights has **all mixed cubic sums ≡ 0 mod 3** with the SO(10) charges. The Z₃ family symmetry is anomaly-free in this sense.
- **Flavour-universal code:** removing the three νᶜ with *shared* stabilizer rows gives a 45-qudit, k = 3 code with a **weight-2 logical error (d = 2)**.
- **Comparison:** only the block-diagonal direct sum keeps d = 3 ([[45,3,3]]₃).
- **Verdict:** a flavour-universal structure costs distance.

## 4. The no-jump code opens the eye
- **Channel:** 1-tap ISI, y_k = (1 − α)x_k + αx_{k−1}, levels {0, ½, 1}. Vertical eye opening:

  | α | 0.1 | 0.2 | 0.3 | 0.4 |
  |---|---|---|---|---|
  | unconstrained | 0.350 | 0.200 | 0.050 | **closed (−0.100)** |
  | no-jump | 0.400 | 0.300 | 0.200 | **0.100** |

- **Verdict:** the gain is ×1.14, ×1.5 and ×4.0 for α = 0.1–0.3, and at strong ISI the no-jump code opens an eye that would otherwise be closed. That is a signal-integrity benefit on top of the halved switching energy.

## 5. The essay
`ESSAY_where_ternary_matters.md` separates where ternary loses (arithmetic, links outside a noise window, today's quantum hardware, black-hole "trits") from where it matters:
- holographic perfect tensors and radix economy;
- the perfect Golay code;
- the Standard Model as a triorthogonal qutrit code;
- oscillator memories at 10 dB;
- DNA trits and no-jump wires.

Its conclusion is that ternary wins where the *structure* is ternary, not the arithmetic.

Sources: Prakash–Ramya 2610.21879; Prakash–Saha 2403.06228; Bravyi–Haah (triorthogonal codes); Campbell–Anwar–Browne (qudit magic states).
