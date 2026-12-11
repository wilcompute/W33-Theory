# 2026-12-11: the balanced Tian–Yau cubic is nonzero; trinification textures; five-brane-free hidden sector; D-flat lemma

This follows up the handoff note `TOE_20261211_BALANCED_THREE_FAMILY_TIANYAU_YUKAWA_UNLOCK.md`. All files below are new; no existing parallel file was changed.

## 1. Cubic computed (`explore_pass12883a_tianyau_yukawa_cech.py`, common code in `explore_pass12883_common.py`)
- **Example triple.** L1=(-2,-3,-2|1,1,1), L2=(1,0,1|-1,-1,-1), L3=(1,3,1|0,0,0).
- **Reduction to Sx.** X→Sx is a plane-cubic fibration with R¹π_*O = K. So:
  - ν1 is a tuple s'_k in H⁰(a1−H) with Σ x_k s'_k = 0;
  - ν2 = φ in H²(a2−H);
  - ν3 = θ in H¹(a3);
  - λ = ⟨Σ_k s'_k e_k, θ⟩, where δe_k = x_k c(φ). This is a Massey product.
- **Method.** Čech cohomology on {x_k≠0}, with O(mH−Z) and Z a sum of lines:
  - a1 = 3H−(l10+l11+l13);
  - a2 = −(l12+l13+l15);
  - a3 = H−2(l9+l10+l16);
  - G = (x0+x2)(x1+x3)(x1+ωx3)²;
  - residue trace computed from δw = Fq.
- **Validation.**
  - Ideal dimensions agree with the h⁰ algorithm in degrees 0–13, multiplicities up to 4.
  - Čech dimensions are as predicted at pole orders 2 and 3.
  - The Serre pairing O(1)×O(−2) is the identity.
  - Coboundaries have trace 0.
- **Result.**
  - The cover tensor (3×3×3) has six nonzero entries, all ±3ω^k.
  - All flattenings have rank 3.
  - The same result holds mod 10009 and mod 10039, at pole orders (2,2), (2,3) and (3,3).

## 2. Quotient (`explore_pass12883b_z3_quotient_yukawa.py`)
- **Transport.** g = diag(1,1,ω,ω²) on both factors. g^* is transported through g⁻¹Z + div U = Z + div V, with U, V binomial planes.
- **Results.**
  - Each family space is the regular representation.
  - The tensor is invariant up to one character.
  - 6 of the 9 trivial-determinant character triples are nonzero.
- **Correction.** My 12882a docstring said y→diag(1,1,ω²,ω). The correct action is diag(1,1,ω,ω²), the same as the parallel code. It generates the same group on Sy, so nothing changes.

## 3. Textures (`12883e`, `12883f`)
- **Setup.** An order-3 central Wilson line gives E6→SU(3)³, and each L_i gives one full trinification family.
- **Zero diagonal.** U(1)² forces a zero diagonal on the quark mass matrices.
- **Class A (18/54).**
  - All 6 Q·L·R couplings are present.
  - The invariant r = y123·y231·y312 / (y132·y213·y321) is invariant under basis and diagonal-Kähler rescaling, and equals −1 exactly.
  - Hence det M_u = det M_d = 0 for any Higgs VEVs: one exactly massless generation at the renormalisable level.
- **Class B (36/54).** Cyclic Q·L·R plus LLL/QQQ/RRR. With one Higgs family the mass matrix has rank 1.

## 4. Vacuum (`12883c`, `12883d`)
- **Singlets.** 1₁₂, 1₂₃, 1₃₁ exist (cover h¹ ≥ 24, 24, 6). Their charges sum to zero, so the U(1)² D-terms vanish on a ray.
- **Hidden sector.** 36 hidden bundles L'⊕L'⁻¹ give W' = W + L'² = 0 exactly, with a common slope-zero ample J:
  - margin 0.0040;
  - residuals 1e−17;
  - every one of the 9 visible triples has such a partner.

  So the model is anomaly-free without five-branes.
- **Lemma (no D-flat vacuum from 27s alone).**
  - The ψ-charges on the 27 are 16(+1), 10(−2), 1(+4), so the SM singlets ν^c and S both have positive charge.
  - U(1)_ψ lies in every rank-6 Wilson-line subgroup.
  - Therefore no SM-preserving VEV from 27s alone is D-flat. This is the same mechanism as your quintic obstruction in 7da4f18.
- **No cure available yet.** None of the 297 balanced triples has forced 27bar's.

## 5. Not done
- The Kähler-normalised (physical) Yukawa.
- The singlet cubic 1₁₂·1₂₃·1₃₁ and F-flatness.
- A source of 27bar fields.
- The hidden-sector spectrum.
