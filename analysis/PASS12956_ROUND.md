# Pass 12956 — The parallel track's three-centre magnetic hierarchy gives masses but not mixing: with the doublet Q physically shared, P(7 quark observables) = 0.012 at best, 16× below textbook FN; CKM comes out either ~ε or O(1), never √(m_d/m_s)

Claude track. Scripts:
- `analysis/toe_pass12956_three_center_fair_null.py`
- `analysis/toe_pass12956_three_center_conditional.py`
- `analysis/toe_pass12956_ordering_scan.py`

Each writes the matching `data/toe_pass12956_*.json`. Test: `tests/test_toe_pass12956.py`.

## 0. Parallel commits read in full

**3c494e553:**
- an isotropic four-direction BCC spin-two operator with two helicities (supplied Fierz–Pauli ansatz);
- an exact E₆ 27 + 351′ F/D-flat SM vacuum with exactly the SM chiral content, Q, u^c, d^c, L, e^c (established literature: Bajc–Susič JHEP02(2014)058; Babu–Bajc–Susič JHEP05(2015)108);
- massless (8,1)₀ + (1,3)₀ tangents;
- the integrated-norm sextic **(∫|H|²)³** keeps the concentrated vacuum. This is an independent second stabiliser, alongside Pass 12955's quartic-only one, for which the Pass 12954 fixed-norm results are exact.
- the coherent-state rank theorem: a sum of r coherent states gives rank ≤ r for every relative shift. This is the general form of Pass 12955's rank-1 statement.

**b70f7d2fe:**
- §1: an adjoint-assisted, doublet–triplet split E₆ vacuum. The physical Higgs kernel is exactly one doublet pair, but only with an engineered degree-16 vacuum-dependent superpotential and a tuned coupling λ = 1.6286.
- §4: a **three-centre magnetic hierarchy.** The Higgs is a sum of three coherent states with coefficients c = (1, ε/2, ε²/4) from a supplied chain potential. Then Y = P₊† diag(c) conj(P₋) exactly, with singular values Θ(1), Θ(ε), Θ(ε²). The rank-3 vacuum sidesteps Pass 12955's degenerate-pair theorem.
- Their own test shares one ε between up and down, giving |V_us| = 0.011 and J ~ 10⁻⁷.

## 1. Fair null for the three-centre texture

**Physical consistency imposed:** the left-handed doublet Q is one field, so it has one Wilson shift s_Q in both Yukawas. Only u^c and d^c carry their own shifts s_u and s_d. Their published test gave Q different shifts in the up and down Yukawas.

**Model:**
- Y_u = L† diag(c_u) R_u* and Y_d = L† diag(c_d) R_d*, with L the Q evaluations at the three centres (rows) by family (columns).
- c = (1, f₁ε e^{iφ₁}, f₂ε² e^{iφ₂}), with O(1) factors f ∈ [0.3, 3] and random phases.
- Centres random; shifts |s| ≤ 0.1.
- 0.5-dex windows on all seven observables, as in Passes 12944–12955.

| prior | P(7) |
|---|---|
| broad ε (log-uniform 10⁻³ to 0.3), same centre ordering | 0.004 |
| broad ε, independent ordering | 0.0005 |
| parallel as published (shared ε, δ = 0.006) | 0 of 2000 |
| **ε fixed to mass-preferred bands** (ε_u ∈ [0.002, 0.004], ε_d ∈ [0.025, 0.1]; like-for-like with FN's fitted charges), same ordering | **0.012** |
| same bands, independent ordering | 0.004 |
| textbook FN (Pass 12944) | 0.20 |

## 2. Why: the mixing is quantised at ~ε or O(1)

The six down-sector orderings were each scanned under the mass-preferred ε bands (median |V_us|, |V_cb|, |V_ub|):

| down ordering | P(7) | medians |
|---|---|---|
| (0,1,2) | 0.012 | 0.020, 0.018, 0.0005 |
| (0,2,1) | 0.008 | 0.68, 0.011, 0.011 |
| (1,0,2) | 0 | 0.020, 0.84, 0.001 |
| the other three | 0 | O(1) |

With a shared factor L and hierarchical c, the left singular vectors of both sectors are close to the same Gram–Schmidt of L's columns. So:
- **same ordering:** V − 1 = O(ε_d), and V_us ~ m_s/m_b;
- **any reordering:** O(1) angles.

The observed V_us ≈ √(m_d/m_s), the Gatto–Sartori–Tonin relation, sits between these two values and is never produced. **The three-centre mechanism derives the mass hierarchy (given supplied ε) but not the CKM.**

## 3. Item 1 (transpose-parity breaking) and item 3 (non-abelian Wilson line)

Both are superseded for the masses by the rank-3 three-centre vacuum. The open problem is now **mixing**:
- the left factor must differ between up and down at O(√ε);
- but Q is one field, so it must come from the right-handed sector feeding back, as in symmetric textures with a texture zero (Fritzsch-like GST).

Within Y = L†DR*, the right factor does not enter the left rotation at leading order. **A GST-producing variant needs Y_d with a vanishing (1,1) entry in the centre basis, i.e. an extra selection rule.** Stated, not built.

## 4. Look-elsewhere count of the magnetic construction (item 4)

Choices made so far in the magnetic flavour construction, across both tracks:
- sign of the local quartic;
- stabiliser: local sextic, integrated sextic, or quartic-only;
- top-loop κ;
- number of centres and the centre-selection rule;
- chain potential A and ε;
- two relative Wilson orientations (4D each), δ;
- the up/down ordering.

That is at least nine choices. **Any future positive from this construction must be compared against FN with a look-elsewhere factor of at least ~10.**

## 5. Item 2 (KK running of rank-1 selection)

Not run this pass. The argument of Pass 12955 §6 stands unchanged.

## Status

The three-centre mechanism gives masses at Θ(1), Θ(ε), Θ(ε²) with supplied ε. Mixing fails because a shared Q makes CKM either ~ε (aligned) or O(1). At best P = 0.012 against FN's 0.20. A : B′ = 1.27, unchanged.
