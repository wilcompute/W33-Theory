# Lorentzian area tomography and the coherent-source entropy obstruction

Baseline 136acf3f (parallel Pass13151, Life 0.69). Reviewed Passes 13148–13151
and Life sections waves, blocks, sum, rest. The latest parallel area yardstick
is corrected and tests spacetime balls on Euclidean S4; the moving-source
Lorentzian inference needs a distinct check. The small-ball identities and
first-law caveat are established physics, not claimed here as discoveries.
Project-specific results: finite ten-probe reconstruction and held-out boost
test, signed trace quadrature, and an explicitly energy-bearing coherent-source
counterexample on a 343-site lattice, with modular-weight calculation.

## 1. What the observer argument actually measures

In signature (-+++), at o choose timelike unit u and orthonormal spatial frame
E in u-perp, and let the space ball consist of exp_o(y^i E_i). Extrinsic
curvature vanishes at o in RNC. Spatial RNC curvature trace is

    R_sp = R + 2 Ric(u,u) = 2 G(u,u).

At fixed flat-equivalent volume V0=4*pi*r^3/3, the leading area change is

    delta A = -4*pi*r^4 R_sp/30 = -4*pi*r^4 G(u,u)/15.

This is the d=4 geodesic ball result in Jacobson's entanglement-equilibrium
paper (https://arxiv.org/abs/1505.04753, equations 5–8). With universal
entropy per area eta, conformal modular Hamiltonian, leading order in
ball radius and state perturbation, and the equilibrium assumption,
the same ball measures T(u,u). These are physical assumptions, not
conclusions of area counting on a fixed graph. Nonconformal matter
requires extra terms/care. The residual S=G−8*pi*G_N*T has all timelike
contractions equal to one number C iff S=−C*g. Conservation would then
make C constant on connected spacetime, subject to smoothness and
covariant conservation, reproducing the undetermined cosmological term.

Finite proof: the ten probes are rest, six boosts gamma*(e0±v*ei),
and three boosts gamma*(e0+v*(ei+ej)/sqrt(2)), 0<v<1. The rest
measurement gives S00, axis differences give S0i, axis sums give Sii,
and mixed directions give Sij. Ten independent contractions suffice
and fewer cannot identify an arbitrary symmetric tensor. For the
constant case all 10 give S=-C*g. As a held-out physical test, fit at
one speed and repeat at another rather than assuming a tensor exists.
An additional rank or speed-independent statement about lattice
matter and geometry needs the corresponding boosted observables.

## 2. No positive Lorentzian observer average gives the action

There is no finite invariant normalized probability over the noncompact
future unit hyperboloid (see Bombelli, Henson, Sorkin,
https://arxiv.org/abs/gr-qc/0605006). More directly any positive
average of u^a u^b is positive semidefinite as a real coordinate
quadratic form, and strictly positive on a nonzero null covector;
it cannot be proportional to the indefinite Lorentz metric. Thus
"average over all time directions" is not an available positive
probability/entropy average, even if the Euclidean S4 test succeeds.

There is a signed *algebraic quadrature*, which is not a probability
measure. For any symmetric S, using the same rest and six axis probes,
let y_{i±}=S(u_{i±},u_{i±}), y0=S00. Then

    tr_g S = sum_{i,sg} y_{i,sg}/(2 gamma² v²) - (1+3/v²)y0.

The signed coefficients reconstruct eta exactly. The negative
coefficient is inevitable, and the stencil's noise sensitivity grows
like v^-2 as v goes to zero. This is a useful finite laboratory
diagnostic rather than a physical derivation of a Lorentzian action.

## 3. Nontrivial moving-source area replay

Choose explicit G with diagonal (.30,.09,-.05,.02), offdiagonal
G01=.07,G02=-.046,G03=.021,G12=.031,G13=-.025,G23=.017. Construct
an algebraic Riemann tensor with this Einstein trace and a seeded
Ricci-free Weyl component. On each boosted spatial frame use the
quadratic normal-coordinate metric
g_ij(y)=delta_ij−R_ikjl y^k y^l/3. Its radial contraction is exactly
Euclidean; integrate induced area and volume with Gauss quadrature,
solve the fixed-volume radius, and infer G(u,u) from the leading
formula. This is a finite RNC comparator, not a simulated full
Lorentzian Regge world or an assertion about the unknown higher
derivatives of a real metric. All tensor contractions checked through
two boost speeds .35,.70, radii .08,.04,.02, with independent speed .53
held out. At r=.02 reconstruction Frobenius errors are 9.743e-6 and
1.749e-5; held-out errors 1.487e-6 and 3.377e-6. They decrease by
approximately four per radius halving as expected for this truncated
metric. The design condition numbers are 55.46 and 26.22. This checks
offdiagonal and momentum response, not just a symmetric de Sitter case.

## 4. Entropy alone cannot source even free coherent matter

A distinct limitation is exact on every finite harmonic lattice.
Take canonical scalar H=(p^T p+x^T K x)/2, K positive, vacuum |0>.
For arbitrary displacement (q,p0), the Weyl unitary is a product of
on-site displacements. For every spatial subsystem A,

    rho_A(q,p0) = W_A rho_A(0) W_A†,
    delta S_A = 0.

Free evolution maps a coherent displacement to another coherent
displacement and the same statement holds at every time. In contrast,

    delta E = (p0^T p0 + q^T K q)/2 > 0

unless the displacement is zero. Opposite signs of p0 at fixed q
also change the momentum/current while retaining identical marginals'
entropy. Thus even the complete family of all equal-time subsystem
entropies cannot determine energy or momentum on a fixed lattice.
Jacobson explicitly notes the coherent-state caveat to extending the
first-order equilibrium result to finite state variations (discussion
of arXiv:1505.04753). This is not an objection to that first-order
result: a weak coherent displacement's excess energy is quadratic in
its amplitude, whereas the entropy first law is linear in the density
matrix variation.

The exact missing information is relative entropy, not a fitted
coefficient. For the reduced reference vacuum sigma_A, K_A=-log(sigma_A),

    D(rho_A||sigma_A) = delta<K_A> - delta S_A = delta<K_A>.

The reduced Gaussian covariance determines the modular kernels
Wq,Wp by symplectic diagonalization, so for coherent displacement
delta<K_A> = (q_A^T Wq q_A + p_A^T Wp p_A)/2. All entropy
eigenvalues are exactly unchanged, whereas these modular energies
are positive. On a periodic 7^3 scalar lattice at mass .25, a localized
q and two opposite p packets yield energy 6.6826968602 and opposite
lattice momentum proxies ∓3.3949820495. Across 7,19,27,33 sites,
modular energies at amplitude one are 10.81715,15.27514,17.29477,
23.52018, all relative entropies, with entropy change exactly zero.
Four amplitudes verify the quadratic scaling. The momentum proxy is
the central-difference p*grad q, not a physical continuum four-vector
or a derived stress coupling.

One possible *necessary repair* beyond first order is testing fixed-volume
area balance against delta S_A+D, which is exactly modular energy.
This has sensitivity to the coherent source, but is just an identity
until the microscopic dynamics yields that response; it neither
prescribes the correct geometry nor uniquely selects the gravitational
coupling. Test boosted time cuts and covariant gauge-field/fermion
sources next. Fixed-region entropy and relative entropy carry different
physical information; do not equate them.

Replay: OPENBLAS_NUM_THREADS=1 python observers.py. Output observers.json.
No whole-repo CI or physical experiments. Additional primary references:
Gibbons–Solodukhin https://arxiv.org/abs/hep-th/0703098 (small causal
diamonds), Wang https://arxiv.org/abs/1904.01034 (different diamond
constructions); the present fixed-volume spacelike ball is specifically
Jacobson's, not interchangeable with a null-cone cut.
