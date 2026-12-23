# Relational momentum: actual dynamical carrier, exact continuum interacting brackets, finite-clock closure obstruction

## Provenance and boundary

Independent continuation of master 00227a859 (latest: ternary curvature CSS complex and canonical constraint/source obstruction), with previous dbc7fb66 and parallel fc00ca71 family paper preserved. The last gravity result showed a fixed analytic periodic one-particle dispersion cannot generate the standard canonical H-H bracket with unwrapped conserved momentum, and changing the momentum charge breaks 624 energy-preserving native collisions. This pass explicitly supplies dynamical momentum carriers rather than another static momentum redefinition.

Primary context: [Bahr and Dittrich, Dirac's discrete hypersurface deformation algebras](https://arxiv.org/abs/1304.5983); [Bahr and Dittrich, improved and perfect actions in discrete gravity](https://arxiv.org/abs/0907.4323); [Varadarajan, Dirac quantization of parametrized field theory](https://arxiv.org/abs/gr-qc/0607068). Covariant canonical coupled matter and embedding momenta are established principles. The following is an independent exact comparator and a quantified finite-frame defect, not new Einstein dynamics.

## 1. A real dynamical momentum carrier with interacting matter

Let spatial geometry q_ij be dynamical ADM metric, and take a real scalar φ with canonical density π and self-interaction V. Particles have positions x_a, unwrapped canonical momenta p_a and local field-dependent positive mass m_a(φ(x_a)). Use

    H_m[N] = ∫ N[π²/(2√q)+√q(q^ij ∂_iφ∂_jφ/2+V(φ))]
           + Σ_a N(x_a) E_a,
    E_a = sqrt(q^ij(x_a) p_ai p_aj + m_a(φ(x_a))²),
    D_m[S] = ∫ π S^i ∂_iφ − Σ_a S^i(x_a)p_ai.

The relative sign is required by active pullback: fields shift by +S·∂φ, particle coordinates by −S(x_a). Physical total matter momentum in a flat Cartesian slice is Σp − ∫π∂φ. Momentum can flow between particles and carrier field; neither sector is separately conserved.

Exact continuum matter-matter H-H bracket: the scalar contribution yields ∫ π q^ij ∂_jφ (N∂_iM−M∂_iN); each particle yields −p_ai q^ij (N∂_jM−M∂_jN). In particle self-bracket all ∂E terms cancel, including field-dependent mass gradients and metric gradients. The scalar/particle cross terms are proportional N M π m m'/E at x_a and cancel under N↔M. Thus

    {H_m[N],H_m[M]} = D_m[q^{-1}(N dM−M dN)].

The matter depends ultralocally on q and not its conjugate momentum. With supplied ADM gravitational H_g, the cross brackets {H_g[N],H_m[M]}−{H_g[M],H_m[N]} cancel because δH_g/δπ_g and δH_m/δq multiply N M locally. All H-H brackets of the combined continuum model therefore close exactly. Add ADM momentum D_g to D_m: its geometric action includes δq=L_S q. The density H_m then transforms covariantly, giving {H_m[N],D_total[S]}=−H_m[S·dN] and full {D_total[S],D_total[T]}=D_total[[S,T]]. These statements are exact for classical smooth continuum fields and point-particle distributions in the formal canonical sense; particle self-energy regularization and backreacting solutions are not solved. ADM gravity, relativistic particle mass shell, scalar carrier and potential are supplied. This is not a derivation of Einstein gravity or of native finite information.

For flat q, periodic domain and N=1, particle force due to mass variation is dot p_ai=−m_a m_a'/E_a ∂_iφ(x_a). Field equation dot π contains −Σ_a m_a m_a'/E_a δ(x−x_a). Therefore d/dt(−∫π∂_iφ)=+Σ_a m_a m_a'/E_a ∂_iφ(x_a), exactly canceling the particle force. Unlike a static redefinition of P_eff, the carrier genuinely gains reciprocal momentum. A fixed discrete periodic crystal register still cannot provide unwrapped momentum without extension; the continuous phase-space carrier is intentionally supplied.

## 2. Exact finite Galerkin benchmark and dynamics

On the 2π circle retain 12 real sine/cosine modes per sign plus the constant (25 canonical modes), three particles, m=1.2+0.35φ, V=0.1φ⁴/4. The periodic Fourier field and exact continuous particle coordinates make global momentum a legitimate conserved generator. A 128-point integration exactly handles the polynomial Fourier integrands at the tested cutoff. Initial low modes and smooth lapses/shifts of maximum degree 3 provide enough buffer. The density derivatives needed in the projected brackets lie in the retained band on at least one factor of each pairing. Explicitly evaluated the three canonical brackets, including the ADM-induced metric variation correction to H–D at q=1:

    δ_g H[N] under δq=2S' =
       ∫ N S'[-(π²+φ'²)/2+V] − Σ N(x_a)S'(x_a)p_a²/E_a.

