# Spherical chord pointers cannot autonomously implement ordinary geometric averaging

Baseline ea243034 (Life 0.71, parallel chord_exchange_20261230), especially
pointer.py, flow.py, dual.py, birth.py. Its actual pointer measurement
uses four anticommuting Hermitian Clifford matrices and implements
rejection sin²(ell/2). We investigate whether a quantum collision
could also implement the classical geometric update on the same pointers.
The related pure-state quantum-adder no-go is known (Oszmaniec et al.,
https://arxiv.org/abs/1505.04955; Alvarez-Rodriguez et al.,
https://arxiv.org/abs/1411.4534). Our argument is about rank-two mixed
Clifford pointers, where global phase is not the obstruction.

## 1. Exact leakage under coherent exchange

For n in unit S³, X=n·Gamma, P_n=(I+X)/2, rho_n=P_n/2.
For m another unit direction, Y=m·Gamma, d=n·m and
B=i(YX-dI)/sqrt(1-d²) (when |d|<1), a Hermitian involution
anticommuting with X and Y. The chord comparison probability is
Tr(rho_n P_m)=(1+d)/2. Use the same coherent partial SWAP as
the recent one-photon model, U=sqrt(1-t)I+i sqrt(t)S.
The first marginal is

    rho'=(1-t)rho_n+t rho_m+i sqrt[t(1-t)] [rho_m,rho_n]
        =[I+((1-t)n+t m)·Gamma + sqrt[t(1-t)] sqrt(1-d²) B/2]/4.

The vector and bivector terms anticommute. Define

    R²=1-2t(1-t)(1-d)+t(1-t)(1-d²)/4.

The eigenvalues of rho' are (1±R)/4 each twice, and its purity is
(1+R²)/4. Since 1-R²=t(1-t)(1-d)(7-d)/4, it has full rank
for every d<1 and 0<t<1. At antipodal directions the commutator
vanishes but the mixture still shrinks. Thus the primitive partial
exchange fails to stay on the rank-two spherical pointer
manifold, even though it is perfectly reversible on the joint system.
The missing information is in the retained bivector and joint correlations,
not simply another classical geometric coordinate. See Ziman et al.,
https://arxiv.org/abs/quant-ph/0110164 for established partial SWAP
homogenization. Our specific pointer spectrum follows directly from the
Clifford anticommutators.

## 2. An exact optimum for deterministic one-copy midpoint operations

The geodesic midpoint for n != -m is u=(n+m)/||n+m||. Suppose a fixed
deterministic quantum channel with one copy of each unknown pointer,
symmetric in inputs and covariant under Spin(4), produces an output
state (not necessarily on the pointer manifold). Its output four-vector
v_i=Tr(Gamma_i rho_out) is affine-linear in each of n,m:

    v=a + A n + B m + C(n,m).

The central SO(4) rotation -I flips vectors but not bilinear terms, so
a=C=0. Rotational covariance implies A,B scalar and exchange
symmetry gives v=c(n+m). The output state is physical for every pair,
including n=m; since ||v||<=1, |c|<=1/2.
Even allowing arbitrary states outside the four-dimensional pointer
family, the squared Uhlmann fidelity to rho_u cannot exceed
Tr(P_u rho_out)=(1+u·v)/2. This is bounded by

    F_max(d) = [1+sqrt((1+d)/2)]/2.

The equal random route/discard channel outputs (rho_n+rho_m)/2,
attains the bound, and has no non-vector component; the two eigenvalues
of P_u rho_out P_u within its support coincide. Thus the optimum is
exact in the stated deterministic covariant one-copy class. It cannot
give the exact midpoint except identical inputs. If exact manifold
preservation is required even without exchange symmetry, the same
argument gives v=a n+b m and ||v||=1 for every d, forcing ab=0 and
a²+b²=1. Only keeping or flipping one endpoint is possible. The flip
is implemented by a chirality matrix anticommuting with all Gamma.

A natural heralded improvement, projection on the two-register
symmetric sector, has success (5+d)/8 and normalized output pointer
vector 3(n+m)/(5+d), which still has radius strictly below one for
d<1. Nothing about coherence or postselection alone enforces the
geodesic normalization.

## 3. Any fixed finite-copy exact midpoint is impossible, even heralded

The stronger result removes covariance and exchange symmetry.
For n=e1, m=e1 cos(theta)+e2 sin(theta), theta in any open
subinterval of (0,pi), the required first pointer component is
cos(theta/2). Let a fixed quantum instrument act on any fixed finite
number of copies of each pointer and any state-independent auxiliary.
The unnormalized output expectation and success probability are both
finite trigonometric polynomials in theta, because the input density
matrix entries are affine in sin and cos. The normalized conditional
expectation is therefore a rational Laurent function of z=exp(i theta).
If it exactly equals cos(theta/2) on any open interval of nonzero
success probability, its rational square is identically

    (z+1)^2/(4z).

But this rational function has a simple pole at z=0, whereas every
rational square has only even-order poles. Contradiction. This
covers any fixed finite-copy quantum instrument, including adaptive
fixed-budget operations with recorded outcomes and arbitrary ancilla,
after combining success branches into the corresponding CP map.
It does not cover variable/unbounded-copy protocols, angle-dependent
classical side information, approximate estimation, or a changed
geometry encoding.

A separate operational sensitivity bound: with n fixed and m varied
in a tangent direction orthogonal to n and m, the midpoint derivative
has norm 1/||n+m||. The pointer fidelity for nearby directions is
(1+n·m)/2, hence its pure-direction quantum Fisher metric is the
round metric. Fidelity monotonicity for k copies of the varied
pointer implies a deterministic exact output would require
k >= 1/||n+m||², diverging near antipodal inputs. This is a
necessary local sensitivity bound, not sufficient to evade the
rational-function no-go.

## 4. Approximation and resource cost

A classical controller can measure the four Gamma observables on
separate copies of both states, and normalize the estimated sum.
This is a constructive but not autonomous exact exchange, and
fresh copies plus external reference are counted. If each component
is estimated within epsilon, sum error <=4 epsilon and normalized
direction error <=8 epsilon/||n+m||. For desired error delta
and failure probability zeta, if ||n+m||>=smin, the conservative
Hoeffding sufficient count per observable is
128 log(16/zeta)/(delta² smin²). This scales badly near antipodal
directions. The actual simulation uses 1024 binomial shots of the
estimator for each of 16 settings. At 2048 copies per input, RMS
direction error is .08762 at angle 1.2 from antipode and .57128
at .15 from antipode, confirming the geometry dependence.

Replay midpoint.py: 640 direct 16-dimensional unitary comparisons;
max marginal error 1.11e-16, purity 2.22e-16, spectrum 5.56e-16;
optimal fidelity/support and heralded symmetric sector verified.
A rational valuation certificate explicitly checks the odd pole.
No physical photon experiment or emergent time claimed.
