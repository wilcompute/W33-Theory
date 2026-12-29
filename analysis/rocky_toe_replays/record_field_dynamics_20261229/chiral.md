# A genuinely finite-range, gauge-preserving exact two-Weyl-node walk

Intake master b11fa512db1b149e07c76b350735f5772be61e35, previous [reciprocal reflection/icosa Fermi-shell investigation](https://github.com/wilcompute/W33-Theory/blob/b11fa512db1b149e07c76b350735f5772be61e35/analysis/rocky_toe_replays/reciprocal_constraints_20261229/chiral.md). Last pass found that a reciprocal reflection spin walk had eight degeneracies plus a same-quasiphase Fermi shell, and zero full-unitary winding. We now choose a nine-factor walk outside that reflection construction, retaining exact causal finite range and dynamical gauge constraints, and remove all extraneous nodes and the shell. No claim of an isolated single chiral species: the minimal opposite-chirality pair remains. This is an independently supplied lattice regulator, not a derivation of the geometry from record counts. Repo code search for "chiral spectral flow" returned no indexed match, "two Weyl nodes" returned one earlier alignment packet; "palindromic Weyl" returned older split-step interface constructions. This is a new two-band certificate plus actual flux spectral-flow/dynamical-gauge comparator in the current research sequence, not a claim of the first two-node regulator in mathematics.

Established background: minimal static two-band Weyl Hamiltonians and chiral Landau bands are known [Lu, Zhang, Shen, PRB92 045203](https://doi.org/10.1103/PhysRevB.92.045203), [minimal cubic two-band model](https://doi.org/10.1103/PhysRevB.104.075425), exact discrete gauge-covariant QCA construction [3+1 LGT](https://quantum-journal.org/papers/q-2023-11-08-1179/), and the nonzero-winding Floquet exception [Floquet chiral magnetic effect](https://doi.org/10.1103/PhysRevLett.123.066403). The exact split-step, global no-extra-zero bound, velocity tuning, flux and quantum gauge demonstrations below are project-specific implementations and deductions, not a discovery of those standard physical phenomena.

## 1. Exact split walk realizing only two Weyl nodes

With Pauli matrices X,Y,Z choose five supplied Hermitian terms
    Hx = sin(kx) X - cos(kx) Z,
    Hy = sin(ky) Y - cos(ky) Z,
    H0 = 2 Z,
    Hz+ = (sin(kz) X - cos(kz) Z)/2,
    Hz- = (-sin(kz) X - cos(kz) Z)/2 .
The sum h(k)·sigma=(sin kx, sin ky, 2-cos kx-cos ky-cos kz)·sigma is the familiar minimal two-node Weyl Hamiltonian. The important change is to realize the following **exact** unitary at finite θ, not approximate it by exp(-i θ Hsum):
    U(θ)= exp(-i θ Hx/2) exp(-i θ Hy/2) exp(-i θ H0/2)
          exp(-i θ Hz+/2) exp(-i θ Hz-) exp(-i θ Hz+/2)
          exp(-i θ H0/2) exp(-i θ Hy/2) exp(-i θ Hx/2).
Each Hj²=Mj² I with constant norms Mj=1,1,2,1/2,1/2, and consequently each factor is exactly cos(θ f Mj) I - i sin(θ f Mj) Hj/Mj. It has spatial range one along its coordinate axis (H0 onsite). Total macrostep support displacement ≤2 in x, ≤2 in y, ≤3 in z, and l1 distance ≤7. These are exact causal bounds independent of step angle. All factors have determinant one in the free two-band Bloch description, so U=a I - i b·sigma, with real a,b, a²+|b|²=1. At k±=(0,0,±π/2), Hx,Hy,H0 commute and cancel before/after the central triplet; Hz+ and Hz- cancel in the triplet. Thus U(k±)=I EXACTLY at every θ.

**Global certificate.** Let d(k) be shortest torus distance to {k±}. Then on the whole BZ, |h(k)|≥2 d(k)/(3π). Proof: if |kx| or |ky|≥π/2 (principal representatives), say x, then h_z≥-cos kx≥0 since y,z cosines ≤1, hence |h|²≥sin² kx+cos² kx=1. Since d≤3π/2, claimed inequality follows. If both |x|,|y|<π/2 then x²+y²≤π²/4(hx²+hy²). Distance of kz to ±π/2 as δz≤(π/2)|cos kz|, and |cos kz|≤|h_z|+1-cos x+1-cos y≤|h_z|+|h_x|+|h_y|≤sqrt3 |h|. In total d≤π|h|, an even stronger bound in this region.

For ||∂_{k_i}(b/θ−h)|| we exploit the palindromic product: U(-θ)=U(θ)†, so b(θ) odd as an analytic function of real θ. Let summed norms of the nine weighted factors be M=5, and summed norm of derivatives with respect to any one k_i be D_i≤1. The nth Taylor coefficient derivative of U is norm-bounded by D_i M^(n-1)/(n-1)! using product expansion and derivative of powers. Each odd coefficient is pure anti-Hermitian Pauli vector; even b coefficients vanish. Therefore
    ||∂_i(b/θ-h)|| ≤ cosh(5θ)-1,
    ||∇(b/θ-h)||operator ≤ sqrt3 [cosh(5θ)-1] ≡ ε.
Both b and h vanish at the exact nodes; along a shortest torus line to a node, |b/θ-h|≤ε d(k). Hence
    |b(k)|/θ ≥ [2/(3π)-ε] d(k).
For
    0<θ< arcosh(1+2/(3π sqrt3))/5 = .09801813125...
the lower bound is strictly positive away from the two points. Also ||U-I||≤5θ<2 excludes -1 eigenvalues. Thus EXACTLY two quasiphase-zero nodes and zero pi nodes; at the target phase there is no Fermi shell of the previous reflection walk, because two-band determinant-one symmetry gives phases ±Ω with zero only b=0,a=1. No numerical-grid inference enters this proof. The product is homotopic to identity via its small-angle family; net chirality remains zero consistent with ordinary lattice doubling constraint. This is not a nonzero winding anomalous Floquet construction.

At θ=.09, certified ε=.17834956<.21220659. 6000 random BZ probes min observed |b/θ|/d=.30137051, max observed ||b/θ-h||/d=.0376815, max unitarity residual1.34e-15. Node residual2.23e-16. Finite difference Jacobian of b/θ has singular values .99056694,.99865055,.99966253; determinant sign opposite, magnitudes .98889638. Oriented triangulated sphere Bloch degree -1/+1 agrees with exact charge: since ||b/θ-h||<|h| elsewhere, their normalized maps are homotopic by straight interpolation, and the exact Hsum has Jacobians diag(1,1,±1). This same homotopy gives slice sphere degree -1 for |kz|<π/2, zero for |kz|>π/2 (orientation chosen for normalized coefficient vector; band Berry convention supplies sign). Proof: preimages of south pole have hx=hy=0 and hz<0, which occur only at x=y=0 for the inside slices, orientation negative. Outside no south preimage.

## 2. Exact linear isotropy at finite θ, not only the small-tick limit

Weight Hx by a>0, Hy by b>0, the two Hz± by c>0, and replace H0=2Z with (a+b)Z. Then the product is still palindromic, both nodes exactly cancel, and h=(a sin x,b sin y,a+b-a cos x-b cos y-c cos z). Exact first derivatives of the Pauli vector b_U at nodes are diagonal with magnitudes
    v_x=sin(aθ),
    v_y=sin((a+b)θ)-sin(aθ),
    v_z=2 sin(cθ/2).
The z derivative changes sign between nodes. To see this, at the node Hx/Hy half factors are A=exp(+i aθZ/2), B=exp(+i bθZ/2), H0 cancels their product. The x derivative pair gives the anticommutator with A^-1, i.e. sin(aθ)X. The y pair is conjugated by A; use A Y A=Y and anticommutator with exp[-i(aθ+bθ/2)Z] to obtain 2 sin(bθ/2) cos(aθ+bθ/2) Y, equal to the stated difference. Similarly the central x-axis pair cancels at each z node and differentiation of the Z coefficient gives 2 sin(cθ/2) (± Z). These evaluations use exact anticommutation, not a numerical tuning guess.

Set a=1 and
    b=asin(2 sin θ)/θ -1,
    c=2 asin(sin θ/2)/θ.
For θ=.09 all three slopes exactly equal sinθ=.08987855 in quasiphase per lattice momentum units. Couplings positive, no additive scalar phase. The differing factor weights are supplied; this is a calibrated regulator, not a claim that physics chooses them. The uniform no-extra-node proof still holds: for a,b≥c, replace lower norm coefficient by 2c/(3π), because the outer region |h_z|≥-a cos x when cos x≤0, and the inner sin/cos bound now has denominator c. The derivative error bound becomes sqrt(a²+b²+c²)[cosh((2a+2b+c)θ)-1], still strictly below 2c/(3π) at θ=.09: .1799025142 < .2119916230, with weights (1,1.0082169104,.9989869880). Thus exact isotropic linear slopes at finite angle coexist with only the required opposite-chirality pair, not a single species and not exact Lorentz covariance at all momenta. Numerical derivative residual against exact isotropic prediction 1.14e-10; the seven slice degree results match -1 or 0 within 9e-16. Baseline equal weight walk is used in all subsequent gauge tests so the effect of tuning cannot be mistaken for those tests.

## 3. Magnetic flux spectral flow actually observes balancing chirality

Introduce background gauge links on an L×L xy torus with one flux quantum, B=2π/L², and retain longitudinal Bloch kz. Define Tx,Ty as forward translations with y-edge phase exp(i B x), x-wrap phase exp(-i B L y). Their commutator is exp(-i B)I exactly (verified). The split factors generalize to matrix-valued link translations, with each weighted H still constant norm because its two spin hopping coefficients are nilpotent. This is detailed in the quantum gauge implementation below. Hence the finite background-field walk is itself exactly unitary, rather than exponentiating the static Hamiltonian. A macro-step norm bound ||U-I||≤5θ excludes pi-cut ambiguity.

Compute the eigenvalues of (U†−U)/(2 i θ), a Hermitian sine-spectrum with the same sign/zeros as the actual quasiphase because no pi cut. On 65 kz grid values per flux choice, track number of negative eigenvalues, and refine number-changing intervals by count bisection 26 iterations. Results (root locations ±k*, slopes opposite):
   L=6, one flux: k*=1.484950614, |slope|=.99586984
   L=10, one flux: k*=1.539522217, |slope|=.99916869
   L=14, one flux: k*=1.554782100, |slope|=.99953370
   L=10, negative one flux: root unchanged, both crossing signs reversed.
   L=10, two flux quanta: k*=1.508680248, net jump magnitude 2 at each interval, opposite signs.
The numerical shift tends toward the zero-field node π/2 as magnetic field decreases. At positive flux, one crossing near negative node has negative slope (negative count rises by 1); positive node has positive slope (count falls by 1). Reversing flux reverses signs exactly to displayed precision. For two flux quanta count jumps twice; the finite resolution does not independently certify exact degeneracy of the two modes, only their total sign changes in the bracket. Every measured net spectral flow over full kz cycle is zero. This directly measures the Landau-band counterpart of anomaly cancellation in the actual split walk. It is a free one-particle background-field spectral test, not computed many-body anomalous charge creation or interacting continuum Ward triangle.

One cannot independently choose gauge charges of the opposite-chirality nodes within this two-component walk by declaring distinct momentum regions to be particles. Any uniform on-site U(1) generator Q commuting with U(k) for every k also commutes with all derivatives at a node. Those derivatives span all three Pauli matrices, so Q scalar by irreducibility. Consequently the two valleys have the same gauge charge q for any such local internal symmetry. Perturbative U(1) anomaly arithmetic is vectorlike, Σχ q=Σχ q³=0. Copying the walk into flavors with different scalar charges preserves cancellation within each copy. This does not derive chiral matter: assigning different local charges or lifting just one mirror requires genuinely additional structure.

## 4. Quantum dynamical gauge links preserve the exact split factors

On a periodic oriented cubic graph let T_j translate the +1 particle one edge forward and decrement that link electric label e by one, with all arithmetic mod q. At each vertex exact Gauss constraint div e = δ_particle − δ_fixed_background. Moving forward decreases source charge and increases target charge, matching the change of divergence under e−1. T_j is an invertible permutation on the physical Gauss sector; T_j† is the reverse electric/matter update. For q=3 finite links, this is exactly the compact Z3 gauge group, not a continuous-U1 rotor. A static U(1) phase on a link instead gives standard background unitary T_j.

Each normalized hopping term H_j=sin(k_j) σp−cos(k_j) Z is replaced by T_j⊗A+T_j†⊗A†, A=(-Z−i σp)/2 (reverse sign as needed for Hz-). Because A²=(A†)²=0, AA†+A†A=I, and T_j is unitary commuting with spin coefficients, H_j²=I exactly even with operator-valued quantum link translations. Thus the nine factors are real finite-range gauge-preserving operations in the full electric/matter state space, with no field freeze or small-θ approximation. Fermionic many-particle extension remains separate (the single-particle involution property alone does not make the many-body interacting exponential ultralocal). Local electric energy phases exp(-ig Σ centered(e)^2) and magnetic plaquette exp(iκ(P+P†)), P shifts oriented cycle labels, also preserve Gauss. The order-three plaquette exponent has an exact three-term Fourier polynomial in P. Their product is gauge invariant and causal; as before, free Bloch analysis does not apply to the entire dynamically coupled update.

Actual 2×2×1 periodic graph, 4 vertices, 12 positive-direction links (including wrapped self-loops), one mobile spinor and static -1 source. Spanning-tree solve leaves E−V+1=9 free Z3 labels, physical dimension 2*4*3^9=157,464. This thin finite comparator exercises all direction factor types, not a homogeneous 3D physical continuum. 236,196 exhaustive Gauss shift checks (spin spectator) and all 12 oriented plaquette translated cycles checked; random-wave involution max residual1.32e-18. For ten complete macrosteps with κ=.11:
    electric coefficient g | electric E² | site0 probability
    0                      | 5.29743654  | .39900079
    .14                    | 5.56020032  | .36762344
    .6                     | 1.43574434  | .66856381 .
Norm residual below 1.7e-14. The reciprocal field responds to matter hopping; transition phases change with field and vice versa. Comparison is finite one-carrier gauge dynamics, not nonperturbative chiral gauge consistency or a photon dispersion proof.

## Verification / frontier

Run python chiral.py with NumPy and SciPy (OPENBLAS_NUM_THREADS=1 recommended). All main code body executed; frozen JSON includes certified constants, 6000 baseline momentum probes, 1000 tuned probes, 7 slice degree tests, flux spectral count trajectories and gauge dynamics. Exact statements follow algebraic estimates, not interval arithmetic. No hardware or full CI. The supplied nine-factor schedule and calibrated weights are not uniquely forced by information exchange, and no numerical exotic spacetime parameter is inferred. Further directions: combine this exact minimal regulator with actual many-fermion gauge-covariant local mode gates; investigate anomaly-free multiplet mirror interactions (not charge assignment by valley); use the two isolated nodes as strict controls for count-generated Dirac kernels, including the missing lightcone term; seek nonperturbative photon coupling or boundary structure that separates physical chiral sectors without violating Gauss constraints.