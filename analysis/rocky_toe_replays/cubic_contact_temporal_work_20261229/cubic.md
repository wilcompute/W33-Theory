# Cubic Pascal weights, split response, and a characteristic-three obstruction

## One rotation, two clocks, two response harmonics

A candidate way to avoid assigning the two temporal rotations separately is to
take the third symmetric power of a single real two-coordinate exchange plane.
The four Pascal monomials x^3,x^2y,xy^2,y^3 form the representation Sym^3(R^2).
Under the single plane rotation by t, its harmonic cubic
span(Re(x+iy)^3,Im(x+iy)^3) rotates by 3t; its trace cubic span
((x^2+y^2)x,(x^2+y^2)y) rotates by t. This is a decomposition of a
representation, not a prescription for independently driving two clocks.
The companion exact verifier uses the polynomial substitution convention with
rotation generator diag(3J2,J2) in that basis.

The invariant alternating form in monomial order has J_14=-3, J_23=1
(other upper diagonal entries zero), unique up to scale. In the harmonic basis
it becomes diag(12 J2',-4 J2'), where J2'=[[0,1],[-1,0]].
The exterior square has invariant Klein form
Q=2(p12 p34-p13 p24+p14 p23). In the same harmonic basis, the
restriction to the two zero-frequency coordinates is hyperbolic (1,1);
the weight-2 pair is negative definite and the weight-4 pair positive
definite. Taking physical axial angle theta=2t gives exactly the
scalar pair, weight-one negative transverse-current pair, and
weight-two positive transverse-stress pair of the static conserved
source signature in the preceding temporal_qutrit_split_signature packet.
The symplectic hyperplane 12p12-4p34=0 selects a positive scalar
and has inertia (3,2) with this convention. A simple rescaling of the
two planes removes the 3 in its equation over the reals.

In fact the real relation is a representation-theoretic identity:
Lambda^2 Sym^3 = Sym^4 + Sym^0 (characteristic zero; exterior wedge
written here as the standard alternating coordinate construction, not
a proposed microscopic primitive). A primitive angle on a two-state
amplitude generates the desired two angular weights without choosing
them independently. It is an axial group relation, not an embedding
of full physical Lorentz gravity. The real binary cubic action of
SL(2,R) is not compact SU(2). The physical three-boson/two-mode
spin-3/2 Hilbert space is complex dimension four (eight real
dimensions) and its Hermitian norm is positive; the split form
is a response bilinear on antisymmetric coordinates, not a state norm.
The qutrit itself has only three complex dimensions; supplying a
third symmetric spinor does not follow from the mere existence of an
input/output Choi register. The compact SU(2) spin-3/2 rotation does
give weights +3/2,+1/2,-1/2,-3/2, but identifying its real form with the
SL(2,R) one would be incorrect.

## Why the naïve ternary reduction fails, and cannot be repaired by rescaling

There is a sharp obstruction exactly at p=3, the field of W(3,3).
The primitive integral invariant alternating form has determinant 9.
Mod 3 it has rank two, with radical span(x^3,y^3); the Frobenius
identity makes this a submodule. The 40 points of PG(3,3) then yield
49 isotropic lines (all lines meeting the radical), not the 40 of W33.
Four radical points have valence 13; all other points have valence 4.

Exhaustive verification of all 729 alternating forms and all 40+130+40
nontrivial proper projective subspaces for each of two lattices shows:
the invariant alternating-form space is one-dimensional with every
form singular, and the only proper nonzero invariant subspace is
a plane (vector dimension two). For the standard lattice L this plane
is span(x^3,y^3); for the neighbor L' with basis x^3,3x^2y,3xy^2,y^3
it is span(3x^2y,3xy^2) modulo 3L', and both quotient factors are
defining two-dimensional SL2 modules. The two transvections used
generate SL2(Z), as follows by the Euclidean algorithm.

This actually excludes all stable 3-adic lattices in the same rational
cubic representation, up to scaling:
given M, scale by a power of 3 until M is contained in L but not in 3L.
If M has full image in L/3L, Nakayama gives M=L.
Otherwise its image must be the unique invariant plane, so M is
contained in L'. If M does not have full image in L'/3L', its image
is zero or the unique invariant plane there; either forces
M contained in 3L, a contradiction. Thus the only homothety possibilities
are L and L'. Both fail the invariant nondegenerate alternating-form
test modulo 3. This is stronger than a bad choice of polynomial basis.
The semisimplified module V+V has a symplectic form, but it deletes
the extension (the original unipotent has a nonzero square of its
nilpotent part; the split defining-module pair has zero square).
Therefore the repair changes the finite dynamics. For primes greater
than 3 the same J is nondegenerate and realizes the symplectic
geometry W(3,p), with (p+1)(p^2+1) points and lines.

## Relationship to the repository and literature

Prior PASS449_Q5_CUBIC_SECTION_TAXONOMY analyzes cubic section
factorization and Smith spectra; the November 18 Klein/Weil reports
analyze different real cubic and representation questions. The
coherent_relational_geometry_20261222/coherent_clock.md packet used
spin-1/2 and spin-3/2 perfect-transfer history chains, but did not
obtain the weight-one/current and weight-two/shear decomposition of
the Klein response form. This follow-up adds the exact parity of
those two pairs and the two-lattice characteristic-three obstruction.
Searches included binary cubic, twisted cubic, Sym^3 and spin-3/2;
not a full historical priority audit.

Primary mathematical background: Marcus J. Slupinski and Robert J.
Stanton, *The special symplectic structure of binary cubics*,
https://arxiv.org/abs/0906.4309 (classical symplectic structure,
not a gravity identification); and characteristic-three projective
line orbit work, the publisher abstract
(at
https://www.sciencedirect.com/science/article/abs/pii/S1071579725001935
). The project contribution is the explicit
static-source comparison and lattice obstruction, not the classical
binary-cubic symplectic form.

Run python cubic.py (SymPy). Outputs cubic.json and console diagnostics.
The tests are exact except the list of half-integer weights, which
are exactly representable binary rationals.
