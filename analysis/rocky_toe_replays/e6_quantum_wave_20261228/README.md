# An E6 quantum metric that carries an exact gravitational plane wave

28 December 2026. Baseline cd5a4688, parallel empty reservation fb6e199b9.
This is a local classical realization and a conditional variational result.
The state, the clock subtraction, the four-plane and the action are separate
inputs. Nothing here quantizes gravity or fixes Newton's constant.

Run each of gravity.py, rank.py, probes.py, clock.py and exceptional.py with
Python, NumPy, SymPy and SciPy. Each prints the corresponding JSON. Assertions
are part of the calculation, so leave Python optimization disabled.
See [other fronts](EXCEPTIONAL.md) for the clock, hierarchy, Hesse and E7 tests.

## 1. A concrete substitute for arbitrary embedding oscillators

The [December 9 comparator](../../2026-12-09_toe_free_embedding/README.md)
uses ten circles and an indefinite ambient metric. Here the carrier is a single
normalized complex 27-vector. The [December 23 analysis](../tetrahedral_charge_shared_matter_20261223/grav.md)
of bent frames warns against eliminating physical derivatives by alignment.
The derivative term below is kept even where it can be removed from the line
element. The [earlier family curvature](../elliptic_jet_curvature_20261228/README.md)
is intrinsic to a complex curve. No identification of its scalar K with
spacetime curvature is used.

Take three equilateral vectors a_i of length sqrt(3) in a plane, at angles
0, 120, 240 degrees. Use all cyclic block placements of (a_i,-a_j,0)
in six dimensions. These are the weights in the three bifundamental blocks
of the trinification 27, up to scale. Under the uniform average the first and
third moments vanish, the second is I, and the fourth polynomial is
9 |x|^4 / 4. The code checks the full polynomials exactly. The 27 weights
are a spherical four-design after normalizing their radius.

Project to ANY orthonormal d-plane, obtaining k_i. For a symmetric T let
L_i(T)=(k_i^T T k_i - tr T)/27. The sum and first moment vanish. Contracting
the fourth tensor gives

    sum_i L_i(T) k_i k_i^T = (3/2) T - (1/4) tr(T) I.

The eigenvalues on traceless and trace parts are 3/2 and (6-d)/4.
Thus all ten four-dimensional metric directions are present, all fifteen
five-dimensional ones too, and in six dimensions the trace is missing.
This does not select four dimensions. For d=4 put

    B_i(H) = L_i((2 H + tr(H) I)/3),     p_i=1/27+B_i(H).

The normalized state has components sqrt(p_i) exp(i k_i.x).
The real Fubini-Study metric is the covariance of k plus the classical
Fisher term divided by four. At this lift the phase mean vanishes, the
Berry connection is zero, and the metric after a clock choice is

    g = I + H + sum_i dp_i dp_i/(4 p_i) - 2 dt dt.                 (1)

The sign change is postulated. Unmodified pure-state distance is positive
semidefinite. In particular a vanishing Berry curvature is compatible with
nonzero gravitational tidal curvature in this construction.

## 2. Exact strong-field test

Order coordinates (z,t,x,y), let u=(z-t)/sqrt(2), v=-(z+t)/sqrt(2).
In the last two axes take the transverse block of H to be a constant
rotation of diag(-sin^2(w u),sinh^2(w u)), zero elsewhere. Write s=w u.
For the first two triangle blocks as projection, 3 <= |k|^2 <= 6.
On |s|<=1/2 we have 27p >= 1-2 sin^2(s)-tr(H)/3 > 0. Thus all
square roots and derivatives are regular on this patch.

