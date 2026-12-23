# Finite mixed stiffness Coulomb comparator, mixed-defect penalty and canonical relative propagation

## Status and provenance

This pass extends the actual E8 polar-fibre chain complex in the preceding
[compact polar gauge packet](../compact_polar_gauge_20261222/COMPACT_POLAR_GAUGE.md).
The previous hard-lock argument amplified Wilson curvature by 27,360, but
independent Villain lifts did not and isolated monopoles could remain cheap.
Here the relevant distinction is **mixed curvature** versus **mixed monopole
current**. Do not interpret their suppression as equivalent.

Prior exact calculation: the augmented internal fibre Y has N=27,360 vertices,
85,050 edges, 70,875 faces, H1(Y;Z)=0, and a conservative scalar graph gap
lambda_*=0.15. The scripts reconstruct the fibre from actual E8 binary polar
incidence, not a surrogate complete graph. The 4D Euclidean base and the
couplings introduced below are supplied inputs.

## 1. A finite mixed-stiffness theorem (relative monopole constraint)

Let X be a periodic four-dimensional cubic cell complex, after gauge-fixing
the internally flat U(1) connection on Y using the integral simple-connectivity
result. Let a_y be a real external link lift on sheet y, n_y an integer external
plaquette cochain, and b an integer mixed-face cochain (a base 1-cochain for
each oriented fibre edge). The mixed curvature is d_Y a-2pi b. Impose the local
integer constraints d_Y b=0 and d_Y n=d_X b, where signs of the mixed cochain
are chosen consistently. Since H1(Y;Z)=0, each closed b on the fibre is an
integer coboundary. An integer link-lift change therefore sets b=0; the
remaining lift ambiguity is common to all sheets, and n_y=n is shared.
This is **not** a condition of zero mixed curvature: relative link fields
are arbitrary real variables. The remaining local angle gauge transformations
are common to all sheets.

The resulting gauge-fixed action is

    S = beta/2 sum_y ||d_X a_y - 2pi n||²
        + kappa/2 sum_{(y,z)} ||a_y-a_z||² .

Decompose a_y=A+r_y, where A=N^-1 sum_y a_y and sum_y r_y=0. Then

    S = N beta/2 ||d_X A-2pi n||²
        + beta/2 sum_y ||d_X r_y||²
        + kappa/2 sum_{(y,z)} ||r_y-r_z||² .

There is exact factorization into one compact Villain field and gapped
noncompact relative Gaussian fields for every beta,kappa>0. In particular
the diagonal compactness is not lost in taking an orthogonal transform.
The common integer link-lift quotient fixes A modulo 2pi, while the r's
remain real. For a contractible unit-charge Wilson loop C in sheet y,
with incidence vector J and zero-sum fibre insertion b_y=e_y-1/N,

    <W_y(C)> = <W_Villain,N beta(C)> exp[-V_y(C)/2],
    V_y(C) = <J⊗b_y, (beta d_X^*d_X ⊗ I + kappa I⊗L_Y)^-1 J⊗b_y>.

This gives the all-loop bound

    exp[-|C| (L_Y^+)_{yy}/(2 kappa)] <= exp[-V_y(C)/2] <= 1

for simple loops (replace |C| by ||J||² for multiply traversed loops).
It follows from positive-operator ordering on the relative subspace.
The finite mixed stiffness contributes at most a perimeter term. Guth's
rigorous 4D Villain nonconfinement theorem (g²<0.168) therefore applies to
the reduced sheet loop if beta>1/(0.168 N)=0.0002175578, for every finite
kappa>0. The precise claim is a uniform perimeter-type lower bound, not
a calculated real-time photon pole. Source:
https://doi.org/10.1103/PhysRevD.21.2291
The local relative-monopole constraint is supplied; unrestricted Wilson
and independently summed Villain models are *not* proven deconfined by this.

The auxiliary integer constraints are local in product cells, and can be
written as exact Fourier projectors delta_{m,0}=integral exp(i m theta)
dtheta/(2pi), i.e. an auxiliary compact multiplier per mixed cube. Such
a projector defines a positive constrained measure after integration;
it is not a derivation from unmodified Wilson dynamics.

### Actual-fibre quantitative control

