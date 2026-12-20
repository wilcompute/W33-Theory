# Pass 13022: what protects equal family couplings; families at fixed points; a hostile review

Claude track, 20 December 2026. Follows [Pass 13021](PASS13021_ROUND.md) and reads the parallel commit 7b214cb3c
([FAMILY_FLUX_TESTS.md](../research/coherent_pencil_20261218/FAMILY_FLUX_TESTS.md)). That commit shows that the 45 is neutral under the
family flux of the 13021 torus, so the flux cannot make three 45 partners. It also shows that Higgs profiles periodic under the
one-third translations keep the couplings exactly scalar.

## 1. Which deviations from equal couplings matter (`toe_pass13022_protect.py`, `toe_pass13022_second.py`)

The couplings are X = x(1 + ε D) for fixed shapes D. θ̄ is computed as in 13021, from the 2109.01630 traces with random O(1) loop
functions. Tolerance is the ε that gives θ̄ = 1.2e-10, relative to x.

| shape D | tolerance (both sectors) | down only |
|---|---|---|
| S, S² | ≥1 | ≥1 |
| [a]× (real), i[a]×, i[S,[a]×], {S,i[a]×} | ≥0.17 | ≥1 |
| Hermitian part of M_D | ≥1 | ≥1 |
| a aᵀ, (|a|∘)², [a]×² | 0.04–0.05 | 0.05 |
| **\|a\|∘**, {S,\|a\|∘}, S\|a\|∘S | **1.0e-4** | **8e-5** |
| random Hermitian (control) | 2.1e-4 | 1.7e-4 |

Only one family of shapes is dangerous: the symmetric arrow pattern |a|∘ and its products with S. The review (F1) said S4 allows a
dangerous [a]×-shaped dimension-5 correction. The table shows the [a]× shape is harmless. The real danger is |a|∘, and S4 alone cannot
forbid it, because the lepton mass 3S+|a|∘ needs the arrow in exactly the symmetric channel.

## 2. Families at the three fixed points of T²/Z3 (`toe_pass13022_fixed.py`)

Fixed-point multiplicity does not depend on gauge charge, so 16s, 10s and 45s all come three times. This avoids the neutral-45
obstruction of 7b214cb3c, at least in a field-theory orbifold. In heterotic strings a twisted 45 is not massless at level 1, the same
problem as the parallel track's 3875.

The flavour group Δ(54) (generators translation, space-group phase and reflection) is already in this project. Pass 11105 identifies
it as the flavour group of the Z3 torus, from hep-ph/0611020, and Pass 11615 has the texture a·diag(h) + b·|ε|h. Here are the
invariant counts:

| assignment | invariants |
|---|---|
| ψ (θ), partner (θ²), Higgs (bulk) | **1, the identity**: equal couplings by symmetry |
| ψ, partner, Higgs all θ | 2 (not universal) |
| ψ θ, partner θ, Higgs bulk | 0 |
| X X a | 2: δ_ijk and \|ε_ijk\|, symmetric (the lepton arrow) |
| X X a Σ with Σ odd under the reflection | 1: **ε_ijk only** (the quark arrow i[a]×) |

So the same group explains three things:
- why the quark arrow is antisymmetric and comes with the B−L vacuum Σ;
- why the lepton arrow is symmetric;
- why the light–heavy couplings are equal.

The catch: Δ(54) also allows δ_ijk, which gives a term d·diag(a) in M_Δ. The data exclude it (`research/flavour_check/clebsch_three.py`).
χ² rises from 2.65 to 3169 at |d| = 0.1, to 14,500 at 0.3 and to 40,000 at 1, so |d| ≲ 2e-3. In string orbifolds the same-point (δ)
coupling is the unsuppressed one and the different-point (|ε|) coupling is exponentially small, the opposite of what the leptons need.
This is open and points to a bulk-mediated lepton arrow.

## 3. A concrete charge assignment (answers review F1; `toe_pass13022_charges.py`)

Use the twist charge mod 3, which the orbifold provides:

| field | charge |
|---|---|
| ψ | 1 |
| X(10), X̃(45) | 2 |
| φ, Σ | 0 |
| all flavour fields s, t, a | 2 |

- **Allowed:** every term the model needs (ψXφ, ψX̃φ, XXs, X̃X̃t, XXaΣ, XXa).
- **Corrections to the couplings:** every family-dependent correction needs **three** flavour fields.
- **Sizes relative to x**, with the fitted scales (t = 1.75e17, s = M_D1, a = 4.2e12 GeV) and cutoff 2.4e18 GeV:
  - The largest is ψXφ t³, with relative size 3.0e-2. It has the harmless S shape, but it moves the down fit (see §4).
  - The worst dangerous (|a|∘-type) one is ψXφ a t², at 7.2e-7, against a tolerance of 8e-5. That is a margin of about 110.
