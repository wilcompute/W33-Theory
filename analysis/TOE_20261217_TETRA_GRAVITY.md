# From a dark doublet to a local constrained spin-two lattice

17 December 2026. Base e6d60bfa5. See [exchange tests](TOE_20261217_EXCHANGE_TESTS.md) and [companion calculations](TOE_20261217_TREE_AND_METRIC.md). The suffixes below refer to toe_20261217_ Python scripts and their matching JSON. This is an explicit linear construction. The order parameter, constraints and Hamiltonian are hypotheses, with no derivation of a nonlinear equivalence principle.

## A negative control and an ordered state

The earlier exchange graph has 40 sites, each coupled to 36 of the 120 grid columns. Let X have independent unit phases on this support. The 1281 cycle phases determine ||XX* - 36 I||_F^2. Here * denotes adjoint. phase_energy tries twelve continuous minimizations. The best value is 18.98437 from 172800 at zero flux. The real Hessian includes the second variation of XX* against the residual. The Jacobian alone gives an incorrect gauge count at nonzero residual. At the best sampled point all 1281 nongauge curvatures are positive with minimum about .064. There is no triplet of flat directions there. Global optimality is unknown.

Instead use the two-dimensional dark space in each repeated triple as a complex qubit. Its traceless Hermitian observables have three real Pauli components. This choice supplies a three-component order parameter before minimization. Put one unit Bloch vector on each incidence of a site and a four-clique. Assume a common frame for comparison. At each of the 80 incidence vertices minimize the nonnegative energy

    |sum v|^2 + ||sum vv^T - (4/3)I||_F^2.

At zero energy the four unit vectors form a regular tetrahedron. Indeed the Gram matrix is 4/3 times the projector perpendicular to the constant vector. The qubit projector overlaps are 1/3. A zero exists because the regular bipartite incidence graph admits four disjoint perfect matchings by Hall's theorem. Assign to the matchings the four rows t of T=(+++,+--,-+-,--+) divided by sqrt(3). This breaks the full symmetry required by the previous obstruction. This energy need not be the unique microscopic interaction.

dark_tetra constructs the cliques directly from the logical phase polynomial. For 100 randomized factorizations the real linear system for 80 rotation vectors,

    (omega_site - omega_clique) cross t_color = 0,

has nullity three in every case. The remaining modes are global rotations, not spatial translations. This is numerical local rigidity for the tested assignments. It does not prove absence of other disconnected minima.

## Translations from the same state

For adjacent i,j in clique l, assign v_ij=t_il-t_jl using unnormalized integer rows. The row sums vanish and sum over directed edges of vv^T is 1280 I. On the full 40+120 graph repeat each column three times. A spanning-tree gauge on the collapsed directed graph gives the period lattice with basis columns (4,0,0),(2,2,0),(2,0,2), of volume 16. These are twice the usual FCC primitive lattice up to basis change. The periods also lift to the bipartite double cover because a clique triangle has odd length and zero voltage, allowing parity adjustment. Repeated columns can be chosen consistently along the lift.

Set f=sum exp(i k.t). The phased adjacency has constant row sum |f|^2-4 by summing first within and then across cliques. The top singular value near zero is this row sum by continuity from the isolated eigenvalue 12. Thus the lowest normalized exchange band near zero is

    1-(|f|^2-4)/12 = (4/3) s,    s=1-|f/4|^2.

The script checks this on 40 small random momenta. The following field model uses s globally as a separate, local continuation with time rescaled. No claim is made that the lowest graph band agrees globally.

## Information metric and the missing constraint

In bures_wave, encode a tensor h by delta rho=sum h_ij sigma_i tensor sigma_j /4 at the maximally mixed two-qubit state. Both marginals have zero variation. The Bures squared line element is ||h||_F^2/4. The unprojected positive metric alone removes no modes, and this small neighborhood includes separable states. This is distinct from holographic [entanglement first-law gravity](https://arxiv.org/abs/1312.7856). We first impose a transverse traceless restriction as a control. The naive transverse trace has variable squared norm, invalidating a direct use of the continuum trace subtraction. The following dilation repairs it.

## Exact local constraint algebra

local_adm uses orthonormal symmetric tensor coordinates with Frobenius inner product. Set B=[1,T]/2 and

    U = B^T diag(exp(i k.(t_j-t_0))) B = [[a,d^T],[d,M]].

U is symmetric and unitary. Thus s=d* d=1-|a|^2, M conjugate(d)=-conjugate(a)d, MM*=I-dd*. With m=vec(M), g=vec(dd^T), D h=h conjugate(d), define

    C = s m + conjugate(a) g
    K = I - m m*/2
    V = s I - 2 D*D - s m m* + g g* - a m g* - conjugate(a) g m*.

All symbols are finite Laurent polynomials on the primitive lattice. Opposite momenta are conjugate. The real canonical Hamiltonian has quadratic terms (p* K p + h* V h)/2 with constraints Dp=0 and C*h=0.

For s>0 let P=I-dd*/s and Q h=P h P^T. Then Q projects onto ker D. Unitarity gives R=Qm=C/s, R*R=2. To see the norm, M has squared norm 3-s and its discarded part is -conjugate(a)g/s with squared norm 1-s. Expansion gives

    V=s(Q-R R*),   DC=0,   VD*=0,   KC=conjugate(a)g.

The potential's apparent denominator cancels because 1-|a|^2=s. The four constraints commute and their time derivatives vanish modulo the constraints: in particular C*Kp=a d*Dp. The three longitudinal gauge directions of h and one scalar gauge direction of p leave two canonical polarizations. On their common transverse, R-orthogonal slice K=I and V=sI. Consequently omega^2=s=|k|^2+O(|k|^4). The only zero is the reciprocal origin since all four phases must coincide. Homogeneous modes require separate boundary conditions.

The repo already has an [oblique staggered FCC construction](toe_20261211_fcc_oblique_canonical_gravity.py). The distinct ingredient here is a four-channel unitary dilation with ordinary lattice differences and a momentum-dependent trace. See also [constraint-preserving linearized discretization](https://arxiv.org/abs/gr-qc/0404052). This construction is covariant under the tetrahedral permutations and does not establish full nonlinear diffeomorphism invariance.

## Sources and topology

For Dp=j, C*h=a rho, dot p=F-Vh and dot h=Kp, use dot j=DF and dot rho=d*j. This makes density averaging local, including at a=0 where an unaveraged constraint source would be frozen. The static scalar solution h=R a rho/(2s) with the corresponding lapse multiplier contributes

    -|rho|^2 |a|^2/(4s) = -|rho|^2/(4s) + |rho|^2/4.

Averaging changes only a contact term. Separated equal-sign sources attract. On a 128^3 torus with zero mode removed the primitive-axis Green difference at 8 to 9 steps is .0062463 versus .0062522 in the continuum with cell volume 16. No absolute Newton constant follows. source_ward checks all 24 tetrahedral permutations and simultaneous kick-drift-kick evolution with prescribed stresses. The worst constraint defect across 288 cases of 32 steps was below 3e-14. This is not dynamical matter backreaction.

Project the rotation generator along momentum into the two physical modes. Its two eigenlines on six sphere meshes (radii .05,.5,1 and two resolutions each) have numerical Chern numbers -4 and +4 from overlap phases, as expected for [helicity-two waves](https://doi.org/10.1007/JHEP11(2024)150). At finite lattice momentum the actual eigenvalues need not be exactly +/-2. This is a topological and dispersion test, not an observation of gravitons.
