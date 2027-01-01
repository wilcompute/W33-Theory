# Clock, geometry and independent checks

## Can an oriented configuration select its own neighbours?

clock.py uses the earlier C20 stabilizer and recomputes its eight optimal fixed orientations. Let A be the 40 by 40 adjacency of unsatisfied pairs, U the permutation of rays by a candidate primitive generator and G its four-dimensional lift. For every configuration all generators tie at tr(AU)=15. At two steps tr(A squared U) is either 115 or 155. Favoring the larger number of shared frustrated neighbours leaves two inverse pairs on the lift.

To test whether the central sign ambiguity is intrinsic, define D_j as the diagonal of A to the j-th power, and form

    C(U) = tr(D_3 A D_4 A^2 (U - U^T)).

This compares walks weighted by local triangular and four-step returns. Its magnitude is 160 or 720 in the enumeration. Under inversion both C and the signed ternary trace of G change sign (G is anti-symplectic). Under multiplication by the central minus sign, only the latter changes. Thus choosing positive product after maximizing the two-step score leaves exactly one inverse pair. These are permutation and conjugacy invariants and carry to all conjugate configurations of the previous replay. This is a constructive distinguishing rule found by searching walk observables. The opposite sign convention is equally possible. The dynamics has yet to choose a convention.

The Laplacian 2-G-G inverse on a regular orbit in the odd sector under G to the tenth power has a lowest Fourier pair at relative frequencies +/-1/20 and a gap 2(cos(pi/10)-cos(3 pi/10)). This uses the permutation representation. The odd sector is an assumption and all four regular orbits contribute copies. There is no automatic decoupling of the excited modes. A symmetric nearest-neighbour jump law has zero entropy production even with 240 frustrated pairs. Rates exp(+f), exp(-f) instead give affinity 40f and entropy production 2f times drift. The sign of the current flips with the supplied bias. A chiral statistic is available but irreversibility does not follow from the static frustration.

## Full spatial dependence as a control for Life 0.188

gravity.py uses non-diagonal positive g and arbitrary symmetric momentum density p on a periodic three-dimensional test field. Assume the ADM ansatz with kinetic density (p_ij p^ij - lambda tr(p)^2)/sqrt(g) and potential -sqrt(g) R. For two lapses N,M write H_ij=N Hess_ij M-M Hess_ij N and v^i=g^ij(N d_j M-M d_j N). Antisymmetrizing removes derivative-free lapse terms. Contract the curvature variation H_ij-g_ij tr(H) against 2(p^ij-lambda g^ij tr(p)). In three dimensions the bracket becomes

    2 integral p^ij H_ij + 2(2 lambda-1) integral tr(p) tr(H).

The first term is the diffeomorphism generator because the symmetrized covariant derivative of v is H. Arbitrary off-shell closure with this generator requires lambda=1/2 within this ansatz. Extra constraints could change the question. The code checks this identity against a separate coordinate Lie derivative, using grids 8 through 32. Lambda .45 leaves a residual .05146. A scalar kinetic and gradient pair gives its momentum term with the same shift if the product of their normalizations matches the gravitational one. At grid 32 the scalar mismatch is below 1e-15. This tests a known continuum structure after assuming the curvature term.

For a separate flat-space test use link-centered differences q_i=2 sin(k_i/2) in staggered Fourier frames. Project the six symmetric components with the transverse traceless projector and apply the linearized spatial Einstein operator. All 511 nonzero modes of an 8-cubed grid have two TT components with eigenvalue q squared over two. Centered site differences give seven additional zeros. The TT projection is explicitly imposed. This checks the symbol and gauge directions, without deriving a native Hamiltonian, nonlinear lattice brackets, universal matter coupling or Newton's constant. Related work includes [linearized Regge gravity](https://doi.org/10.1103/PhysRevD.91.124034) and [alternative constraint closure](https://arxiv.org/abs/1010.5531).

## Three independent experiments in independent.py

1. A driven two-site cell with hoppings 1 +/- (offset + .55 cos t) and opposite on-site terms +/- .9 sin t. The lower-band plaquette calculation gives Chern numbers +1 and -1 for opposite drives and zero when offset .75 excludes the degeneracy. Mesh sizes 10, 20 and 40 agree. This is a possible photonic transport control. It requires a drive. [Thouless pumping review](https://arxiv.org/abs/2210.02050).
2. A phase test on the actual Life 0.188 residue metrics. The phase of G12 G23 G31 cancels eigensolver rephasing but changes sign under an odd relabeling. With 96 trial sections the sampled phases range from .0070 to .0368 radians. Quadrature variation is material. Even a stable phase would require an ordering and two physical flavor operators before interpretation as CP violation. [Bargmann invariants](https://arxiv.org/abs/2506.17132).
3. How much timing information survives without a record? Unit-rate Poisson jump count N has Fisher information 1/t for time t. Given N, the endpoint on a twenty-cycle with fixed directional bias is independent of time. Directly evolve the endpoint distribution p and compare t sum (p'_i)^2/p_i. At ten expected exchanges, unbiased motion retains .04715 of count information, one-way motion .96083. At 200 both retain less than two parts in ten million. The count observable and the cyclic state are experimentally distinct. This comparator assumes an external rate. [Context on clock precision](https://arxiv.org/abs/2308.10074).
