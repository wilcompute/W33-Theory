# What a flat refinement changes in scalar matter response

## Scope and reconciliation

Prior Life 0.133 demonstrated indefinitely many forward bistellar
exchanges preserving the actual flat Csaszar×circle metric and volume;
parallel fa32c7a supplied the mesh and scheduler. Prior searches
included "Pachner scalar finite element Schur complement", "stellar
refinement scalar action", "cylindrical consistency scalar matter",
"finite element mass matrix refinement", "Regge scalar static refinement
frequency", and "record spectral time volume". The repo already has
w33_surface_refinement_limit.py with Galerkin stiffness/mass
prolongation, 2026-12-03_local_mesh_dynamical_tent.md and
2026-12-03_five_gravity_spectral_tests.md with stationary scalar/Regge
tests. We do not claim the general finite-element theory as new.
See Dittrich, *From the discrete to the continuous: towards a
cylindrically consistent dynamics*, https://doi.org/10.1088/1367-2630/14/12/123004,
and standard static condensation documentation
https://docs.mfem.org/html/classmfem_1_1StaticCondensation.html.
The new calculations are a simple exact dynamic bubble formula, a
flat flip scalar-matter sign census, and a refinement-depth-uniform
observable spectral bound on the actual seed.

## 1. Exact 1→4 scalar dynamic Schur response

For a tetrahedron with volume V in a supplied positive metric, let
lambda_i be its four affine barycentric functions and g_i their
gradients. Insert a strictly interior point with barycentric
coordinates b_i. The new nodal space equals the old affine functions
plus one hat/bubble function chi, zero on all four exterior faces.
In this basis, the new stiffness and consistent mass have blocks

    K' = diag(K0,k),                   k=V sum_i |g_i|²/b_i
    M' = [[M0,m],[m^T,m_b]],            m_i=V(1+b_i)/20, m_b=V/10.

The cross stiffness vanishes: affine gradient constant, integral of
grad chi a boundary term zero. The old blocks are exactly preserved by
affine interpolation, and the mass entries follow from the simplex
P1 consistent mass formula. Thus *static* condensation is exactly
refinement invariant, even for an off-center insertion.
At imaginary frequency nu, the exact eliminated boundary response is

    S(nu)=K0+nu² M0 - nu⁴ m m^T/(k+nu² m_b).

For real frequency with z=omega², replace K+nu²M by K-zM:
correction -z² m m^T/(k-z m_b), with supplied finite-element pole.
There is a new frequency-dependent retarded response even though the
geometry is unchanged. One could keep chi as an auxiliary or exactly
eliminate it; latter is nonlocal in time, so ordinary two-term
coarse action cannot reproduce all frequencies. Constraining the
new degree of freedom to affine interpolation instead makes it a
pure representation refinement, not creation of an independently
physical oscillator.

All 126 tetrahedra of the actual seed times 24 barycentric
permutations (.1,.2,.3,.4) =3024 tests match the formula, max static
residual 6.22e-15 and dynamic residual 7.78e-16. The theorem uses exact
finite-element formulas; these are numerical checks on the actual mesh.

## 2. Static matter does not universally select forward geometric flips

For a genuine convex flat bipyramid with common face vertices
(0,0,0),(1,0,0),(0,1,0), apices (1/3,1/3,h),(1/3,1/3,-k),
h,k positive, the difference of scalar stiffness for the two
triangulations annihilates the four-dimensional affine subspace.
It therefore has rank at most one on all five nodal variables.
The affine-affine mass difference is zero, but mass cross terms can
differ; therefore the mass difference has rank at most two.

Exact symbolic calculation of the top-apex stiffness change yields

    k (12 h k - 1) / [6 h (h+k)].

Both signs occur while the physical geometry and volume are fixed.
At h=1/3, k=1/4, the ENTIRE stiffness difference is zero, while
the mass difference still has rank two: top-apex mass changes by
1/240. Thus even a flip that is invisible to all *static* scalar nodal
boundary tests can be detected by dynamical matter in this supplied
discretization.

