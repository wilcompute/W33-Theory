# Can the finite Lorentz tangent space also be the W33 Pauli space?

The existing Pass 11831–11833 (analysis/PASS11831_11833_FINITE_ADS4_OF_TWO_QUTRITS.md)
already constructs Spin(1,3)-type SL(2,9) from a Kramers reversal in the
two-qutrit Pauli spinor representation. Its ten *measurement contexts*
form a sky on the separate four-dimensional tangent module. It does NOT
identify that tangent representation itself with the four-dimensional
Pauli coordinate module. Our experiment tests precisely this tempting
additional identification, motivated by the signed K5 comparator and
single-qutrit input/output interpretation. The earlier Klein AG-code
work (analysis/2026-10-28_twistor_klein_AG_CSS_six_frontiers.md and
analysis/w33_BREAKTHROUGH_45_klein_quartic_ag_codes.py) concerns a
different incidence construction.

Use G=diag(-1,1,1,1) over F3, a representative elliptic form. It has
10 projective null points in PG(3,3). There are 234 projective
nondegenerate alternating forms: enumerate the six independent
entries with nonzero Pfaffian and identify the two scalar multiples.
Each defines a genuine W(3,3) commutation geometry. Enumerate every
orthogonal basis of G, giving all 1440 elements of O^-(4,3).
Congruence acts on the projective alternating forms in exactly three
orbits. The full certificate checks each orbit and each graph.

| orbit size | common stabilizer size in O | null commuting pairs | null-independent number | graph components |
|---:|---:|---:|---:|---|
|90|16|12|5|1,1,8|
|72|20|15|4|10|
|72|20|15|5|10|

The degree sequences are (0,0,3,3,3,3,3,3,3,3) and (3,...,3) twice;
all graphs are triangle-free, with 4,5,5 four-cycles respectively.
There is no common projective alternating form invariant under the
full finite orthogonal group. This is distinct from the earlier
Lorentz-on-spinors result: the tangent and Pauli modules cannot be
identified equivariantly while retaining the full O action. No
physical real Lorentz group is implied by this finite computation.
The absence of symplectic ovoids in odd characteristic is classical
(see Cardinali et al., *Characterizations of symplectic polar
spaces*, https://doi.org/10.1515/advgeom-2023-0006);
the enumeration sharpens it for this particular elliptic null set.
Each form has precisely 40 symplectic lines in the 130 projective
lines; intersection counts with the null quadric are
(12,16,12) or (15,10,15) for zero,one,two points respectively.

## A constructive quantum-control surprise

The ten null rays alone generate every Pauli direction by *one*
commutator layer, independently of the added symplectic form.
For representatives u,v with nonzero alternating pairing, the
commutator of Weyl operators is a nonzero scalar times W(u+v).
Allowing both signs of the ray gives u+v and u-v. Enumerating each
orbit representative produces all 40 projective directions after
a single such layer. Orbit equivariance proves this for all 234
forms. Hermitian real and imaginary quadratures of the ten Weyl
operators therefore generate su(9) (their complexified Lie algebra
contains all 80 nonidentity Pauli matrices). This is a controllability
result in the encoded two-qutrit register, not a claim that a
physical light ray is a control gate; independently controllable
quadratures are supplied.

There is also a gauge-reference-averaged phase diagnostic:
if the null pair is chosen uniformly and the sign of the alternating
form is randomized equally, the average Weyl commutator phase is
(3p-1)/2, with p the commuting-pair fraction. It is -1/10 for the
90-form orbit and zero for the two 72-form orbits. Averaging the
phase to zero is not operator-level commuting or a replacement for
local causality. The finite geometry yields useful internal
algebra, but a physical spacetime register and a quantum
commutation register must be kept distinct or related by a
nontrivial frame-dependent map.