Residuals HH −5.55e−17, DD +6.94e−17, DH exactly zero. Omitting metric variation makes DH residual −0.099447488. Adding high cutoff modes produces residuals HH +0.275363695, DD −0.0936, DH +2.148202894. Thus this finite truncation does not have exact full refoliation symmetry; the low-band benchmark reproduces the continuum algebra while sufficient modes are retained.

Integrated actual nonlinear field-particle Hamilton equations with 400 fixed implicit-midpoint steps dt=.005, converged fixed-point iterations (max equation residual 5.55e−17). Particle total momentum 0.600000→0.6325310143941623; field −0.230000→−0.2625310143941626. Total physical momentum remained 0.37 within 6.11e−16. Max energy drift 4.72e−7. Implicit midpoint preserves this linear-plus-quadratic momentum invariant at exact nonlinear solve, explaining machine precision conservation; energy is not exactly quadratic. This is interacting semiclassical dynamics, not a quantum lattice fermion or self-consistent ADM spacetime simulation. The bracket benchmark includes analytic metric action at a fixed slice rather than evolution of ADM metric.

## 3. Exact interacting multi-clock first-class constraints

Independent finite model: take a chain of quantum sites and noncommuting nearest-neighbor Hermitian interactions h_i. Introduce independent continuous clock coordinates τ_i and canonical momenta P_i=−i∂/∂τ_i. Choose supplied two-color product

    U(τ) = [product_even exp(−i τ_i h_i)] [product_odd exp(−i τ_j h_j)],
    A_i(τ)=i(∂_i U)U†, C_i=P_i+A_i.

Each color consists of disjoint bonds. Even A_i=h_i, odd A_j is conjugated by the overlapping even gates only; consequently support ≤4 consecutive sites. Maurer–Cartan gives −i∂_i A_j+i∂_j A_i+[A_i,A_j]=0, so all C commute exactly even though bare local exchanges do not. This is an explicit finite-range flat multi-clock connection with momenta that absorb the local evolution. The constrained states are Ψ(τ)=U(τ)ψ_0; equal finite clock changes implement an ordered interacting two-layer update. They do not imply an autonomous time-independent Hamiltonian along the equal-clock path. This is an engineered compensating connection, not a derivation of time or an intrinsically selected schedule.

For A=X_1X_2, B=Z_2Z_3 anticommuting Pauli bonds and C=−iAB, A_1=A, A_2=cos(2τ_1)B+sin(2τ_1)C. Bare commutator norm 2; compensating ∂_1 A_2=−i[A_1,A_2] cancels it exactly. Verified at 1001 sampled clock values to zero numerical residual using Pauli coefficient arithmetic.

## 4. Exact first-class does not give the standard nonlinear Dirac algebra

Promote each vertex to a continuous spacetime embedding coordinate X_i=(T_i,Y_i) and canonical momenta with commuting augmented constraints C_i^μ=P_i^μ+A_i^μ. The above matter connection extends by choosing τ_i=T_i or a local combination of embedding coordinates, with the corresponding chain-rule connections. The commutator of phase-space embedding generators V·C and W·C is the generator of the negative vector-field Lie bracket (with sign convention {X,P}=1). Quantum ordering can use half-density Lie derivatives, but no quantum geometric implementation is asserted.