Actual 3-torus census: use old seed lifts and the exact feasible seed
barycentric ordering from prior gravity.md (draw a strict ordering
satisfying each negative-coordinate inequality). For each of 504
marked choices compute all three individual 2→3 bipyramid changes:
1512 valid flat flips, 1336 positive and 176 negative rank-one
stiffness differences; all 1512 mass differences have rank two.
Max volume difference 2.78e-17, affine restriction residual 2.86e-15.
This tests a supplied finite-element matter comparison, not a proof
that the physical vacuum chooses a particular triangulation; in a
perfectly coarse-grained action the fine variables must be matched.

## 3. Bounded operational response, even as tick count grows indefinitely

If many new interior nodes are added, old affine coarse fields still
embed exactly. Let P be the prolongation, and E span nodal interior
variations (zero on every original face). Then

    P^T K' P=K0, P^T M' P=M0, P^T K' E=0.
    B=P^T M' E, K_I=E^T K' E, M_I=E^T M' E.
    S(nu)=K0+nu² M0 - nu⁴ B(K_I+nu² M_I)^-1 B^T.

Diagonalize interior modes K_I u_j=lambda_j M_I u_j with M_I norm
one; correction is a positive matrix Stieltjes response. The matrix
mass Gram inequality B M_I^-1 B^T <= M0 bounds the total spectral
weight of hidden modes, independent of their number. On each actual
seed tetrahedron the physical vertical slab width is one, so any
interior test field vanishing at its boundary obeys the one-dimensional
Dirichlet Poincare bound (extend by zero) K_I >= pi² M_I. Therefore
for all refinement levels and all coarse boundary sources,

    0 <= K0+nu² M0-S(nu) <= [nu⁴/(pi²+nu²)] M0.

This bound is uniform in refinement depth, no shape regularity or
continuum convergence assumption is needed for the bound. Variational
minimization makes the response correction monotonic in the positive
semidefinite order under nested bubble spaces, and the uniform bound
ensures convergence of each coarse quadratic response for fixed nu.
It does *not* prove convergence to the exact continuum solution (the
nested star mesh is not guaranteed shape regular).

Actual seed, one and two uniform layers:
- physical volume fixed at 18.1865334795.
- 21,147,651 nodal variables; 126 and 630 new interior modes.
- first nonzero scalar generalized eigenvalue 5.7261111357,
  5.6617212922, 5.6491347982.
- at nu=1 constant-source response correction 0.0443155190 and
  0.0521614652, both below the depth-uniform bound
  V/(pi²+1)≈1.673.
- underlying total constant-source spectral weight 11.36658 and
  13.98964, bounded by volume 18.18653 at every depth.
- lowest interior eigenvalue remains well above the general lower
  bound: 240, 222.586657.

The finite matter dynamics can see distinctions invisible to static
metric, static stiffness or abstract exchange count, but finite-frequency
response cannot grow without bound with raw refinement count. This is
an operational criterion/obstruction for a clock based on physical
response rather than bookkeeping: whether newly introduced modes are
independent physical degrees of freedom or redundant refinements
depends on the specified embedding and dynamical action.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python refinement.py.
SymPy for the exact bipyramid, NumPy/SciPy for actual mesh controls;
no physical gravity, quantized matter birth, measured speed or
experimentally validated TOE claimed.

## 4. A direct sense in which eliminating information creates memory in time

For one bubble, write the interior coordinate as u and prescribed
boundary amplitude as q(t). Its exact real-time equation is
m_b u''+k u=-m^T q''. With u(0)=u'(0)=0 and Omega=sqrt(k/m_b),

    u(t)= -(1/(m_b Omega)) integral_0^t sin(Omega(t-s)) m^T q''(s) ds.

The boundary equation includes m u'', hence retaining only boundary
information turns an ordinary local coupled oscillator into a history
kernel. For q(t)=a(1-cos(w t)), its analytic solution is

    u(t)= -(m^T a/m_b) w²/(Omega²-w²) [cos(wt)-cos(Omega t)].

Four actual seed-element driven controls compare this formula with
independent ODE integration. The extra homogeneous bubble solution
is a physically distinct hidden initial memory when the retained mode
is not fixed. This provides a precise model of time-nonlocal response
from elimination, not a proof that time itself is literally memory
or that a triangulation tick creates this oscillator physically.
