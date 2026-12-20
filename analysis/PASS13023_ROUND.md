# Pass 13023: the qutrit Clifford phase selects the model's shapes; true loop functions; a 1000-set null

Claude track, 20 December 2026. Follows [Pass 13022](PASS13022_ROUND.md). No new parallel commits since 7b214cb3c.

## 1. The lepton diagonal term is forbidden by a Clifford character (`toe_pass13023_clifford.py`, `_clifford_check.py`)

Pass 13022 left one problem: Δ(54) also allows δ_ijk in the lepton partner mass, and the data need it below 2e-3 of the |ε_ijk| term.

The qutrit Clifford group (order 648, the W(3,3) point stabiliser, Pass 11105) contains the quadratic phase D = diag(ω^{c²}) =
diag(1, ω, ω):
- on δ_iii it gives ω^{3c²} = 1;
- on the triple of distinct points (0, 1, 2) it gives ω^{0+1+4} = ω².

Give the arrow field a the character χ(D) = ω. Then G162 = ⟨P, Q, R, D⟩ = Δ(27)⋊Z6, of order 162 and index 4 in the Clifford group,
allows exactly:

| term | allowed tensors | the model uses |
|---|---|---|
| X X a (leptons) | \|ε\| only | 3S + \|a\|∘ |
| X X a Σ, Σ odd under R | ε only | i[a]× |
| X X s (partner masses) | δ only | diagonal S (explains why S is diagonal in the fixed-point basis) |
| ψ X̃ φ | identity only | equal couplings |

With χ(D) = 1 the lepton arrow would be δ (wrong); with ω² there is no arrow at all.

**Checks:**
- Closing the group on (matrix, character) pairs gives order 162 with 0 clashes, so the character is consistent.
- The neutrino triplet mass M_T = μ_T + sS + t|a|∘ of Pass 13015 also has exactly the allowed shapes.

**Scope:**
- The quadratic phase is **not** a symmetry of the heterotic Z3 selection rule (Pass 11105: Σc² ≡ 2 on the collinear triple), so
  this is a field-theory flavour symmetry.
- A natural home is the modular T transformation acting on the qutrit, as in the magnetized-torus and Weil-representation
  structures already in the corpus. This identification is not built here.
- Pass 11225 lists Δ(162)-type groups among the residual symmetries it scanned, but does not use any as a selection rule on
  coupling tensors.

## 2. True loop functions (`toe_pass13023_loopfns.py`)

The random N(0,1) loop functions are replaced by the mass dependence of 2109.01630 (eqs. 14–16, 26):
- each function is (μ_R²/M²)·[ln²(M²/μ_R²) − 6 ln(M²/μ_R²) + 7π²/3 − 10], capped at its M = μ_R value for lighter partners, with
  μ_R = v′;
- the gauge-type F and G terms carry the factor 0.13; the Yukawa-type H term carries 1. The old estimator multiplied all terms by
  0.13 and so underweighted H.

Partner masses (log₁₀ GeV): up 11.87, 14.52, 17.24; down 10.10, 11.97, 13.26. Universal couplings give θ̄ = 1.4e-21, i.e. zero.

| shape | tolerance, random loop functions (13022) | tolerance, physical loop functions |
|---|---|---|
| S | ≥1 | ≥1 |
| i[a]×, [a]× | 0.4–1 | 0.17–0.5 |
| \|a\|∘ | 1.0e-4 | **1.6e-3** |
| a aᵀ | 4e-2 | 2.5e-3 |
| random Hermitian | 2.1e-4 | **3.2e-5** |

The model's own dangerous shapes are 16× safer than estimated, while generic noise is 7× more dangerous.

## 3. Corrections under G162 + twist charge (`toe_pass13023_corrections.py`, `_corr_phys.py`)

- Only t³ and a³ survive (χ(D) forbids t²a and ta²).
- **Correction to 13022:** t³ is not purely S-shaped. Two of its five invariants have off-diagonal entries (1.3e-3, 2.9e-4 relative).
  With the old estimator the worst gave θ̄ = 2.4e-11, a margin of only 5.
- With the physical loop functions the five together give θ̄ = 1.0e-12 (median; 95th percentile 1.8e-12, over random O(1)
  coefficients). That is a **margin of about 70–120**.
- a³ gives about 1e-22.

## 4. Direct Yukawas (`toe_pass13023_direct.py`)

ψψφφ needs two flavour fields, and χ(D) leaves only t·t. Its three invariants are:
- one diagonal, ∝ t_i² (S²-shaped);
- two purely off-diagonal, with relative 1–2 entry 2e-3.

Size: δy = (v′/M_Pl)(t/M_Pl)² = 2.2e-9, which is 6.6e-4 of y_u and 3e-4 of y_d. Higgs parity makes it Hermitian, so tree-level θ̄ = 0.
The off-diagonal part is about 1.5e-7 of the light 1–2 Yukawa. Scaling against the generic two-loop tolerance (3e-5) gives
θ̄ ≲ 6e-13. This is an **estimate by analogy**, because direct couplings are not part of the DDP calculation.

## 5. Statistics: the null the review asked for (`research/flavour_check/gst_null.py`, 1000 sets each)

| null | χ² < 5 | χ² ≤ data (1.0) |
|---|---|---|
| A: \|V_us\| within ±10% of √(m_d/m_s) | 15/1000 | 1/1000 |
| B: angles fixed, phase random | 35/1000 | 15/1000 |

The genuine quark content is the CKM phase, with a chance of 1.5–3.5%, before the cost of the 819-texture search. The draft now says
this.

## 6. Draft–code consistency

Fixed in `flavour_note.tex`:
- Eq. 1 now states the doubling from U and Q and the third-family Q mixing (x_D 0.009 → 0.012).
- The γ error now distinguishes statistical (0.3–0.4°) from the falsification range.
- The sign choice sp is disclosed (χ² 2.65 vs 2.69), as is M_U1 = 1.8e17 GeV above the matching scale.
- The strong-CP section is rewritten with the physical tolerances and the G162 mechanism.

Still open: a fit with M_Q ≠ M_U, and the 819-texture search recalibrated on 1000 sets (expensive; not run).

## 7. Factor 3

The Clifford Fourier element maps δ to (δ + |ε|)/√3, which fixes a same-point to cross-point ratio of 1, not 3. No group-theory
source of the factor was found. The ratio can be restated as the S term entering leptons 3× more strongly relative to the arrow
than in quarks. It stays open.

## Status

One symmetry (G162 on the three fixed points, plus the twist charge) now produces every shape in the mass ansatz and forbids
everything the data exclude. With the true loop functions it keeps θ̄ about 100× below the limit at a Planck cutoff. Remaining
assumptions:
- the quadratic phase as a field-theory symmetry;
- the factor 3;
- Re M_D ∝ M_U, the alignment of the two mass flavons;
- the neutral-45 problem in string completions.

This is not a theory of everything.