Choose a spacelike discrete tangent e_i=(D X)_i, ell_i²=η(e_i,e_i)>0, with η=diag(−1,1), and future normal n_i=(e_i^Y,e_i^T)/ell_i. Discrete normal and tangential generators are vector fields V_H[N]_i=N_i n_i and V_D[S]_i=S_i e_i. Variations satisfy exactly

    δ_V e_i=(D V)_i,
    δ_V n_i=swap(D V)_i/ell_i − n_i η(e_i,(D V)_i)/ell_i².

Their complete field-dependent bracket in the embedding frame is computable without constraint projection ambiguity. H-H is purely tangent at every site (variation of unit normal is orthogonal to it), irrespective of curvature. But D-D has an exact normal defect:

    η(n_i, [D(S),D(T)]_i)
        = Σ_j D_ij (S_i T_j−T_i S_j) η(n_i,e_j),

using the canonical-generator sign convention. This is the negative Lie bracket of the vector fields. A nonzero off-diagonal stencil D_ij and allowed bent embeddings with e_j not parallel to e_i immediately violate ordinary tangential-only D-D for arbitrary shifts: choose S supported at i, T at j. No fixed linear difference stencil that couples independently bendable neighboring tangents can realize the undeformed pointwise Dirac algebra for all smooth/general embeddings and arbitrary nodal shifts. Restriction to compatible shifts, changing the action/lattice, or deformed smearing/constraint algebra can circumvent. This sharpens the general finite pointwise Leibniz obstruction (any derivation on a finite point-function algebra vanishes by idempotents). It does not exclude perfect/lattice gravity constructions using other discrete geometric variables.

## 5. Measured convergence of all three moving-frame brackets

On periodic parameter circle X(x)=(.25sin x+.07cos2x,x), supplied smooth smearings, tested forward and centered D on 32,64,128,256,512 nodes. Compare to standard continuum targets HH=D[(N M'−M N')/ell²], DD=D[S T'−T S'], HD=−H[S N']. Discrete frame ell is used in HH target; analytic smear derivatives isolate geometry discretization. H-H normal projection <1.6e−16 throughout.

| n | forward D-D normal defect | centered D-D normal defect | centered full HH residual | centered full DH residual |
|---:|---:|---:|---:|---:|
|32|.035561876|.013121474|.018525557|.019805451|
|64|.019734940|.003462116|.004842389|.005125869|
|128|.010252416|.000877243|.001213351|.001306237|
|256|.005207978|.000220049|.000303510|.000327267|
|512|.002622543|.000055058|.000075888|.000081861|

Forward errors O(a), centered O(a²) for fixed smooth embedding/smears follows from difference Taylor expansion. Centered stencils may have zero/Nyquist issues on even periodic registers; they are used here for smooth comparative convergence, not as a proposed complete native spinor discretization. Standard HH/DH/DD targets are not exactly recovered at finite spacing, even though the enlarged C_A are exactly first class and ALL frame brackets close on them with deformed coefficients. In particular, an exact flat multi-clock circuit connection cannot by itself establish Einstein gravitational dynamics.

## Replay and direction

Run node grav.js. Self-contained CommonJS entry point loaded and executed in Node, with frozen JSON results. No full repository suite or physical hardware. The strongest positive result is the exact continuum interacting matter bracket and reciprocal momentum-carrier dynamics. The strongest finite-lattice result is a local interacting exact first-class clock construction plus the independent, explicit nonlinear Dirac-deformation obstruction.

Next: (1) replace forward vertex frame by exact discrete simplex normals and edge displacement generators; compare Bahr–Dittrich geometric algebra; (2) derive particle+carrier joint low-energy dispersion instead of supplying relativistic kinetic energy; (3) connect native rational shell momentum transfer to continuum carrier via symmetry-covariant collision vertices; (4) construct a perfect/spectral spatial constraint action with controlled locality; (5) include full dynamical ADM metric and radiation source in a nontrivial coupled continuum evolution, then check refinement.