The pseudoinverse diagonal was calculated via a zero-sum solve Lx=b_y.
Analytic a posteriori identity:
b_y^T L^+ b_y = 2 b_y^T x - x^T L x + r^T L^+ r,
r=b_y-Lx. The exact final term is bounded by ||r||²/lambda_* (floating
arithmetic in the reported evaluation is not interval-certified).
Five representative vertex classes give:
frame 0.0867071052; cell 0.1240307232; point 0.0082850310;
flag 0.3479000226; triangle center 0.3790456047.
At beta=.001, kappa=1, the compact diagonal coefficient is 27.36.
The direct 4D L=3 Fourier/Sparse solve gives flag-layer elementary loop
relative Gaussian factor 0.5006206872, above the perimeter bound 0.4986753256.
12 parameter controls are recorded in mixed_closed_villain.json.
The residual is not assumed zero. No compact-diagonal Monte Carlo was needed
for the conditional perimeter theorem.

The separate compact-topology report extends this calculation to finite
internal curvature and internal harmonic flux sectors using Kunneth;
the present numerical tests keep the internal connection flat.

## 2. Replacing the hard mixed-cube constraint by a finite penalty

Retain the internally flat and d_Y b=0 constraint but relax d_Y n=d_X b.
After b=0, add a finite penalty eta/2 sum_p ||d_Y n_p||², with independent
integer n_y on each external plaquette. This is a local mixed-monopole cost
in the original product representation. Fix a fibre root and write
n_p=n_{p,root} 1+m_p, m_{p,root}=0. Separate the real relative modes as before.
Integrating them gives a positive effective action on m:

    S_rel(m) = 2pi² sum_{lambda>0} [ beta||m_lambda||²
      - beta² <d_X^*m_lambda,(beta d_X^*d_X+kappa lambda)^-1
           d_X^*m_lambda> ] >= 0 .

The diagonal Villain Gaussian now has fractional shift bar(m). The
integral over A and sum over n_root modulo exact shifts is a positive
Gaussian theta function on the projected integer cochain lattice.
For each shift its value is no greater than the unshifted value:
Poisson summation makes all dual Gaussian weights nonnegative and
the extra cosines are <=1. The cube X has free integral quotient after
dividing exact cochains; the projection of this integer quotient is a
lattice since d has rational entries. Thus the all-volume estimate

    1 <= Z_eta/Z_infty <= [theta(eta/2)^(N-1)]^P,

where P is the number of base plaquettes and theta(a)=sum_Z exp(-a j²).
Proof: drop S_rel>=0, bound each plaquette sum of m by restricting the
fibre gradient energy to any spanning tree. Given m_root=0, independent
integer tree-edge differences parametrize all m, giving theta^(N-1).
Use log theta(a)<=log(1+2e^-a/(1-e^-3a)).
Consequently for every base volume,

    0 <= (log Z_eta-log Z_infty)/P <= (N-1) log theta(eta/2).

By convexity in eta, for any 0<s<eta:

    <sum_p ||d_Y n_p||²>/P <= 2(N-1) log theta((eta-s)/2)/s.

At eta=40, free-energy difference per base face <=1.128e-4 and gradient
defect density <=3.066e-4 (s=2). At eta=60 the bounds are 5.120e-9
and 1.392e-8. The probability of *any* mixed violation in a finite sample
is <=1-exp[-P(N-1) log theta(eta/2)], since the restricted ensemble is
exactly the zero-defect conditional ensemble. For a 16^4 base at eta=60
this is 0.00201136. Choosing eta=O(log(P N/epsilon)) gives controlled
total variation convergence as volume grows. At fixed finite eta this
does NOT yield a volume-uniform no-defect probability or prove a Wilson
perimeter bound. A rare-defect polymer estimate on loop insertions would
be needed. Importantly, finite relative stiffness itself was already exact
in section 1, so only the mixed *integer current prohibition* remains hard.

## 3. Canonical Gauss reduction: transverse and longitudinal massive modes

In continuous time on the 3D base, use electric inverse coefficients
U_x,U_y and spatial plaquette/mixed magnetic coefficients K_x,K_m, all
positive. At internally flat gauge and relative fibre eigenvalue lambda>0,
the temporal field a0 enters the quadratic Lagrangian as

    ||dot a-d a0||²/(2 U_x) + lambda |a0|²/(2 U_y)
        - (K_x||d_1 a||²+K_m lambda||a||²)/2 .