- **Direct Yukawas** ψψφφ appear first with two flavour fields (dimension 7). Locality makes them diagonal, Higgs parity makes them
  Hermitian, so tree-level θ̄ = 0. The two-loop effect is **not computed**.
- **Condition:** the cutoff must be near the Planck mass. The first up partner at 1.75e17 GeV (review, undisclosed before) needs this
  anyway.

**Correction within this pass.** My first estimate (1.8e-6, margin 60) used the absolute rather than the relative deviation. The
reviewer's point is right: the down sector is amplified by 1/x_D ≈ 77. Without the twist charge the linear |a|∘ term would be 1.4e-4,
above the 8e-5 tolerance, so a symmetry beyond S4 is needed. The orbifold twist provides it.

## 4. Do the data see unequal couplings? (`research/flavour_check/nonuniversal.py`)

Up couplings x_u·diag(1+e₁, 1+e₂, 1−e₁−e₂), refit with full running. At tree level this is equivalent to M_U = S(1+e)⁻² while M_D keeps S.

| e | 0.03 | 0.10 | 0.30 |
|---|---|---|---|
| Δχ² along e₁ (− / +) | 0.6 / 1.8 | 14.5 / 13.2 | 228 / 73 |
| Δχ² along e₂ (− / +) | 1.9 / 0.6 | 15.7 / 11.6 | 115 / 114 |

The fit enforces the shared S between up and down partners to about 3% (1σ). One direction is blind, a common shift of the first two
families against the top partner. Freeing it gives χ² 2.24 at e = (−0.60, −0.60). The 3% correction ψXφ t³ of §3 is therefore at the
edge of what the fit tolerates.

## 5. The factor 3 (`research/flavour_check/clebsch_three.py`)

Single SO(10) operators on 10 = (6,1,1)+(1,2,2) give a ratio of Δ to D of 1 (singlet), −3/2 (54) or 9/4 (54²). (B−L)² and T3R²
act on one block only. Fits with c fixed:

| c | 3 | 1 | 3/2 | 9/4 |
|---|---|---|---|---|
| χ² (s = +1 / −1) | 2.65 / 2.69 | 21,335 / 21,283 | 7,272 / 7,212 | 1,385 / 1,348 |

The factor 3 is **not a Clebsch coefficient of the 10**. It would be one for a 4 of SU(4), since T15 gives lepton = −3 × quark, but
gauge running excluded partners in a 16 (Pass 13012). The relative sign s of the lepton arrow is not determined (2.65 vs 2.69).

## 6. Hostile review

Full summary: [REVIEW_20261220_FRESH_CONTEXT.md](../manuscripts/flavour_note/REVIEW_20261220_FRESH_CONTEXT.md). It was run by a
fresh-context instance, so the other assistant's review is still welcome.

**Confirmed by the reviewer:**
- the loop coefficients;
- the universal-coupling θ̄ cancellation;
- the crossed diagrams (robust to misaligned M_Q);
- no M_U → M_D transfer at one loop.

**Accepted and fixed in the draft (recompiled):**
- The title and abstract drop "one CP-odd family vector": i[a]× is the general imaginary part.
- The significance now names the Gatto–Sartori–Tonin relation (V_us = √(m_d/m_s)). The genuine content is γ given the angles, about
  1% chance.
- γ is now called a post-diction within a texture chosen after the data.
- Added citations: 0910.5127 and 1307.0710 (real/imaginary entries, right unitarity triangle, strong CP). Abstracts were checked via
  the arXiv API.
- The strong-CP section now states the relative-deviation point, the shape table, the orbifold protection and the cutoff condition.
- The factor 3 is now stated not to be a Clebsch of the 10.

**Still open from the review:**
- the true loop functions of 2109.01630 instead of random O(1) values;
- Eq. 1 vs the code (2x_U², c_Q);
- the fit with M_Q ≠ M_U;
- one consistent γ error;
- counting the sp sign and the V_us branch;
- 10³ calibration sets for the 819-texture search;
- Davidson–Wali and Koide–Fusaoka (unverified);
- novelty of the universal-coupling cancellation against 1803.08119 and 2012.13416.

**Reconciling 13017 and 13021:** 13017's tiny estimate covered S-shaped (running) corrections, and 13021's 1e-2 concern covered
generic shapes. The shape table of §1 resolves both.

## Status

The strong-CP claim no longer rests on an assumption. It rests on a stated mechanism (fixed points, twist charge, Planck cutoff) with
a margin of about 100. That mechanism brings two new problems: the lepton δ_ijk term must be absent to 2e-3, and the third-order S
correction sits at the 3% edge of the fit. Gravity, the hierarchy origin and the matter source remain open; this is not a theory of
everything.
