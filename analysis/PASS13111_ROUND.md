# Pass 13111: families on the zero fibre, geometric parity, no families from E8

1. **E8 (idea 1): closed.** 248 contains (16,4) with an SU(4) bundle V; net families ~ c1(V).K = 0. This replaces the suggestion of Pass 13110 that E8 might help. The three D of E7 stay massless.
2. **Adjoint field on (idea 2): solved for the counting.** [D -> D+K] with map s is quasi-isomorphic to (D+K)|F0 shifted by one. Massless modes = H^0(F0, D|F0), K|F0 trivial. Degree 3 for q, q^c, l, l^c: three each; degree -3: none; U and (3,2,2): degree 0, nontrivial: none. Check against 13110: q (2 A + 1 phi) = 3; l 4 - 1 = 3; U 3 - 3 = 0. Higgs pairs are all heavy unless their charge vanishes. The coupling matrix itself is not computed.
3. **Positivity on multisections (idea 3): still open.** The chiral count of item 2 does not need it, the D-terms do.
4. **Instanton steps on (2,2,-K_B) (idea 4): dropped as origin of the steps.** Slope zero of O(1,-1,0) forces equal areas of the two P1s, so there is one scale, and the lowest class contains 6 K_B^2 curves (54 for B = P2), so nothing limits the rank of the mass matrix. The overall size was not computed.
5. **Special bundles f(p_a) = 0 (idea 5):** the holomorphic coupling 1/f diverges there. Our couplings are already of order one or larger, so moving towards such a point leaves perturbation theory; it does not produce small steps. An argument, not a computation of the metric there.

**Geometric parity** (`toe_pass13111_parity.py`). A, B in C[X]; P with y_P = hY; MW contains D4 + A1 (no even gluing possible). g = translation by P after Y -> -Y maps alpha -> -alpha, n -> n - alpha for w = 2p + v. 24 of 24 v pass: J^2 = 5/18, min J.S = 1/9. Mod 43: 24 + 2 = 26 integral sections over the closure, 12 nodal fibres. The family is given by free parameters, so it lifts to characteristic zero. The two-form is odd under Y -> -Y and B-L is odd under the exchange, so Phi is invariant.

Fibre inversion alone: 2w - p = 3T forces w = 2p + 3u, so n = O + 2P + kF up to translation, n^2 = -5 + 6k. For k >= 0 n is effective and J.n > 0. For k <= -1 the quarks have mirrors at Phi = 0.

**Conflict.** U sits at the 2-torsion points; masses |theta_2|, |theta_3|, |theta_4|; largest first step ln(2)/4 = 0.173 at tau = i, needed 6.27.

**Parallel commit** 689819028: README and part of the matter note read. It has an exact local smooth solution near the ten singular bundles, which is the input needed to compute the metric in item 5.
**Literature:** Delta(27) from three flux quanta on a torus is known (0904.2631 and later); not claimed as new.
