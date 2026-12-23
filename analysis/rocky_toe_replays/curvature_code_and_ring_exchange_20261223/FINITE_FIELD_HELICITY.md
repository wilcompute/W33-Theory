# Ternary curvature complex on actual 15-site binary-torus refinements

## 1. An arithmetic selection rule becomes a stabilizer-code invariant

Continuation of the previous packet's primitive integral filter, not a
claim that finite-field momentum is physical momentum. For symmetric
monomials of degree s in three variables let A_s be the infinitesimal
action of the cross-product matrix p×. Define

  K_s = A_s product_{j=1}^{s-1}(A_s²+j² P I) / [(2s-1)!/2^{s-1}],
  P = p·p.

This is the previously derived primitive integer polynomial. Let G_s
be the map (u,v) -> (p·x)u+(x·x)v, where u has degree s−1, v degree
s−2. The convention is the symmetric polynomial quotient, not a
factorial-normalized orthonormal tensor basis. The exact polynomial
identity K_s G_s=0 is verified for s=1..4. Consequently on the
periodic lattice these are a genuine ternary CSS pair: choose
X rows of K_s and Z columns of G_s transposed. Their commutation is
exact modulo 3. The encoded dimension k is n−rank K_s−rank G_s.
This is a new candidate code construction; distance scaling, gates and
energetics have NOT been established.

The actual binary torus has period vectors from the map
(x,y,z)->x+2y+4z mod15. An m-fold refinement has translation group
Z_(15m) × Z_m × Z_m and elementary positive directions
(1,0,0),(2,1,0),(4,0,1) in this basis. In an odd cover use
p_i=T_i^(1/2)−T_i^(−1/2), where halving a translation is exact modulo
the odd periods. This is the centered staggered symbol from the
previous packet; input/output tensor components occupy half-cell
offsets according to index parity (K odd pseudo parity), so in
un-staggered component coordinates its stencil is finite range.
The computational reindexing by half translations is not a claim of
long physical elementary hops. Gauge columns from p·x use compatible
degree-(s−1) component staggering; metric columns shift by integral
offsets.

Over C, nonzero modes have rank2, gauge rank dim Sym^s−2.
At zero, K=0 and the constant trace gauge remains, leaving 2s+1
homogeneous labels. Over F3 the volume is divisible by 3, so naive
Fourier diagonalization misses nilpotent directions.

## 2. Full exact finite computation

Direct bit-plane GF(3) elimination, with no floating singular-value
threshold, produced the following ranks on the entire native covers.

| spin | sites | K rank | G rank | CSS k |
|---|---:|---:|---:|---:|
|1|15|28|14|3|
|1|405|808|404|3|
|2|15|24|57|9|
|2|405|790|1610|30|
|3|15|24|115|11|
|3|405|729|3213|108|
|4|15|24|188|13|
|4|405|720|5220|135|

In particular the spin-one expression retains precisely the three
ordinary harmonic labels, while higher spin admits extra logical
coordinates. These are not additional physical propagating helicities.

## 3. The singular character and the Pascal/Frobenius hierarchy

For m=3^a the group algebra over the algebraic closure decomposes
into five character components, each dimension 3m³. At the four
nontrivial fifth-root characters, p_3=−p_1 and
p_2=(z+z^-1)p_1 (reindexing the half character); P is nonzero:
if u=z+z^-1, then u²+u−1=0, so 2+u²=−u !=0.
K has rank two and G complementary rank on each reduced character,
and invertible minors lift across nilpotent jets. Thus there is no
middle homology on those components.

At the trivial character, the exact local algebra is
F3[a,b,c]/(a^(3m),b^m,c^m), with p=(a,b−a,c+a).
Indeed p1 is an invertible formal coordinate at identity, and
Frobenius gives p2^m=2p1^m and p3^m=p1^m: the extra y,z group
factors disappear after raising to m while x^(3m)=1.
The linear Jacobian of these three coordinates has determinant 1.
Both the chart and the dimensions are exact.

The independent primary-block replay reproduces the full k at m=1,3
and extends the exact rank calculation to m=9 (equivalent to a
10,935-site full torus). Results:

