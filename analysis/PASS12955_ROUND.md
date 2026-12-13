# Pass 12955 — The top loop selects exact rank-1 magnetic vacua; relative Wilson lines then give a degenerate light pair (transpose-parity theorem); the full chain fails (0/360); CP violation becomes generic

Claude track. Scripts:
- `analysis/toe_pass12955_top_loop_vacuum.py`
- `analysis/toe_pass12955_square_wilson_scaling.py`
- `analysis/toe_pass12955_full_chain.py`

Each writes the matching `data/toe_pass12955_*.json`. Test: `tests/test_toe_pass12955.py`.

## 0. Parallel commits read in full

**e765f218f:**
- relative Wilson lines unlock all nine bilinear directions (rank 9 for δ ≠ 0);
- a common shift is isometric;
- a Fisher-information relative stiffness;
- E₆ F/D-flat constraints: the hierarchy is a modulus, not selected.

**60662d1e0:**
- §4: relative Wilson lines on the C₃ vacuum give a light third family ∝ δ², but the middle family is too heavy (0.63).
- §5: transpose parity D(−δ) = D(δ)ᵀ.
- §6 **correctly refines Pass 12954.** With a dynamical norm and a *local sextic*, the shape objective is β³/γ², and the diffuse vacuum is 4.75 times deeper in energy. Their caveat leaves gauge quartics and non-local norm stabilisers open.

## 1. Which stabiliser? Quartic-only radial potentials (answers 60662d1e0 §6)

**Potential:** V = a r + q(h) r² with q = λ₀ + λβ − κT.
- λ₀ is a shape-independent quartic, for example a zero-mode gauge quartic.
- T = Tr(YY†)² = Σsᵢ⁴ is the top-loop Coleman–Weinberg quartic.

For a < 0, V_min = −a²/4q(h). **The shape objective is therefore exactly min(λβ − κT), for any λ₀ > 0, with no sextic.** Under this stabiliser the fixed-norm results of Pass 12954 are exact. The parallel track's objection applies to local-sextic stabilisation only.

**Exact result (from the isometry of 35192561d):** at unit norm, T ≤ (Σs²)² ≤ c², with equality iff Y is rank 1 and h lies in the range of M, i.e. **h = proj(ψ²)**. The top loop selects perfect squares.

**Numerical scan (positive local quartic, λ = 1):**

| κ/λ | vacuum |
|---|---|
| 0 | parallel's democratic (1, 0.73, 0.58) |
| 0.05–0.5 | degenerate light pair, e.g. (1, 0.35, 0.35) at 0.5 |
| **≥ 1** | **exact rank 1**: s₂, s₃ < 3·10⁻⁸; T/c² → 0.99995 |

The transition is first-order, with no hierarchical window in between. At large κ the local quartic's pull goes entirely into the six uncoupled Higgs directions, so Y stays exactly rank 1 instead of acquiring s₂ ∝ λ/κ.

**Prior art:** the minimum principle over dynamical Yukawas gives one heavy family and CKM = 1 ([Alonso–Gavela–Isidori–Maiani, arXiv:1306.5927](https://arxiv.org/abs/1306.5927); [Alonso–Gavela–Merlo–Rigolin, JHEP 07 (2011) 012](https://www.research.unipd.it/retrieve/e14fb268-2747-3de1-e053-1705fe0ac030/JHEP2011-07-012.pdf); the idea goes back to [Anselm–Berezhiani, hep-ph/9605400](https://arxiv.org/abs/hep-ph/9605400)). **The leading-order pattern of Passes 12954–12955 is that known result, realised geometrically.** What the magnetic geometry would have to add is the corrections.

## 2. Transpose-parity theorem: a rank-1 vacuum gives a degenerate light pair

D(−δ) = D(δ)ᵀ (60662d1e0 §5), so the O(δ) correction is antisymmetric. Compressed onto the two directions orthogonal to the heavy one, an antisymmetric 2×2 matrix has **equal singular values**. A rank-1 vacuum plus relative Wilson lines therefore gives **(1, aδ, aδ) + O(δ²)**, never (1, δ, δ²).

**Check (12 random ψ, 12 random directions):**
- s₂ ∝ δ^1.05 and s₃ ∝ δ^0.95 (medians);
- s₃/s₂ = 0.91–0.99 at δ = 0.01.

**Corollary:** a rank-2 vacuum (1, s₂, 0) has a 1×1 compressed light block. A 1×1 antisymmetric matrix vanishes, so the third mass is O(δ²), which is the parallel track's δ² law. **One-hierarchy-at-a-time:**
- rank-1 vacua: m₃/m₂ → 1;
- rank-2 vacua: m₃ ∝ δ², but m₂ is set by the vacuum.

## 3. Full chain fails

**Setup:** maximise β + κT (negative local quartic plus top loop, quartic-only radial potential). Then apply relative Wilson lines, with up on v₁ and down on v₂, as in 60662d1e0.
- Already at κ ≥ 0.1 every vacuum is exact rank 1. The discrete s₂ ∈ {0.0186, 0.0322, 0.0557} of Pass 12954 survive only at κ = 0.
- **0 of 360** configurations (vacua × δ ∈ [0.005, 0.1] × orientation) put all seven quark observables within 0.5 dex.
- The best misses by **2.5 dex**, on m_s/m_b.

## 4. CP (item 3): generic once Wilson lines are on

Without Wilson lines, J = 0 (Pass 12954). With relative Wilson lines and complex vacua:
- |J| has median 1.3·10⁻⁴ and maximum 7·10⁻³;
- 24% of configurations lie in [10⁻⁵, 10⁻⁴]; the observed value is 3.1·10⁻⁵.

**CP violation needs no extra input in this construction; the masses are what fail.**

## 5. Leptons (item 4)

The degenerate-pair theorem applies equally to charged leptons: m_μ/m_τ = 1/17 and m_e/m_μ = 1/207 need a hierarchy. **A rank-1 vacuum plus Wilson lines fails for charged leptons.**

A Majorana Weinberg operator pairs a species with itself, so it has no relative shift and no antisymmetric part. The pseudo-Dirac reading of the degenerate pair (L_e − L_μ − L_τ-like) is therefore **not available for Majorana neutrinos.** The parallel track's conditional seesaw (60662d1e0 §5) remains the neutrino comparator.

## 6. 4D quartic-zero compatibility (item 5): argument only

With the quartic-only radial potential, the 4D Higgs quartic is λ_SM = q(h_vac) = min over shapes of q. Since the top-loop term is the most negative along perfect squares, the condition λ(μ₀) = 0 is where the **rank-1 (top-only) shape** first becomes flat. The quartic zero and rank-1 selection would then coincide, which is consistent with the programme's μ₀. This is an argument only: no running of κ(μ) and λ(μ) through the KK threshold was done.

## Status

- **Magnetic flavour:** leading order (one heavy family, CKM = 1) is robust and known. Every tested correction mechanism fails at least one hierarchy: local quartic, top loop, relative Wilson lines, and combinations of them.
- **What is missing:** an O(δ) correction that is *symmetric*. That needs transpose parity broken, for example unequal fluxes or charges for Q and u^c, or a non-abelian family Wilson line.
- A : B′ = 1.27, unchanged.
