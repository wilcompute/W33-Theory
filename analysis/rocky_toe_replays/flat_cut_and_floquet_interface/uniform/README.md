# Growing-volume electric stiffness by flat-cut cycles

For the same admissible cubic clock and curvature-lattice parametrization as the [fixed-volume comparison](https://github.com/wilcompute/W33-Theory/blob/a7781d1ed02f8f384c8d864890a4b232a59b9077/analysis/rocky_toe_replays/five_fronts_and_exceptional_duality/maxwell/README.md), let η=δ/g, subtract the exact uniform magnetic background energy V0, and fix labels m,n. Assume L≥3 and a fixed positive wall margin for the uniform background in the considered sectors. If the twisted ground energy minus V0 is at most C L³, the following inequality holds uniformly in L, without a neutral spectral gap:

    [1−√(2C) η L²]_+² min_(i:n_i≠0) sinc²(δ n_i/2)
      ≤ (E_m,n−E_m,0)/(g² |n|²/(2L)) ≤ 1.                       (1)

Here sinc(z)=sin(z)/z and n≠0. The proof only needs the affine curvature shifts, the harmonic twist phases a_i=δ n_i/L² per positive parallel hop, and a nonnegative relative potential, and so is a discrete form comparison, not a limit expansion.

Write ψ=ρ e^(iφ), ρ=|ψ|, and extend by zero over the infinite affine lifted curvature lattice. For a positive shift v with twist a, the identity
    ½ |e^(ia)ψ(x+v)−ψ(x)|²
      = ½ |ρ(x+v)−ρ(x)|²
        + ρ(x+v)ρ(x)[1−cos(a+φ(x+v)−φ(x))]
splits the twisted energy into the neutral energy of ρ and a nonnegative phase penalty, both summed with kinetic prefactor η^−2. The neutral term is at least E_m,0 and its relative kinetic contribution T(ρ) is at most C L³. In particular G=Σ_l||ρ(.+v_l)−ρ||₂²=2η² T(ρ)≤2Cη²L³.

Fix an orientation i. For each of the L slabs, take all N=L² parallel links crossing one cut in any fixed order. Their curvature shifts sum to zero, since the integer cut cochain has zero curl. The resulting N-step walk from any x is closed; let b(x) be the minimum of ρ at its vertices. If b>0, every amplitude product is at least b², and the product of the N unit-circle phase jumps is e^(i N a_i). The triangle inequality for their chords followed by Cauchy gives Σ_j[1−cos θ_j]≥[1−cos(N a_i)]/N. If b=0 the resulting bound is trivial, so no path admission assumption is needed. Summing over starting x counts each prescribed shift term exactly once (a change of variable by its prefix). Thus the phase contribution from this slab is at least
    η^−2 [1−cos(δ n_i)] ||b||₂² / N.
Pointwise Cauchy on partial amplitude increments gives
    |ρ(x)−b(x)|² ≤ N Σ_j |ρ(x+prefix_j)−ρ(x+prefix_(j−1))|².
Hence ||b||₂ ≥ [1−sqrt(N G_s)]_+, where G_s is the portion of G on this slab. Averaging over L slabs and applying Jensen to [1−y]_+², then Cauchy, gives mean ||b||₂² ≥ [1−sqrt((N/L)G)]_+². Summing axes proves the lower estimate in (1), since L/N=1/L. For the upper estimate, a real neutral ground state makes the imaginary hopping expectation zero; testing it gives Δ_e≤η^−2 L³Σ_i(1−cos a_i)≤g²|n|²/(2L). Sign conventions do not change (1).

In particular joint electric convergence follows under η L²→0 and g²log L→0: the [previous coexact oscillator comparison](https://github.com/wilcompute/W33-Theory/blob/58abdd57af05d1653337021902d33dfb16ea63f5/analysis/rocky_toe_replays/sufficient_refinement_and_h27_revival/refinement/README.md) supplies the uniform energy ceiling via E_m,n−V0≤B_L+O(η²L⁶+g²L⁶e^(−c/g²)+g²/L), with B_L=O(L³). This invokes only its upper bound for (1). Combining separately with its magnetic comparison gives normalized magnetic error O(δ² L⁷+g⁴ L⁷ e^(−c/g²)), so sufficient simultaneous labelled Maxwell scalings are η L²→0, δ L^(7/2)→0, and g²log L→0. Example g=L^−1/2 and K=L⁴ (δ=2π/K) yield electric relative error O(L^−3/2) and magnetic relative error O(L^−1). For these g the former joint bound required K≫L^4.5. There is no claim that these rates are necessary; whether η→0 alone suffices jointly remains open, and none of these static flux-gap estimates establishes a photon pole.

The focused replay checks the phase/amplitude identity and each of the cut inequalities on finite translation cycles, including zero-amplitude vertices. The growing-volume result itself is an analytic estimate, not finite-lattice diagonalization.
