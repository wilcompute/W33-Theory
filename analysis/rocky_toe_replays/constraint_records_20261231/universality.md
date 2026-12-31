# A common-cone averaging law for arbitrary stratified static metrics

Baseline: the previous dynamical_comparison_20261230/coarse.md identified a scalar/Maxwell cone mismatch at unit lapse. Parallel master e9f6437 (Pass 13155) corrects free-body radiation response and gives a linear static curvature minimization; the accompanying 0.82 lapse walk is a supplied scalar comparator. This result asks the distinct question whether *any* positive spatial clock lapse repairs the shared cone in a supplied periodic geometry. We obtain an exact classification for layered metrics, a nonflat repair and a finite-wavelength falsifier. No gravitational dynamics or physical clock law is derived.

## Homogenization with an arbitrary positive lapse

Let the static spacetime metric be ds²=−N(x)^2 dt²+g_ij(x) dx^i dx^j where all functions depend periodically on the first spatial coordinate x along the layers. Let r=√det g and A=r g^-1. Impedance-matched vacuum electromagnetic constitutive permittivity and permeability both equal A/N; the minimally coupled massless scalar has spatial stiffness N A and inertia r/N. These follow directly from the covariant Maxwell and scalar actions, in the absence of shift and magnetoelectric couplings. Static homogenization uses separate periodic conductivity correctors (Kristensson, "Homogenization of the Maxwell equations in an anisotropic material", https://doi.org/10.1029/2001RS002573). For positive bounded periodic coefficients the effective tensors satisfy these cell equations in the nonresonant long-wavelength regime.

For A=diag(a,b,c), the effective Maxwell constitutive tensor W and scalar stiffness B are
    W=diag(1/<N/a>, <b/N>, <c/N>),
    B=diag(1/<1/(Na)>, <Nb>, <Nc>), K=<abc/N>.
Here < > is normalized cell average. Along arbitrary k, Maxwell ω² = k^T W k/det W (equal epsilon and mu), whereas scalar ω² = k^T B k/K. These are quadratic macroscopic dispersion laws, not a claim of equal finite-frequency Bloch bands.

Define a probability measure w normalized from the density 1/(Na), and three observables:
    Y=ac=g_yy, Z=ab=g_zz, U=N².
Then the exact ratio in the normal direction is
    v_scalar,x² / v_Maxwell,x² = E_w[Y] E_w[Z] / E_w[YZ].
Matching the other two axes once this condition is met is equivalent to Cov_w(U,Y)=0 and Cov_w(U,Z)=0. Thus

    scalar/Maxwell common homogenized cone
       iff Cov_w(Y,Z)=Cov_w(U,Y)=Cov_w(U,Z)=0.

The moment identities are necessary AND sufficient; they constrain clock, tangent geometry, and averaging weights jointly. Any spatial lapse is allowed in the derivation, not fitted independently for the two fields.

## General sheared metric

Use the block notation A=[[a,v^T],[v,C]], where v is a tangential two-vector, and T=a(C−vv^T/a) is SPD. The periodic layered conductivity formula for qA with scalar q(x) gives a normal block h=1/<1/(qa)>, mixed block hm^T with m=<v/a>, tangent block <qT/a>+h m m^T. Consequently both Maxwell and scalar effective matrices are block-diagonalized by the same constant shear, independently of N. Put q0=<1/(Na)>, U=N² and use the same w density. Their shear-reduced tensors are W'=diag(1/(q0 E U), q0 E T), B'=diag(1/q0,q0 E[UT]), K=q0 E det T. The common shear has unit determinant. Hence the general criterion is

    det E_w T = E_w det T,
    E_w[UT] = E_w U · E_w T.

The normal velocity ratio in this common shear frame is det(E T)/E det T (also the ratio for the original normal wavevector). In components determinant equality says Cov(T11,T22)=Var(T12). The diagonal case is a specialization. The exact formulas and equivalence were checked in 300 randomized rational SPD three-phase systems (nonzero shears included).

## No clock-only repair in a large class

For isotropic conformal layers A=a(x)I, Y=Z=a². Thus the normal ratio is (E_w a²)^2/E_w a⁴<1 for every positive finite bounded lapse when a is nonconstant: strict variance under positive measure. Arbitrarily weighting clock events cannot make these two minimally coupled fields agree macroscopically. For two-phase diagonal media with positive volume fractions, covariance of any pair is p(1−p) times their phase differences. The necessary and sufficient common-cone test therefore says at most one of Y,Z,U can differ between phases. This was exhaustively verified in 19,683 rational cases, of which 5,103 satisfy the equality. For anticorrelated Y,Z the normal scalar speed can instead exceed the Maxwell speed; e.g. equal-volume phases Y,Z=(1,4),(4,1), a=N=1 give squared ratio 25/16. Every local field still shares the same microscopic relativistic cone, so this is a comparison of low-frequency phase speeds, not superluminal propagation relative to a local metric.

## A genuinely curved exact repair

There is a nontrivial escape. Choose periodic smooth profiles on 0<=x<2pi:
    aN=1, Y=2+cos x, Z=3+cos(2x), U=4+cos(3x), N=sqrt(U).
Then b=Z/a, c=Y/a and g=diag(YZU,Y,Z). The measure w is uniform. Pairwise orthogonality of the three cosine harmonics enforces all three exact covariance conditions. Both fields have the identical effective squared-speed tensor diag(1/6,2,4/3). Yet this is not a flat-coordinate relabeling: the spatial tangent-plane sectional curvature is −Y'Z'/(4YZ gxx), not identically zero (maximum absolute value 0.0053956314 on the 32768 mesh). This is an explicit curved, variable-lapse comparator with a shared coarse cone. It does not explain why a quantum record Hamiltonian would select these profiles.

An exact four-phase Hadamard analogue uses equal fractions, (Y,Z,N)=(1,2,1),(1,4,2),(3,2,2),(3,4,1), and a=1/N. Pairwise orthogonality under w gives the same leading normal squared speed 1/6, despite variance in all three quantities. The tangential values differ from the smooth example (N² has mean 5/2), but agree between scalar and Maxwell.

## Finite-wavelength differences and one exact all-band exception

The normal Bloch equation for scalar is (pψ')'+r_wave ω²ψ=0 with p=Na, r_wave=abc/N; Maxwell polarization E_y has p=N/c, r_wave=b/N. The per-layer transfer for (ψ,pψ') has diagonal cos qd, upper sin(qd)/(pq), lower −pq sin(qd), q=ω sqrt(r_wave/p). Bloch cos k equals half the trace of the product of layer transfers. Exact rational series through ω^4 yields ω²=C k²+D k⁴+O(k⁶), C=1/(2A), D=(B C²−1/24)/A when halftrace=1−A ω²+B ω⁴+... .

For the four-phase Hadamard repair:
    scalar:  ω²=k²/6 − 11 k⁴/10368 + O(k⁶),
    Maxwell: ω²=k²/6 − 5 k⁴/5184 + O(k⁶).
Even exact covariance-matched coarse cones do not imply all-wavelength equivalence: difference is −k⁴/10368. Transfer roots k=.1,.05,.02,.01 approach these coefficients. The failed isotropic repair with a,N=(1,1),(2,2) has exact scalar C=16/25, D=−12/625 opposite Maxwell C=1, D=0. The anticorrelated example has scalar C=1/4,D=0, Maxwell C=4/25,D=−3/625. These are finite Bloch controls, not simulated physical gravity.

A stronger special case: both scalar normal p and inertia are Y times their Maxwell counterparts. If Y is constant, the differential equations are identical after a constant flux redefinition; all normal Bloch bands therefore coincide, not just their slopes, even if N varies. By electromagnetic duality the two transverse Maxwell polarizations have the same spectrum. A 101-frequency transfer-trace test confirms this; if Y varies then even a leading-cone repair does not in general match the bands.

## Implication for TOE
The previous conditional local ADM closure and shared Hodge metric constrain *microscopic* response. The present theorem demonstrates independent, explicit moment conditions for long-distance universality and another higher-order condition for full-band equality. A fundamental record law must generate suitable joint correlations (and higher spatial ordering) rather than merely postulate shared light speed or adjust a local lapse. The covariant constitutive equations and periodic homogenization are known; the combined covariance criterion, bounded-lapse obstruction, nonflat comparator and exact quartic band split are specific mathematical deductions for this research pass. No natural metric selector, nonlinear constraint closure, observed coupling or physical TOE follows.

Replay: python universality.py; numpy/scipy, exact Fraction arithmetic plus numerical transfer-root and smooth metric tests, no interval certification for floating point portions.
