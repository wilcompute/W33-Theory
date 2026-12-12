# 2026-12-11: singlet cubic and F-flat branch, first-generation protection, Levi-Civita Yukawa, encoded strange state, conifold no-go for 27bar

This follows up `TOE_20261211_TIANYAU_BALANCED_YUKAWA_COMPUTED.md`. All files are new. Shared code: `analysis/explore_pass12883_common.py`. Everything is computed exactly mod p; each item lists the primes used.

1. **Singlet cubic, Čech method (`12884a`, `12884b`).**
   - Exact cover dimensions are (24, 6, 24). The tensor vanishes on the p-image.
   - On the quotient there are 9 blocks of size 8×8×2. The slices have rank 4–5. det ≡ 0 in the equal-character blocks, and repeated roots in the others.
   - Every block has explicit cubic F-flat points with all three VEVs nonzero (mod 10009 and 10039).
   - This agrees with your blow-down-jet pencils in `48a9243`.
2. **First-order mass of the light generation (`12884c`, `12884d`).**
   - The 4-point coupling Q3·L1·R3·1₂₃ is a Massey product on Sx.
   - The basis-independent quantity is δ = uᵀM⁽¹⁾w. Its gauge-invariance check passes in all blocks (mod 10009, 10039, 10069).
   - δ ≠ 0 for a generic singlet direction in the physical block, but δ = 0 at every sampled F-flat point (3 blocks × 60 points × 18 class-A cases, both primes). So on the supersymmetric branch m1 = O(ε²).
   - Caveat: only the 1₂₃ channel is computed. The 1₁₂ and 1₃₁ channels enter at the same order.
   - Bug fixed during this work: an int64 overflow in multi-factor `einsum` calls, now replaced by the stepwise modular `tcontract`.
3. **Levi-Civita Yukawa and family symmetry (`12884f`, `12884h`).**
   - The Yukawa is ε_abc under GL3³, exactly over Q(ω): the cyclic ratio is −1.
   - In the ε-frame, all three Z3 actions are proportional to one signed cyclic shift A, with A³ = 1 and det A = 1.
   - So the holomorphic data has an emergent family SL(3). Only the Kähler metric and the Wilson line break it.
4. **Encoded strange state (`12884i`).** As a 3-qutrit state, ε is the Aharonov state. That state equals (|1_L⟩ − |2_L⟩)/√2 in the code fixed by X⊗3 and Z⊗3, with mana log(5/3).
5. **No 27bar from the bilinear moduli (`12884e`, `12884j`).**
   - The maximal minors of the equivariant 4→3 blocks factor completely.
   - Rank drops only on factorised loci, where the cover cohomology becomes (0,4,1,0).
   - There X has Z3-fixed ordinary double points, with weights (1,1,2,2), or is otherwise singular.
   - Cubic-surface deformations are not yet included.
6. **Kähler requirement for class A (`12884g`).** The Kähler ratios must satisfy (K^Q ratio)·(K^R ratio) ≥ (m3/m2)².
