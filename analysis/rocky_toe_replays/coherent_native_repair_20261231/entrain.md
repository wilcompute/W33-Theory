# Causal entrainment and a local finite-density quantum resource

This continues the prior `clocklocal.py/md` counterflow and local-global gap obstruction, and the preceding finite collective resource energy law from `clock.py/md`. Repository Life sections explicitly limited stable principal characteristics to comoving backgrounds; the previous packet found an exact counterflow instability in that particular non-entrained action. Established references are [Samuelsson et al., Relativistic two-stream instability](https://arxiv.org/abs/0906.4002) for generic relative-flow tests and [Babichev, Mukhanov, Vikman, k-Essence and causality](https://arxiv.org/abs/0708.0561) for effective kinetic cones. We deliberately choose a different constitutive model here, rather than claiming the prior equation of state is preserved.

## A. An explicit irreducible nonlinear entrainment family with all counterflows causal

Use Lorentz signature (-,+,+,+). Consider two shift-symmetric scalar gradients p,q treated as contravariant vectors (a common orientation convention is chosen future-directed). Let X_r=-r.r/2. Define the local covariant action density

    W = X_p + X_q + sum_{j=1}^3 lambda_j X_{p+jq}^2, lambda_j>0.

The cross terms depend on the invariant p.q, not merely the two proper densities. This is an actual entrainment action with two conserved shift currents, each a positive combination of future-timelike p,q,p+jq for all future-timelike p,q. Constants carry appropriate dimensions; numerical units are dimensionless. The currents need not coincide with the bare gradients. The action is invariant under both independent shifts.

Let R=p+q and choose its rest frame, so p_sp+q_sp=0. Then

    |q_sp| < min(p0,q0).
    v_j = (j-1)|q_sp|/(p0+j q0) < (j-1)/(j+1), j>=1.

To prove the second inequality, let x=q0/(p0+q0) in (0,1), and bound by (j-1) min(x,1-x)/(1+(j-1)x), maximized at x=1/2. Therefore every entraining combination is timelike and at most half the speed of light in the R rest frame, uniformly in the original relative rapidity.

For one term F(X_r) with r=c1 p+c2 q, the field-space principal symbol acting on two perturbations equals

    c c^T [-F'(X_r) eta^{mu nu} k_mu k_nu + F''(X_r)(r^mu k_mu)^2].

The sign convention is such that an ordinary massless scalar gives omega^2-k^2. For F=lambda X^2, F'=2 lambda X>0 and F''=2 lambda>0. In the R rest frame the temporal coefficient is positive and the spatial stiffness for a unit spatial direction u obeys

    F' - F'' (r_sp.u)^2
       >= 2 lambda (X_r-|r_sp|^2)
       = lambda (r0^2 - 3 |r_sp|^2)
       > 0,

since v_j^2<=1/4<1/3. The same estimate holds for arbitrary spatial derivative arrays of the perturbation fields, since each squared projected derivative is bounded by the squared norm of its spatial gradient. The two canonical kinetic terms provide strict field-space positivity. Hence the sum has a positive quadratic energy controlling time and all spatial derivatives in this common rest frame. The mixed time-space derivatives cancel in the conserved frozen-coefficient quadratic energy. The linearized first-order gradient system admits this positive symmetrizer (with the usual curl constraints on scalar gradients). Every directional characteristic has real frequencies and a complete characteristic system, even when the original two bare gradients have arbitrarily high relative rapidity.

Moreover for every metric-timelike real covector -eta^{mu nu}k_mu k_nu>0, the principal symbol is positive definite, again because of the canonical terms and nonnegative rank-one additions. The metric-timelike cone therefore lies inside the common hyperbolicity cone. By duality of the hyperbolicity cone and propagation cone, characteristic signal propagation is contained in the metric causal cone. This is stronger than testing phase velocities along a few sampled axes. It is a local principal-symbol result; it does not establish nonlinear global existence or absence of shock formation.

Energy-momentum is also physically controlled on this future-timelike branch: each canonical term is a stiff perfect fluid (rho=p=X), each X^2 term has rho=3lambda X^2, p=lambda X^2 in its own rest frame. Each satisfies the dominant energy condition; the sum does because the future causal cone is convex. This is a model-based joint stability and causal-energy construction, not a derivation of gravity.

### Why the nonlinear entrainment is not just two independent actions in a new linear basis

Restrict the gradients to collinear future timelike vectors with amplitudes x,y. The quartic part is proportional to sum lambda_j (x+j y)^4. Its binary quartic catalecticant is the 3x3 matrix of binomial-normalized moments M_{rs}=sum_j lambda_j j^{r+s}, 0<=r,s<=2. With three distinct j and positive weights its rank is three. Any quartic that is a sum of two fourth powers of linear forms has catalecticant rank at most two. A decomposition into two independent shift-symmetric single-field kinetic actions after a constant invertible field transformation would imply precisely such a quartic separation (already on the collinear branch). Thus this action cannot be decoupled that way. The integer ratios lambda=(2,3,4) give determinant 96, and the sample weights (.2,.3,.4) merely rescale the matrix. This is not a proof of irreducibility under arbitrary derivative-dependent nonlinear transformations.

Numerical verifier: 160 backgrounds spanning disparate masses and very high relative gradients, five spatial directions each, total 800 quadratic eigenvalue tests. Four real metric-subluminal roots per test, max observed |omega/k|=.9862205, scaled determinant residual <1.7e-16. Every tested principal temporal, spatial and timelike matrix was positive definite. The theorem above, not finite sampling, supplies the all-relative-flow certificate.

Physical limitations: no proof that this specific polynomial master function comes from the preceding microscopic lock, no preservation of the original EOS, no independent dilute matter limit (the second current may remain nonzero when its bare gradient tends to zero), and no scalar-/vortical-/gravitational global nonlinear completion. These are separate constraints on the TOE, not falsified by this constructive healthy comparator.

## B. A local finite-density resource with uniform gap and reciprocal gauge-covariant propagation

The preceding volume gap theorem invalidated a single delocalized one-particle lock as a bounded-locality replacement for the global shared resource. Instead replicate a finite internal resource next to each cell. With finite local integer occupation n in {0,...,Nmax}, choose a_n=n/(n+1) and two-level onsite Hamiltonian

    h_n = Lambda (I-|u_n><u_n|) + delta |1><1|,
    u_n = sqrt(1-a_n)|0> + sqrt(a_n)|1>.

Its exact eigenvalues are E_±(n)=(Lambda+delta ± sqrt[(Lambda+delta)^2−4Lambda delta a_n])/2. This is the same supplied two-dimensional finite-lock eigenenergy law, now applied locally, with a local internal gap >=Lambda-|delta|>0. Local energy depends on each cell's occupation, not just total filling; coarse graining and continuum constitutive matching remain open.

Let W_i(n_i) be the onsite occupation-controlled rotation whose columns are the two eigenvectors and W=product_i W_i. Let H_m be any finite-local-range occupation-hopping Hamiltonian including dynamical gauge links, with exact Gauss's law. Define the physical parent

    H = sum_i h_{n_i} + W H_m W^dagger.

In rotated coordinates, this is exactly

    W^dagger H W = H_m + sum_i [E_-(n_i)+gap(n_i) |1><1|_i].

All local dressed resource excitation projectors are conserved, although occupations move coherently. This matters because the occupation-dependent resource ground orientation changes every time a particle passes a cell. The dressed hop does that update coherently in the very same local interaction: an occupation-changing term at i,j is conjugated only by their two onsite rotations. The Wilson link translation is unchanged, and W commutes with local electric and matter Gauss operators. No global resource flag, all-to-all coherent hopping, external measurement or scheduled constraint switching is required.

For an arbitrary finite graph, fixed physical gauge-charge sector, and any allowed occupation basis, every fixed nonzero resource pattern s adds an operator-positive onsite diagonal potential sum_i s_i gap(n_i) >= |s| (Lambda-|delta|) I to the common matter Hamiltonian plus E_-. The min-max principle proves the ground energy of that sector lies at least |s|(Lambda-|delta|) above the all-resource-ground sector's ground energy, independent of volume and of hopping strength. This is a lower bound on the gap between sector minima, not a claim of a spectral gap isolating the entirety of the extensively broad all-ground band. Its dynamical invariance is exact because the projectors commute with the Hamiltonian.

The simulator instantiates a closed four-site ring with matter occupations 0,1,2, total matter 4, centered background charge 1 per vertex and quantum Z3 electric links. Each bosonic occupation hop is accompanied by the correct link shift preserving E_out−E_in=n−1 mod3. The matter/electric Hilbert space has 57 states, and four local two-level resources give 16 sectors, 912 total states. At Lambda=4, delta=-.5, hopping=.35 and electric coefficient=.2, 240 nonzero gauge-covariant hopping matrix elements passed local support tests: the dressed hop acts identically on the untouched resources. The exact rotated representation was compared against the onsite physical lock plus dressed bare hopping, max residual1.25e−14. The resource-sector ground gap is bounded below by3.5, observed3.8972353433.

This repairs precisely the prior single delocalized lock obstruction by changing the architecture to an extensive set of local finite resource cells and an engineered local dressed exchange operator. The construction does not claim autonomous derivation of the control rotations, robust protection from arbitrary perturbations, or a whole-band spectral gap, and its Z3 link comparator is not a continuum photon. It supplies a mathematically exact, moving, locally locked resource network. Combining its continuum limit with Part A's healthy entrainment remains an open physical derivation.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python entrain.py`. Requires NumPy and SciPy. Both analytical identities and numerical verification are stored in this report and `entrain.json`.