Here d is the spatial gradient Fourier symbol and p²=d* d. The exact
Gauss equation is (p²/U_x+lambda/U_y)a0=d*dot a/U_x.
Eliminate a0: the transverse kinetic coefficient is 1/U_x; the
longitudinal one is lambda/(U_x lambda+U_y p²). Thus there are two
transverse and one longitudinal massive oscillators,

    omega_T²=U_x(K_x p²+K_m lambda),
    omega_L²=K_m(U_x lambda+U_y p²).

Uniform lambda=0 removes the longitudinal degree by the common gauge
constraint, leaving exactly the two Maxwell transverse modes. A common
cone slope for the three massive polarizations requires U_x K_x=U_y K_m.
This does not address equality of matter/photon speed. 1000 random
positive-coupling Fourier symbols tested (Gauss residual 2.6e-14,
relative squared-frequency discrepancy 3.6e-12).

For static charges, the inverse kernel is
(p²/U_x+L_Y/U_y)^-1. For U_x=U_y, along a cubic lattice axis at separation R,
the massive scalar Green kernel at lambda>=lambda_* is bounded above by
exp[-R acosh(1+lambda_*/2)] / sqrt(lambda_*(lambda_*+4)).
This follows by the exact one-dimensional Fourier integral at each
transverse momentum and monotonicity. The massless kernel is bounded
below by exp(-sqrt(2))/(pi² sqrt(12) R), using the transverse square
|p_i|<=1/R and acosh(1+z/2)<=sqrt(z).
For a same-sheet point source the relative/diagonal static contribution
is therefore <=(N-1) R exp[-R acosh(1+lambda_*/2)] /
(sqrt(lambda_*(lambda_*+4)) c), c=exp(-sqrt(2))/(pi² sqrt(12)).
It falls below 1% for every R>=63 even using the conservative gap.
This establishes a precise long-distance dilution bound in the Gaussian
comparator; it is not the interacting compact charge potential.

## Reproduction and caution

Run mixed_closed_villain.py, soft_mixed_defects.py and canonical_relative.py
with Python/NumPy/SciPy; direct JSON outputs supplied. The topology,
lattice gauge constraints, conditional factorization and soft-penalty
inequalities are explicit. The couplings, compact branch restriction,
base space and noncompact canonical approximation are supplied, not
derived. No physical value of alpha or universal gravitational law
is claimed. These results do not solve the unrestricted finite-penalty
Coulomb phase, real-time interacting spectral weight, or TOE.

## 4. New matching condition: the hidden massive channels do not disappear

With normalized eigenvectors u_j(y), a unit local source couples to
g_j=g u_j(y), and to g_0=g/sqrt(N). Completeness gives sum_j |g_j|²=g²,
so all massive channels combined carry exactly N-1 times the squared
coupling of the massless channel. Volume dilution suppresses the single
massless pole, not the total ultraviolet charge strength.
For an equal-speed Gaussian field with relative masses m² lambda_j,

    D_yy(p)=g²/(N p²)+g² sum_{j>0}|u_j(y)|²/(p²+m² lambda_j).

The second term is bounded by g²(L_Y^+)_{yy}/m² and tends to that finite
contact coefficient as p→0. Hence a sufficient 1% photon matching
criterion is p/m <= sqrt(.01/(N (L_Y^+)_{yy})).
For a flag site this requires p/m <= 0.001025, for a point site 0.00664.
Thus simply increasing internal mode count creates a more demanding
low-energy matching window. This is a Gaussian propagator comparison only.
If every one of N charged Dirac species survives light, the sum of
diagonal squared charges is N(g²/N)=g². The one-loop inverse coupling
shift is N_f ln(Lambda/mu)/(6pi²), so the relative shift compared with
the supplied initial N/g² is g² N_f ln(Lambda/mu)/(6pi² N).
Suppressing the *tree* diagonal coupling by N does not suppress all loops
if N_f grows as N. These exact completeness identities and textbook
one-loop comparator clarify why internal fibre multiplicities alone
do not predict alpha. See charge_matching.py and JSON.
