# Causal exchange and horizon tests

## A cone without changing the sign of a quantum distance

For a reversible exchange kernel P, take A|i> = sum_j sqrt(Pij)|i,j>,
and let S exchange the edge ends. D=A* S A is the symmetric discriminant.
The unitary S(2AA*-I) on the invariant span of Af and SAf has phases
±arccos(lambda) for Df=lambda f away from endpoints. If lambda(k)
=1-k^T H k+o(k^2), then omega^2=2 k^T H k+o(k^2). Here a tick is
one reflection and exchange. cone.py checks the eigenvectors numerically.
This gives a hyperbolic low-frequency band with an explicit clock convention.
It is a separate construction from the Euclidean loop calculation. It assumes
a shared kernel. Changing the jump fraction changes the speed. The raw
ordered product of pointer steps need not be reversible. Neither a shared
cone across all matter nor an identification of each reflection with one
pointer event has been proved.

For a moving frame one can supply advection and local inverse spatial
triads. In Doran coordinates, take mass one, R=r^2+a^2 cos^2(theta),
B=r^2+a^2 and shift (sqrt(2rB)/R,0,0). Use the spatial coframe

    (sqrt(R/B) dr - a sin^2(theta) sqrt(2r/R) dphi,
     sqrt(R) dtheta, sqrt(B) sin(theta) dphi).

Symmetric jumps along inverse-frame columns have frozen covariance
proportional to the inverse spatial metric. With calibrated speed and
the additional shift this yields the Kerr principal symbol. In particular
g^rr=(B-2r)/R. At a=.8 the outer horizon is 1.6. cone.py checks the
outward normal speed on either side and at the horizon at two latitudes.
The shift and triad are inputs. This is an inverse design for rays,
not a global unitary lattice, a 27-state Kerr embedding or a rotating
solution selected by the exchange equations.

## An explicit 27-dimensional Schwarzschild frame

Set the Schwarzschild radius to one. Use the rank-three frame S in
C^27 and Q_ab=(partial_a S)* (I-SS*) partial_b S. The trace metric is
L^2 Re tr(Q)/3. This generalizes a ray to a three-dimensional subspace.
Use L=4 and the nine three-row blocks in horizon.py. No proof is given
that this frame lies on a distinguished E6 group orbit.

Write A=1+1/r and dT=dt+sqrt(r)/(1+r) dr. The first two blocks
are sqrt(f) times (cos(omega T),sin(omega T)) times exp(a T X),
the next two sqrt(g) times (cos(z),sin(z)) times exp(b r Y).
X,Y are anti-Hermitian generators of an SU(2) doublet plus spectator,
with normalized squared norms c=2/3. The last five blocks are identity
times the five coordinates of

    r/(sqrt(3)L) sqrt(3/2) (n n^T-I/3),

in an orthonormal traceless symmetric basis, n a unit two-sphere
direction. The unit quadrupole has differential norm squared 3 dOmega^2.
Its antipodal degeneracy makes this a local immersion. Take
g=1-f-r^2/(3L^2), ensuring S* S=I. Choose omega=3,a=.6,b=.15
and solve the smaller root and positive derivative

    omega^2 f+c a^2 f(1-f)=A/L^2
    g z'^2=(1/A-1/3)/L^2 - f'^2/(4f) - g'^2/(4g) - c b^2 g(1-g).

On [.9,2], .010<f<.015, g>.90, |f'|<.009, |g'|<.093.
The positive first term on the right exceeds .0087. The three costs
sum to less than .006, so this chart crosses the horizon smoothly.
The trace metric is exactly A dT^2 + dr^2/A + r^2 dOmega^2.
Apply the previous clock prescription of subtracting 2 dt^2 to get

    -(1-1/r)dt^2 + 2 dt dr/sqrt(r) + dr^2 + r^2 dOmega^2.

This is the ingoing Painleve-Gullstrand metric. The outgoing radial
coordinate speed is 1-1/sqrt(r). horizon.py verifies the trace metric
by finite differences at six radii with maximum component error below
1e-8. Its Kretschmann column uses the known formula 12/r^6, not an
independent curvature calculation.

## The gauge test is stronger than a nonzero Berry phase

In (T,r) the connection is a f X dT + b g Y dr.
Its curvature F_rT=a f' X + ab fg [Y,X] equals Q_rT-Q_Tr.
The commutator [F_rT, D_T F_rT] is nonzero. Therefore the field
cannot locally reduce to a single commuting direction. The calculation
includes its cost in the trace metric. cone.py independently verifies
the group commutator plaquette 2(3-Re tr W)/epsilon^4 approaching
the squared norm of [X,Y], namely eight.

A crucial physical falsifier follows. A radial, source-free Yang-Mills
electric field in this static spherical chart would require D_T(r^2 F^Tr)=0.
Here F^Tr is proportional to F_rT and the commutator test precludes
that equation. Its stress would also be nonzero in vacuum Schwarzschild.
Thus this is a joint kinematic realization, not a vacuum Einstein-Yang-Mills
solution. An exceptional cubic interaction is not fixed by these data.

## Entropy boundary

If a covariant effective action contains -C integral sqrt(g) R, a
conical deficit gives an entropy contribution 4 pi C per unit area.
For the continuum minimal scalar with lower proper-time cutoff T this
is 1/(48 pi T). ultraviolet.py compares that value with the shear-only
candidate at a sequence of cutoffs. The mismatch with the volume
response at zero cutoff invalidates assigning a universal entropy
from that coefficient alone. No count of quantum black-hole microstates
is inferred.

Sources: [Szegedy](https://arxiv.org/abs/quant-ph/0401053),
[Doran](https://arxiv.org/abs/gr-qc/9910099),
[Grassmannian geometry](https://arxiv.org/abs/2404.03234),
[Solodukhin](https://arxiv.org/abs/1104.3712).
