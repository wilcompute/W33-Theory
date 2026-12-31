# Hypercharge alignment from virtual exchange and a finite-gap gauge response

## Scope and parallel reconciliation

The previous pass established an operational quantum-coherence
criterion distinguishing the short tetrahedron among 103 E6
candidate laws, but also established a sharp negative:
hypercharge is not stationary under the leading anisotropic
single-phase-decoherence cost. This pass takes a different physical
route: use the actual three color/weak-inert matter directions for
scalar symmetry breaking and compute both virtual exchange and
gauge fluctuation energy. We do not change the supplied E6 weight
dictionary or insert a charge selector by hand.

Latest parallel: 2458d2e6898 (Pass 13167, atom-supporting laws,
interference repair and family-count RG estimate) finds three
candidate laws under selected life criteria, and does not
distinguish random fitness content without those criteria. Our
mechanism instead uses the actual short exchange activity and
gauge mass fluctuations. The result is complementary to Life 0.140
(10da6748a74) and the corrected 13166 quartic spectral result.
No claim that our scalar fields implement the parallel biological
fitness model. Classical E6 singlet-breaking patterns are known:
see [hep-th/9205029](https://arxiv.org/abs/hep-th/9205029) and
[1310.4422](https://arxiv.org/abs/1310.4422) for the 27's singlet
directions and usual SO10/SU5 limitations. Gauge vacuum alignment
itself is an established idea, e.g.
[Vacuum alignment with(out) elementary scalars](https://arxiv.org/abs/1608.07442).
Our additional result is the exact finite-gap spectral inequality
for the actual primitive exchange-selected singlets and an explicit
conditional rank-two window.

## 1. Actual singlet arithmetic distinguishes primitive alignments

Independently reconstruct the ten pentagram E6 roots and the
actual 27 minuscule weights using the previous repo dictionary.
Inside the selected short tetrahedron (vertices 0,1,2,3), there
are twelve distinct unoriented three-edge Hamiltonian paths.
All twelve give the standard color/weak root subsystem A2+A1.
Each has exactly three matter weights fixed by every path root.

For each path and its three singlets, count actual primitive
root exchanges that move them:

| singlet | short primitive activity | long primitive activity |
|---|---:|---:|
| high | 3 | 2 |
| low 1 | 2 | 2 |
| low 2 | 2 | 2 |

This is exact for all twelve paths. There is one root in the
short closure connecting the two low states that is **absent**
from the primitive six short mirrors; the primitive third
SU3 edges connect high to each low. The remaining omitted short
direction gives equal activity on all singlets. Completing the
primitive interaction into an equally weighted full root orbit
adds the missing root and erases the distinction. Thus the
mechanism depends on primitive anisotropy, not mere presence
of the short subgroup.

Choosing two distinct neutral singlets defines a unique
Cartan hypercharge line by actual weight annihilation.
All 36 coordinate pairs (three per path) have the familiar
27-state charge histogram, tr Y²=5 and the common embedding
normalization. However, exactly 24 (high plus either low)
are also blind to the respective extra primitive short mirror:
the two hypercharge choices previously identified from each path.
The twelve low-low choices are blind instead to the generated
nonprimitive root, not an extra primitive mirror. We therefore
distinguish primitive implementations of ordinary-equivalent
hypercharge embeddings; we are *not* claiming the third pair
gives a different empirical Standard Model family.

Two more exact structural constraints:
- the actual projected singlet weight Gram matrix is
  G=I_3+J_3/3, diagonal 4/3, off-diagonal 1/3, in all paths;
- all 108 singlet-pair weight sums (nine per path, including
  repetitions) lack a partner weight in the exceptional cubic.
  Hence the cubic gradient vanishes identically on this
  singlet subspace. The E6 cubic alone cannot select a
  nonzero singlet alignment or rank-two condensate here.

One nonzero coordinate singlet VEV leaves 40 roots and five
Cartans (SO10); two distinct VEVs leave 20 roots and four
Cartans (SU5); three leave eight roots and three Cartans (A2+A1).
These are full E6 connected Lie stabilizers. Hence singlet
VEVs alone do not break full E6 directly to the Standard Model.
In the following the short three-edge path and suppressed
other gauge modes are physical inputs.

## 2. Primitive virtual energy favors high+low, independently of long gates

Use the same root-address auxiliary energy mechanism as the
preceding law-selection pass. On each path-inert singlet weight,
virtual roots outside the active path produce an auxiliary
star Hamiltonian. With n_s active short-address channels
of amplitude h_s and gap Delta_s and two long channels of
amplitude h_l and gap Delta_l, its unique lower energy E<=0
obeys

    E = -n_s h_s²/(Delta_s−E) - 2 h_l²/(Delta_l−E).

For positive gaps and h_s>0, implicit differentiation gives
strictly decreasing E as n_s increases. Thus the high singlet
is preferred for any long-gate suppression and any positive
gap in this comparator. If the missing low-low root is
included with equal strength and equal gap, the high preference
vanishes. With a smaller virtual strength it persists
(and equal short/missing gaps make the inequality immediate).

A rank-two pair of independent scalar order parameters in this
three-space is represented by its orthogonal projection P
with trace two, using unit norm for each column. This is a
bosonic Higgs frame, not a fermion occupation claimed to be a
VEV. The additive virtual energy is minimized on planes that
contain high and any one direction in the low two-space.
An arbitrary coherent superposition of both lows would break
all three residual Cartan charges, so the virtual energy does
not yet select a surviving U1. We now compute gauge response.

## 3. Exact finite-gap vacuum alignment, not a projected-limit argument

Represent the residual singlet gauge directions by the
third SU3 and a common U1. Its nine Hermitian generators are
the eight usual trace-orthonormal SU3 matrices and a common
generator sqrt(2/3) I. Their three diagonal weight vectors
reproduce exactly the actual Gram I+J/3. On any rank-r singlet
Higgs projection P their dimensionless mass matrix is

    M_ab(P)=Re Tr(P {T_a,T_b}/2).

Give the six off-diagonal generators an equal strictly
positive baseline squared gap m, leaving the three Cartans
without such a gap. The suppressed gauge modes are therefore
still present in the fluctuation spectrum, not projected out.
The overall gauge coupling is g; the spectrum of a nonzero
spatial mode k is obtained from k² I + m_phys Pi_off + g² M(P).

For rank one P=|u><u|, and for rank two P=I−|u><u|, define
p_i=|u_i|², sum p_i=1. We prove the global orientation
preference by an exact determinant inequality for every
positive s=(k²+omega²)/g² and m=m_phys/g².

In the trace-orthonormal Hermitian-matrix representation,
the factor L scales the identity component by sqrt(2) and
leaves traceless components unchanged. Then

    M(P)= L Mcal_P L,   Mcal_P(A)=(PA+AP)/2.

Congruence by L^{-1} gives the determinant comparison
(up to an orientation-independent factor):

    sI + m Pi_off + M(P)
      -> (s+m)I+ Mcal_P − m Pi_diag − (s/2)Pi_identity.

The spectrum of the base (s+m)I+Mcal_P is independent
of orientation at fixed rank: it acts with additions
1, 1/2, 0 on the corresponding block pairs. Define

    a=1/(s+m+1), b=1/(s+m+1/2), c=1/(s+m).

The compression of its resolvent to the three diagonal
matrix generators is exactly

    R = d I + 2(b−d) diag(p) + (a−2b+c) p p^T,

with d=c for rank one and d=a for rank two. This follows
by expanding P and I−P matrix elements; all component
phases cancel in the diagonal compression. The determinant
lemma reduces the orientation-sensitive factor to

    D(p)=det[I − (m I+s J/6) R].

Set e2=p1p2+p1p3+p2p3 and e3=p1p2p3. Exact symbolic
symmetrization of this 3x3 determinant yields

Rank one:
    D(p)−D(vertex)=A1 e2+B1 e3,
    A1=5ms/[3(s+m)^2(s+m+1)(2m+2s+1)],
    B1=m²(4m+5s)/[(s+m)^3(s+m+1)(2m+2s+1)^2].

Rank two:
    D(p)−D(vertex)=A2 e2−B2 e3,
    A2=m(5s+6)/[3(s+m)(s+m+1)^2(2m+2s+1)],
    B2=m²(4m+5s+6)/[(s+m)(s+m+1)^3(2m+2s+1)^2].

All four coefficients are positive. Moreover A2−B2>0:
after bringing to a common denominator the numerator
has only positive coefficients in positive s,m.
Since e3<=e2 and a nonvertex p has e2>0, every
noncoordinate plane has strictly larger determinant than
a coordinate plane, for both ranks, at every finite
strictly positive off-diagonal gap. All coordinate planes
are equivalent under permutations for this gauge-sector
response alone. This exact result is independently checked
with 400 full physical 9x9 mass-matrix determinant ratios
over complex u, with maximum residual 7.55e−15.

The oscillator zero-point energy for each nonzero k is
one-half Tr sqrt(k² I+m_phys Pi_off+g²M(P)). The elementary
integral identity
    int_0^infty log[(omega²+x)/(omega²+y)] d omega
       = pi(sqrt(x)−sqrt(y))
transfers the determinant inequality to a strict energy
inequality. Hence coordinate endpoint planes minimize the
full supplied *nine-mode* zero-point response even at
finite gap. No large-gap approximation is needed. At m=0
the full third SU3 restores orientation degeneracy as it
must. This is not a claim about the renormalized
four-dimensional Coleman–Weinberg potential with all
E6 modes, ghosts, counterterms and other matter included.
It is an exact finite oscillator sector.

Combining root virtual energy with this response gives
the global minimum coordinate plane including high plus
either low at rank two, for arbitrary positive relative
strengths of the two supplied mechanisms. Thus the residual
U1 is one of the two actual primitive-mirror hypercharges,
without fitting a charge vector by hand. At this endpoint
the three Cartan mass² eigenvalues are 0,1,5/3 in units of
the common gauge coupling squared and unit VEV squared.
The two massive neutral-mode frequencies therefore have
mass ratio sqrt(5/3) in this equal-VEV comparator, not a
prediction for measured electroweak masses. The remaining
twofold choice is symmetry-related with identical family
charge content.

## 4. Why two condensates do not follow from an additive energy law

If the virtual energy is independent and additive for each
condensate, the rank-two assumption is not a consequence
of the above alignment. For a positive mass response, the
trace-square-root energy has diminishing increments under
positive semidefinite additions (its derivative x^(-1/2)
is operator-monotone decreasing). By symmetry of the two
low singlets the energy of high+one low is at least the
mean of high-only and high+both low states. An additive
linear root energy, or an additive chemical cost, does not
change this inequality. Therefore rank two cannot be the
unique unconstrained rank minimum in that additive model.
This is a real boundary, not a reason to silently fix rank.

## 5. A shared saturable reservoir makes rank two possible

Instead use a **single** root-address vacuum with at most
one gapped virtual excitation shared across all occupied
orthogonal singlet channels. Different root and scalar
addresses are orthogonal. The collective squared
transition block is h² times the sum k of active
primitive short roots over occupied scalar slots.
For equal auxiliary gap Delta=1 its lower dressed energy is

    R(k)=(1−sqrt(1+4h² k))/2.

This exact dressed energy has diminishing negative gain
(convex in k), unlike an additive independent reservoir.
For the best coordinate occupations of rank r=0,1,2,3
the actual short counts are k=(0,3,5,7). The off-diagonal
gap and the gauge response of §3 select coordinate
occupations at each rank. For illustrative unit spatial
mode k_spatial=1 and baseline gap²=1, the subtracted
gauge response has exact weak-coupling expansion

    G_r(g)= c r g² − d_r g⁴ + O(g⁶),
    c=1/3+sqrt(2)/4,
    d_r=[5r/3 + r²/9 + (r²+r)/(2*2^(3/2))]/16.

This follows from the Cartan eigenvalues 1 (r−1),
1+r/3, plus zeros, and the two off-diagonal modes per
singlet pair each with mass² (p_i+p_j)/2.
No quartic fitting is used.

Take g²=(2/c)h²+zeta h⁴. For sufficiently small positive h
the one-condensate state already beats the empty state
by −h²+O(h⁴). The leading h⁴ coefficients of the two
subsequent energy increments are exactly

    E2−E1: 16 + c zeta − 4(d2−d1)/c²,
    E3−E2: 24 + c zeta − 4(d3−d2)/c².

The interval in which the first is negative and the
second positive is nonempty:

    −32.40781427... < zeta < −21.20521972... .

Equivalently the exact bounds are
−16986+11988 sqrt(2) and −19164+13536 sqrt(2).
For every fixed interior zeta and sufficiently small h>0,
rank two is the strict global rank minimum. This is an
actual open parameter region of the supplied quantum
reservoir/gauge comparator, not an isolated fitted point.
No independent rank-two constraint or chemical potential
is needed *within this model*. Exact-spectrum evaluations
confirm the asymptotic interior at h=.01,.05,.1. A further
finite example h=.5,g=.57 gives energies by rank
(0,−.288791235,−.305261754,−.289301712); rank two wins.
With long and missing-root virtual squared-strength ratios
.01 and .05, respectively, the finite example h=.3,g=.42
still chooses rank two.

This opens a conditional scalar-rank selection mechanism
rather than presupposing two condensates. It nevertheless
does **not** predict nature's h, g, gap or spatial frequency,
does not force rank two for all parameter values, and uses
a discrete occupation model with common unit norm per
orthogonal scalar slot. The one-reservoir saturation and
gauge fluctuation sector must themselves be derived from
the microscopic law before this is a physical TOE result.
An independent-reservoir version fails rank selection
as established above. The spectral derivation exposes
precisely which collective mechanism is necessary in this
comparator.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json;
compare with arithmetic.json. NumPy and SymPy required. Exact
root/charge identities, rational Gram and determinant polynomial
identities are the structural proofs. Numerical nine-mode
spectrum comparisons and finite coupling examples are independent
checks, not the proof of alignment. No full gauge theory,
measured constant, flavor spectrum or autonomous universe
is claimed.