| spin | m=1 | m=3 | m=9 |
|---|---:|---:|---:|
|1|3|3|3|
|2|9|30|30|
|3|11|108|398|
|4|13|135|252|

At m=1 all higher-spin K symbols vanish on the primary factor because
their derivative degree is >=3 and t³=0. After quotienting the trace
gauge, the remaining p-linear gauge has rank 2(2s−1), since the
p-direction along the one-dimensional jet is nonzero and multiplication
by that linear form is injective modulo the quadratic metric on each
residue fiber (the metric is irreducible). Hence for every s>=2,
k = 3(2s+1)−2(2s−1)=2s+5. This differs from the complex-field
homogeneous answer 2s+1 by exactly four. The values at m=3 and 9
are calculations, not an assertion of the limiting scaling.

## 4. Nonzero arithmetic null characters also create logical information

If gcd(m,3)=1 the reduced characters have x of order dividing 5m,
and y,z of order dividing m. Each has a length-three nilpotent jet
x=x_0(1+t). Writing (e1,e2,e3)=(i,2i+5j,4i+5k) in powers of a
primitive (5m)-th root, the norm P vanishes on the reduced character
exactly when sum_i(z_i+z_i^-1)=0 (the −6 constant is zero in F3).
We counted this in exact finite-field polynomial arithmetic.

At a nonzero null p, the gauge remains split of rank n−2. The
previous filter rank theorem implies no defect for spins1,2,4, but
spin3 has rank one. To calculate the nilpotent contribution evaluate
p=(1,1,1+t^v), v=1,2,3 in F3[t]/t³. The rank of spin3 K on the
length-three block is 6−v, independently checked by exact elimination;
other spins have rank6. The same rank applies to every nonzero null
character over an algebraic closure: over the local ring an isotropic
Witt basis can be chosen with one unit pairing with p; an orthogonal
transvection eliminates the remaining transverse coordinate and a
hyperbolic rescaling normalizes the unit light-cone component. The
result is fixed by P. Reparameterizing t matches any nonzero leading
coefficient (for v=2 use a square root in the algebraic closure).
For v=3 P is identically zero in the truncated ring. Extension of
the base field does not change matrix rank. These statements use odd
characteristic and the polynomial covariance of K under orthogonal
coordinate changes.

The product rule expansion of x_0(1+t) determines coefficients of
P to order two, so each nonzero null character contributes v
extra logical coordinates. The zero character contributes 11 at
spin3 as in section 3.

| m | nonzero null reduced characters | v=1 | v=2 | v=3 | spin3 k |
|---|---:|---:|---:|---:|---:|
|1|0|0|0|0|11|
|5|16|12|0|4|35|
|7|24|18|0|6|47|
|13|96|84|0|12|131|
|17|64|48|0|16|107|
|19|72|54|0|18|119|

This is an exact arithmetic dependence on the geometry and on the
characteristic. It is tempting to connect it to Pascal modular
fractals, since the nilpotent tower is governed by Frobenius and
binomial truncation, but there is no physical mass or spin selection
claim. Need logical operator supports and dynamical realization.

Replay: python finite_ternary_helicity.py 1 3; python primary_helicity.py;
python null_character_census.py; python null_jet_filter.py.
Prior established conformal prepotentials reference:
Henneaux, Hörtner, Leonard, https://arxiv.org/abs/1511.07389 .
For translation-invariant stabilizer module perspective see
Haah, https://arxiv.org/abs/1204.1063 .

## 5. Error-correction certificate

For all eight full-cover CSS codes (s=1..4, m=1,3), the syndrome
columns in each polarization are nonzero and pairwise distinct up
to nonzero ternary scalar. This exact bit-packed test certifies
d_X,d_Z>=3, including the 4,050-qutrit 108-logical-coordinate spin3
code and the 6,075-qutrit 135-logical-coordinate spin4 code.
No claim of exact distance or asymptotic distance scaling is made.
Run python certify_small_errors.py. Syndromes suffice to detect
every error of support at most two, hence correct any single physical
Pauli error with perfect syndrome measurements.