In the rotated transverse coordinates the exact result is

    ds^2 = -2 du dv + F(u) du^2 + cos^2(s) dx^2 + cosh^2(s) dy^2,
    F = sum_i (p_i')^2/(4 p_i).

The new coordinate V=v-integral(F/2 du) removes F locally. For general
Rosen factors a,b the only possible Ricci component is
R_uu=-(a''/a+b''/b). Here it vanishes while the two transverse mixed
tidal components are +w^2 and -w^2. This is a known vacuum plane wave.
The result here is its explicit quantum-state lift, including the extra
Fisher term. gravity.py directly projects the complex derivatives at 453
points and computes Ricci symbolically with F arbitrary at w=1. The
coordinate shifts in the JSON are gauge dependent, not observed delays.
More generally any positive transverse Rosen matrix close enough to I
has this same local lift, including variable polarization. Vacuum remains
a separate differential condition on that matrix.

## 3. A missing equation and its recovery

Let E be the symmetric variational derivative of any intrinsic metric action
including matter, with the volume element removed. Assume matter is on shell,
covariant divergence of E vanishes, and variations are compactly supported.
Vary the populations under normalization, allowing the phase mean to vary
away from its zero background value. The squared mean has zero first
variation there. Integration by parts on the Fisher term leaves

    delta S = integral sqrt(|g|) sum_i delta p_i E^{ab} M_i,ab
    M_i,ab = k_ia k_ib - (nabla_a nabla_b sqrt(p_i))/sqrt(p_i).

This uses conservation, not a slow-variation approximation. Whenever the
27 rows (1, M_i) have rank 11, stationarity forces E=0. For an Einstein
action these are all ten sourced Einstein equations. For another action
they are its metric equations instead. The Einstein symbol check finds
2 null modes after gauge and 0 for non-null momenta. It does not count
all possible state modes or establish a ghost-free microscopic theory.

For the wave, du is parallel and M_i=k_i k_i^T+q_i D D^T, D=du,
q_i=-sqrt(p_i)''/sqrt(p_i). Restricting variations to the ten B(H)
directions gives a rank-one update with determinant

    1 + sum_i B_i(D D^T) q_i.

At w=2 this determinant crosses zero inside the positive patch. rank.py
solves for the first bracketed root in [0,.5] in phase s and tests the
full augmented matrix there. Values are numerical, with rounded entries.

| angle | root phase | smallest singular value of (1,M) |
|---|---:|---:|
| 0 | .397604 | .3924 |
| .21 | .401532 | .3767 |
| pi/4 | .403421 | .3192 |

If the mean k is locked, the spare projection of q outside span(1,k,kk)
is below 1e-10 at these roots. Unlocking it gives a projection norm above
2.8 outside span(1,kk). Thus retaining a zero mean on the solution while
allowing variations away from zero matters. An isolated singularity alone
does not imply a smooth extra solution. Full rank everywhere has not been
proved. This diagnostic also explains why removing F before varying the
action can give an incorrect answer.

## 4. What could supply the action and common cone?

For a minimally coupled real scalar on a smooth Euclidean four-geometry,
the scalar Laplace heat kernel starts with (4 pi s)^(-2)(1+s R/6+...).
The product of two unit spheres has R=4. A direct spectral sum gives
.666716 for the linear coefficient at s=.0002, approaching 2/3.
With a proper-time cutoff 1/Lambda^2 the Euclidean half log determinant
then contains -Lambda^2 integral sqrt(g) R/(192 pi^2) per real scalar.
This is a regulator-dependent induced Einstein term. It assumes the
Laplacian and a continuation prescription, also generates vacuum energy
and higher curvature terms, and leaves the bare counterterms free.

A matter test can fail even before considering loops. At uniform p let
each probe see rho=r |psi><psi|+(1-r)I/27. Its symmetric-logarithmic-
derivative Fisher metric divided by four is c I on the phase orbit,
c=27 r^2/(2+25 r), directly verified by diagonalization in probes.py.
With the fixed subtraction in (1), coordinate null speed is sqrt((2-c)/c).
For r=1 and .75 these speeds are 1 and 1.31625. This rules out universality
for that probe-dependent prescription. If all species use the same metric,
this problem is absent by assumption. Reflecting along the normalized
clock covector instead gives a common cone for conformally related metrics,
but the wave calculation must then be redone. This is a model test, not
a measured violation of the equivalence principle.

## Reading

- [Embedding gravity and extra solutions](https://arxiv.org/abs/1402.1121)
- [Clock field and Riemannian gravity](https://arxiv.org/abs/1303.1409)
- [General polarization in Rosen waves](https://arxiv.org/abs/1004.2734)
- [Induced gravity review](https://arxiv.org/abs/gr-qc/0204062)
- [The 27-point code](https://errorcorrectionzoo.org/c/hessian_polyhedron)
