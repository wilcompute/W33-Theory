# From actual pointer exchanges to a curvature test

28 December 2026. Starting point 79adc03ac. Parallel 38eb25059 incorporated
the earlier flex-grid correction and explored selection by record growth.
Here a round is counted by the 21 underlying events. Heat time is a
walk-length parameter. No arrow of time follows from the heat trace.

**Main result.** The native schedule produces two distinct diffusion
spectra and an operational estimator of volume. In a four-dimensional
extension a reversible use of that volume recovers two independent scalar
heat-kernel curvature responses. A strict inequality forbids turning the
whole specified family of positive loop actions into Einstein gravity
at finite spacing merely by weighting the lengths. A bond change passes
the two tests after fitting. See [derivation](LOOPS.md) and
[horizons and gauge geometry](HORIZON.md).

Run `python -B verify.py --full` with NumPy, SciPy and SymPy. Default
skips the long exact rational, independent Bloch and finite matrix checks.
Run individual files for their printed outputs. Numerical reference values
are not bitwise portable. The scripts use the fixed fractions and ordering
in the notes. No data files outside this folder are needed.

## A. Actual exchanges

Use the [native local links](../native_exchange_eligibility_20261223/NATIVE_EXCHANGE_ELIGIBILITY.md)
on Z7, with ports (1,3,2,6,4,5). Each vertex reads this order cyclically,
reversed on the chosen mask. Two mutually pointing vertices exchange
and both advance. [The previous DAG criterion](../dynamic_modular_eligibility_20261223/DYNAMIC_MODULAR_ELIGIBILITY.md)
justifies testing a full round with each edge exactly once. The scalar
probe rule is an extra choice. At a meeting update both values by taking
fraction r of the other and 1-r of the original value, 0<r<1.
Lift offsets 1,3,2 to the three consecutive unit directions of a triangular
cover, and use negatives for opposite ports. For every edge in a round
update all its translates. Constant fields and their total sum are preserved.

For an affine scalar of slope k, solve for the seven periodic correctors
at the beginning of a round. In matrix notation the one-round map on
them is b -> A b + B. Solve (I-A+11^T/7)b=B to fix zero mean.
For oriented edge i to j the instantaneous pair difference is k.h_e,
where h_e=d_e+b_j-b_i uses the corrector *at the event*. Average in the
two endpoints changes their squared norm by -2r(1-r) times the squared
difference. Apply this identity to the slow Bloch eigenvector
1+i k.b+O(k^2), including the edge phase. Its first-order eigenvalue
shift is zero because every event preserves the first-order sum.
Comparing norms before and after the round gives

    lambda(k) = 1 - k^T D k + O(|k|^3),
    D = r(1-r)/7 sum_e h_e h_e^T.

Connectedness and a nonzero stay probability give a simple stationary
eigenvalue. The branch may have odd imaginary terms at higher orders.

### Why the choice of initial cut drops out

The total increment of each vertex is zero at a fixed corrector. Record
the two corrector values just before every edge and the pair update after.
At each star the after-value equals the before-value at the cyclically
next edge, including the wrap. This collection of local equations contains
no cut. An alternative live cut simply assigns each vertex its recorded
value before its first edge. Topological ordering reproduces all recorded
values. A constant re-centering changes no difference. This works even
between disconnected components of the pointer dynamics. census.py finds
only 40 of 420 and 50 of 196 cuts reachable from the first representatives
yet identical tensors within each set. Complementing every orientation
reverses the round up to a cut, taking the adjoint in Bloch space and
preserving D. Translations and triangular rotations give the two mask
orbits checked separately by visitors.py.

At r=1/2, the example face {0,1,3} gives (3711/4742) I.
The missing triangle {0,1,2} gives

    [[507/434, -1041 sqrt(3)/8680],
     [-1041 sqrt(3)/8680, 2721/4340]].

algebra.py solves both exactly at symbolic r. visitors.py independently
builds precedence graphs and differentiates a Bloch band by finite
differences for every three-reversal mask at three r values. The same
spectra were obtained on Windows. A round, a scalar field and a cover
are physical modeling decisions. Counts alone do not specify transport.

## B. The return observable

For frozen D, the diagonal return of this lazy periodic walk behaves as
cell area divided by (4 pi n) sqrt(det D) per physical lattice site in
two dimensions. The triangular area is sqrt(3)/2. cells.py computes the
full Bloch trace per site on a 112-square torus. At n=64 the ratios to
this estimate are 0.99810 and 0.99699. This is an independent check
using actual exchanges, not a fit of a Gaussian to a single return.
An infinite cover or a scale below the mixing time is required.

To pass to variable rates we propose a new feedback rule. Estimate a
capacity mu at each site from its return after many short-range steps,
before it samples substantial variation. Use symmetric bonds with
conductance divided by the source capacity for the continuous-time
jump rate. Then mu satisfies detailed balance. At leading order in
a smooth patch mu is proportional to (det D)^(-1/2) in coordinate
cells of equal volume. This follows from the frozen return integral.
For local generator mu^-1 partial_i(mu D^ij partial_j), this makes the
operator the scalar Laplace-Beltrami operator of g=D^-1. Reversible
rates alone would allow arbitrary mu. The original pair map is doubly
stochastic and does not itself implement this feedback.

The inhomogeneous test in returns.py first runs the variable walk with
uniform measure and measures its actual diagonal. For a 12 percent
log modulation at heat time 4, the fitted capacity exponent over the
three longitudinal sizes is 0.994 to 1.034. Error is nonmonotone. The
frozen analytic test approaches one as time grows. Neither gives an
exact finite-scale closure theorem.

## C. Where the model changes

Rotations of the anisotropic tensor span the two traceless perturbations.
Their mean has half-trace about .89758, exceeding the face value .78258.
Independent coarse generators mixed with positive fractions therefore
span a neighborhood of a scalar transverse tensor in their convex hull.
This is a possible coarse interpolation. It is not a proof that adjoining
different live masks preserves the microscopic schedule. We introduce
two more coordinates, a reversible nearest-neighbor regularization,
and a Gaussian scalar determinant. The lattice ultraviolet numbers
belong to this extension, not to the seven-site graph. The [prior
oscillator calculation](../tetrahedral_charge_shared_matter_20261223/compact.md)
used a different spectral function. A cosmological term, higher curvature,
matter universality and causal dynamics have not been derived.

The [previous 27-state construction](../e6_quantum_wave_20261228/README.md)
also suggested a six-dimensional trace lock. volume.py disproves its
identification with a volume lock. Exact positive populations with zero
phase mean give trace 6 and determinant .96 for H=diag(.2,-.2,0,0,0,0).
For H=diag(.1,.1,.1,.1,-.2,-.2) the projected four-determinant is
1.4641. Hence even a projected linear dilation survives. A constraint
on det g would require additional dynamics, and fixed volume would
still leave the cosmological integration constant to explain.
