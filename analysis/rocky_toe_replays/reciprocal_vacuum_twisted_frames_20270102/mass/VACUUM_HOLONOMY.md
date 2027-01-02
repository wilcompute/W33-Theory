# Supplement: positive reciprocal vacuum energy is a holonomy obstruction

This follows the main mass packet's single Z3-link two-projection no-go. Consider an arbitrary connected finite graph of quantum link configurations a, a conditional positive matter Hamiltonian H_a with a unique normalized vacuum Ω_a and gap δ>0, and an elementary unitary transport U_ba for each oriented edge. The coupled Hamiltonian is

    H = Σ_a |a><a|⊗H_a + g L_U,
    <ψ,L_U ψ> = Σ_edges ||ψ_b−U_ba ψ_a||²,  g>0.

This is an explicitly positive reciprocal kinetic parent. Exact zero energy exists if and only if:
1. every edge transports its conditional ground line into the adjacent ground line; and
2. the product of the resulting U(1) phases along every closed configuration loop is one.

Proof: a zero vector must separately annihilate both terms. Hence ψ_a=c_a Ω_a; covariant equality on an edge transports the ground line and makes |c_a| constant across connected vertices. Closed-loop consistency forces trivial holonomy. Conversely these conditions construct the parallel ground section. In particular a local compensation can repair the ordinary electric mismatch, but nontrivial vacuum-line holonomy still prevents zero absolute energy. Curvature acting only on excited sectors is not ruled out. This is the standard connection Laplacian parallel-section criterion applied here to the conditional dimer/SUSY vacuum problem; no nontrivial gauge transport is derived from the primitive.

There is a quantitative bound even when sectors mix. Let P project to the direct sum of conditional vacua, μ=min spec(P L_U P restricted to ran P), Λ=||L_U||. Then

    μ / [1/g + (sqrt(Λ)+sqrt(μ))²/δ] ≤ E0(H) ≤ g μ.

The upper bound is the variational principle on the vacuum subspace. For normalized ψ=p+q, p=Pψ, q=(I-P)ψ, the triangle inequality gives sqrt(μ)||p||≤||L_U^(1/2)ψ||+sqrt(Λ)||q||. Also 1≤||p||+||q||. Thus sqrt(μ)≤sqrt(<L_U>)+(sqrt(Λ)+sqrt(μ))||q||. Weighted Cauchy and H_a≥δ(I−P_a) supply the lower bound. This bound is positive whenever the compressed connection has no parallel section and approaches the leading projected energy gμ as g/δ→0.

On an n-cycle choose spinor conditional ground states on a Bloch latitude θ, Ω_a=(cos(θ/2),exp(2πia/n)sin(θ/2)), and compare ordinary angle hopping with a fully matched transport U_ba=e^(iΦ/n)V_b V_a†, where the first column of V_a is Ω_a. The compressed ring Laplacian derives its complex hopping from the actual overlaps, and the matched choice yields exact energy

    E0 = 2g [1−max_j cos((Φ+2πj)/n)].

The matched zero-holonomy parent completely decouples by a conditional frame unitary, so restoring zero energy in this manner does not yet give physical reciprocal backreaction. Nontrivial relative holonomy restores a strictly positive vacuum energy. For n=7, Φ=π, g=.01, δ=1, the matched energy is .00198062264. Run `python vacuum_holonomy.py` for 216 finite exact-matrix controls (n through 48), checking the lower/upper bounds, compressed overlap formula and matched flux spectrum. This is a finite illustrative conditional matter control, not a new dynamical supersymmetric field or an observed gravity law.

Related primary mathematical context: [Singer and Wu, Vector Diffusion Maps and the Connection Laplacian](https://doi.org/10.1002/cpa.21395). See main mass/README.md for the physical dimer gap, nonlinear interacting conditional vacuum, and actual ordinary Z3-link projection bound.
