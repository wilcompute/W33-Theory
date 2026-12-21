# Pass 13043: a heavy mediator keeps the exchange self term inside the fit; no SO(10) element flips B−L alone; the role-complete 6D content fails Green–Schwarz; reading arXiv:2612.30255

Claude track, 21 December 2026. Follows [Pass 13042](PASS13042_ROUND.md). Scripts: `toe_pass13043.py`, `toe_pass13043_paper.py`; data
`data/toe_pass13043.json`, `data/toe_pass13043_paper.json`. No new parallel commits.

## 1. Self term of the exchange mass

Partners live on the cover C/2Λ and families on C/Λ. A bulk mediator of mass μ with propagator K0(μr), with the local zero-winding term
absent, gives M = Σ_t c_t T_t. The three nontrivial c_t are equal to 1e−15 on the hexagonal lattice. Self-term ratio ε = c₀/c and
predicted factor (3+ε)/(1−ε):

| μ (inverse minimal length) | ε | factor |
|---|---|---|
| 3 | 0.099 | 3.44 |
| 5 | 0.014 | 3.058 |
| **6** | 0.0053 | 3.021 |
| 7 | 0.0019 | 3.008 |
| 10 | 1e−4 | 3.0004 |

The fit (3.007 ± 0.023, i.e. ε = 0.0017 ± 0.0057) requires **μ ≳ 6** per minimal lattice length. The exchange is then exponentially
short-ranged, and the factor 3 emerges with corrections below 1%. Still assumed: the absence of a local (contact) mass. That needs a
symmetry forbidding a local X̄X term while allowing the winding-induced one, e.g. chirality-protected partners with a Hosotani-type
mass.

## 2. Internal sign flip for the full G162

In the Weyl group of D5 (permutations with an even number of sign changes on the Cartan of SO(10)):
- **no element** sends B−L → −(B−L) while fixing T3L and T3R;
- **no element** flips all three;
- every element that flips B−L also sends (T3R, T3L) → (±T3L, ±T3R), i.e. swaps left and right.

So the internal partner of the 180° rotation must be outer (charge conjugation C, 16 ↔ 16̄) or include an L↔R swap. With C:
- the odd B−L background is invariant under C × (180° rotation);
- ⟨φ⟩ and ⟨φ̄⟩ must be C-conjugate, which D-flatness favours;
- the Δ-side vacuum must be C-even. A T3R 45 is C-odd; a 54 + singlet is C-even.

## 3. Z2 roles and Green–Schwarz

The Z2 needed in Pass 13042 (X, Σ_b and the Δ-vacuum odd) clashes with the mass arrow i[a]×, which needs a Z2-even B−L 45 in the D mass.
So the two jobs need two separate 45s (Σ_a even, Σ_b odd), and Δ needs a third 45 (T3R) or a 54. Scanning (n10 ≤ 12, 3 ≤ n16 ≤ 14,
n45 = 3–6, n54 ≤ 2) with n45 ≥ 4, or n45 ≥ 3 with n54 ≥ 1: **no content passes Green–Schwarz with one tensor and H₀ ≥ 0.** This is a real
tension for the 6D completion. Escapes, not computed: more tensor multiplets (T > 1), a different gauge group in the bulk, or a 4D
rather than 6D completion.

## 4. Reading arXiv:2612.30255 (De Luca, Silverstein, Torroba, 18 December 2026)

**What it is.** An explicit metastable de Sitter vacuum of M theory, Λ/M₄² ≃ 7 × 10⁻³⁵. The setup:
- **space:** a twisted torus (nilmanifold, twist N = 4) times four circles, with discrete quotients that produce four OM5⁻ planes and one
  Hořava–Witten E8 wall;
- **first balance:** curvature, OM5 tension and OM5-sourced flux complete a square, dual to the type IIB (GKP) flux condition;
- **second balance:** Scherk–Schwarz Casimir energy, three further fluxes and the E8 wall's magnetic energy;
- **stability:** checked for all KK modes up to 0.12/ℓ₁₁;
- **authorship:** largely generated with a frontier OpenAI model and audited by the authors, with Python and Lean supplements
  (github.com/gbdl/ds-frontier).
- **particle physics:** variants (not in the repository) give SU(3)c × SU(2)L, massless hypercharge and three chiral families on the
  wall. Gauge couplings are too weak and electroweak symmetry is unbroken.

**Links to our work, checked or stated precisely:**

| their ingredient | our counterpart | status |
|---|---|---|
| flat E6 wall bundle with Wilson lines (D,D,D), (S,S,S) in SU(3)³/Z3: qutrit clock and shift, commutators cancelling only in the diagonal Z3 | the qutrit Heisenberg group Δ(27) ⊂ G162 of our families; the Z2 Pauli-pair holonomy of Pass 13036 | same construction one prime up |
| Chern–Simons period −1/3 of that bundle | — | **reproduced independently: −0.333332** |
| fractional bulk flux p′₃ = 20/3 forced by it | our record that the order-3 twist is E8's only anomalous prime twist (Holotrade 68df33f) | a parallel, not an identity: theirs is a wall CS period, ours a VOA level-matching anomaly |
| (D⊗D̄, S⊗S̄) on the 27 | Bell decomposition of Pass 13036 | **each bifundamental carries all nine Z3² characters once** (7e−16); a Z3² twirl would split 8 : −1, not 3 : −1 |
| nilmanifold with twist N, fibre momentum n | magnetised torus with flux N·n | standard; their N = 4 with n = 3 gives our **12 flux units** |
| glides A, B include half translations x+½, y+½ | the half-period quotient of Pass 13042 | similar ingredient, but theirs include reflections, and the base is rectangular with X/Y ≃ 203, not hexagonal |
| element J: e_j → −e_{−j} in each SU(3) | the 180° rotation (parity) on our qutrit | same operator |
| c = diag(−1,−1,1) in SU(3)_m | the SU(3) involution of Pass 13037 | same element |
| Scherk–Schwarz Casimir with bosons and fermions adding | our 6D shape counts (13035–38) | same mechanism; they use it for the volume, we for τ |

**What we can use.**
1. A concrete top-down setting in which (i) twelve-flux magnetic modes arise as fibre modes of a twist-4 nilmanifold, (ii) qutrit
   Heisenberg Wilson lines are consistent inside E6 ⊂ E8, and (iii) Scherk–Schwarz Casimir energy stabilises shapes. All three are
   ingredients of our flavour construction.
2. A warning: their shape is stabilised far from hexagonal (X/Y ≃ 203). Our model needs a hexagonal base to 0.3%. Their mechanism
   would have to be modified, e.g. a twisted torus over a hexagonal base with a rotation-compatible flux set.
3. Their wall SU(3)_m × E6 split is the E8 ⊃ SU(3) × E6 of Pass 13038 (family SU(3) Klein lines), with E6 ⊃ SO(10) × U(1) holding our
   16s and 10s.

## Status

- **Shown:** a mediator with μ ≳ 6 per lattice length keeps the self term within the fit.
- **No-go:** an inner B−L flip with both SU(2)s preserved does not exist (C is needed).
- **Tension:** the role-complete content fails Green–Schwarz with T = 1.
- **The paper:** read in full for its mechanism, bundle and conclusions; its key Chern–Simons number was reproduced. It supplies the
  same qutrit Heisenberg and flux-12 building blocks in a stabilised M-theory vacuum, with a non-hexagonal shape.

This is not a theory of everything.
