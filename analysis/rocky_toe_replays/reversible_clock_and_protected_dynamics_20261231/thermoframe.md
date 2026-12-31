# The same ten quantum records generate opposite stiffness in dual ensembles

Earlier native K5 frame recoupling supplied ten signed Pauli
observables and an exact logical multiplicity. Targeted repo searches
for "Petersen BKM susceptibility", "pentagram Gibbs free energy",
"Legendre force information geometry" and "thermal K5 Pauli response"
found previous Pascal, signed-geometry and thermodynamic work, but
no direct Petersen thermal-response formula. Classical Petersen
adjacency structure is standard (see [Biggs, Algebraic Graph Theory](https://www.cmat.edu.uy/~marclan/TAG/Algebraic%20Graph%20theory%20Norman%20Biggs.pdf)).
The Kubo–Mori metric and relative entropy relation are standard;
see [Hiai and Ruskai](https://arxiv.org/abs/1212.1337).
The following exact operator calculation and strain-ensemble
comparison are project-specific.

## 1. Native 1+4+5 susceptibility spectrum

Use the ten actual signed Pauli labels from the ordinary
S5 lift, lexicographic K5 edge order:

    XII, −IXI, IIX, XXX, IIZ, IZI, −XZZ, ZII, ZXZ, −ZZX.

Call them P_i and v=(1,...,1)/sqrt(10). The sum
L=sum_i v_i P_i is precisely the earlier protected logical X:
L²=I and trace zero. The ten labels anticommute when their
K5 edges are disjoint, whose adjacency graph A is Petersen.
Direct Pauli algebra yields the two exact identities

    C_ij = Tr(P_i L P_j L)/8 = (2 I + A)_ij /5,
    Tr(L P_i P_j)=0   for every i,j.

The verifier calculates these matrices independently. As the
Petersen relation A²=2I−A+J shows, C has eigenvalues 1 (one),
0 (four), 3/5 (five). These are the invariant representations
of the 10 edge permutation module under the ordinary lift.

Now let the supplied equilibrium Hamiltonian be H=-sum_i h_i P_i.
At h=h v, the state is rho=(I+r L)/8 where
a=beta h, r=tanh a. Let t=tanh(a)/a, with t(0)=1.
Write P_i^±=(P_i±L P_i L)/2, the parts commuting and
anticommuting with L. The Kubo–Mori covariance of the commuting
parts has weight 1 and that of anti parts has weight t in the
normalized trace. The r-dependent triple term vanishes by
the exact trace identity; subtracting the mean product gives

    J = dm/dh_vec = beta[(I+C)/2 + t(I−C)/2 − r² vvᵀ].

The eigenvalues are therefore

    β(1−r²)          multiplicity 1,
    β(1+t)/2         multiplicity 4,
    β(4+t)/5         multiplicity 5.

This is a complete thermal response on the actual signed
ten-label system, not a fit to a numerical Hessian. The
1+4+5 thermodynamic response is a representation decomposition
of internal edge observables, not an identification of five
physical spin-two gravity modes. In the symmetric ensemble
the measured means are identical (r/sqrt10 after sign gauge),
yet their fluctuations respond differently along these three
inequivalent sectors. Twelve full matrix tests for beta=.3,1,2
and h=0,.2,1,2 compare the analytic result with independent
matrix log-mean spectral computation to 1.56e−15.

## 2. A sign reversal determined by which quantities are physical

Let p(h)=β^-1 log Tr exp(β sum_i h_i P_i), m=grad p.
This pressure is strictly convex for finite h here because
the ten independent traceless observables have positive
Kubo covariance. If geometry is encoded as a supplied external
coupling h(x), with linear affine h in deformation x, the free
energy F=-p is concave, the response-only Hessian -J is
negative. Without other terms, this cannot stabilize an
interior minimum against those variations.

In contrast, if geometric control fixes the expectation
m of the same ten record observables and minimizes
β^-1 Tr rho log rho subject to these expectations, its
constrained free energy is the Legendre transform

    U(m)=sup_h [h·m-p(h)].

This follows directly by Gibbs relative entropy positivity.
In the interior moment body the Hessian is J^-1, positive
with reciprocal eigenvalues. For the uniform line m=r v,
the exact U is
β^-1[r artanh r + (1/2)log(1−r²) −log8].
It has a divergent curvature in the polarized scalar
direction as r→±1 (at fixed beta), even though the
source susceptibility vanishes. For beta=2, h=2, the
static scalar susceptibility is .0026819014, the four-
and five-mode susceptibilities 1.2498323 and 1.6999329;
the inverse scalar stiffness is 372.86979, the other
inverse stiffnesses .8001073 and .5882585.

The Gibbs relative entropy itself is the pressure Bregman
divergence D(rho_h||rho_g)=β[p(g)−p(h)+(h−g)·m(h)].
Twelve independent finite-difference response tests and
actual constrained moment numerical solves confirm the
predicted dual Hessian locally. The error of the finite
constrained step is largest near saturation and is explicitly
recorded. No assumption that the Legendre-constrained
potential is the universe's Hamiltonian is made.

This is a concrete warning about deriving forces from
error-correction energy: the same state family yields
opposite Hessian signs depending on whether geometry
fixes an external force or a conserved/controlled record
expectation. A physical energy/stress derivation must decide
which variable is dynamical and provide conjugate momentum,
causal propagation, and normalization. One cannot infer
elastic or gravitational stability just from a positive
quantum information metric. The constrained model gives
a mathematical route to positive response stiffness without
inserting a positive quadratic into the source potential,
but the physical constraint law remains supplied.

Replay: OPENBLAS_NUM_THREADS=1 python thermoframe.py.
