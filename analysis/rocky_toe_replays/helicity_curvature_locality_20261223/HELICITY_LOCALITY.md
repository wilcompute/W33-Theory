# One coherent helicity exchange hierarchy, and exact curvature locality obstruction

Independent continuation of the native causal transport / gravity tensor
pole front. Prior repo search found free Fierz–Pauli and staggered ADM
comparators (analysis/2026-11-30_fcc_shared_graviton_cone.md,
analysis/toe_20261212_staggered_gravity.py), including exact two free tensor
modes and common scalar/Maxwell dispersion. Those are supplied potential
actions. This pass instead addresses *field-strength* exchange across
all integer spins, its minimum local Poisson bracket order, and the
independent energy/source normalization obstruction. No claim of new
continuum higher-spin field equations. Primary context: Henneaux–Teitelboim,
https://arxiv.org/abs/gr-qc/0408101 ; gravitational duality:
https://arxiv.org/abs/1207.1840 ; electric/magnetic Weyl fields:
https://arxiv.org/abs/1108.5486 .

## 1. Native qutrit spin algebra and common free exchange

A spin-one carrier is a three-component vector (qutrit in a quantum
representation). Its Hermitian rotation matrices are
(J_i)_jk=-i epsilon_ijk. On the symmetric tensor power Sym^s(C³),
define total rotation J_i^(s)=sum of the vector generators over all
s indices. The full symmetric tensor space includes lower spins
s−2,s−4,...; its traceless part is the irreducible spin-s representation.
Define C_s(p)=p·J^(s)/s with centered derivative
p_i=2 sin(k_i/2), as used in the prior native cubic regulator.

For p along an axis, transverse traceless symmetric tensors have two
extreme weights m=+s,−s (products of s circular transverse vectors).
They are exactly the TT subspace at every nonzero momentum by rotation.
On them C_s has eigenvalues ±|p|, independent of s.

Consequently the first-order field-strength equations

    dot E_s = C_s B_s,
    dot B_s = -C_s E_s

preserve transverse-traceless conditions and have exact coherent
dispersion omega²=|p|² for the two physical helicities for EVERY integer
s. In particular s1 gives Maxwell and s2 the vacuum electric/magnetic
Weyl curl comparator. On unconstrained components C_s also has lower
helicities and zeros. On its own, the common curl cannot select two
gravitational degrees of freedom or distinguish spin2 from higher spins.

Use staggered component grids: electric tensor component with
index multiplicities n_i has offset n_i/2, magnetic component offset
n_i/2+(1/2,1/2,1/2), modulo integer translation. A reciprocal 2pi
shift of k_i reflects p_i and C_s, a pseudotensor curl, is covariant
under the reflection with one extra minus. Thus the opposite magnetic
parity restores integer Laurent periodicity of the uncentered E-B
exchange. Trace contracts two indices and preserves component parity.
No central derivative Nyquist doublers, p=0 only at reciprocal origin.
The finite uniform tensor modes at p=0 need independent global flux/
curvature treatment; physical periodic potential derivatives do not
automatically supply arbitrary homogeneous curvature.

## 2. Exact polynomial helicity filter, local curvature bracket

Let T_s be the TT orthogonal projector, and define

    F_s(p) = C_s(p) product_(m=1)^(s-1)[ C_s(p)^2 - (m²/s²)|p|² I ]
             / product_(m=1)^(s-1)(1 - m²/s²).

This is an exact finite polynomial of derivative degree 2s−1, using
the SAME vector curl matrices on symmetric tensors. On m=±s it has
eigenvalue ±|p|^(2s−1); every lower helicity vanishes, including all
trace sectors. Thus exactly

    F_s = |p|^(2s−2) C_s T_s, rank(F_s)=2 at p !=0.

For s=1 the filter is simply the Maxwell curl.
For s=2 it is (4/3) C_2(C_2²-|p|²/4): a local cubic derivative
operator proportional, in its transverse spin2 part, to the familiar
Cotton-type curvature bracket structure. The even companion
C_s F_s = |p|^(2s) T_s is positive and polynomial of degree 2s.
All these symbols respect the same centered/uncentered staggered phases.

Tested all integer s=1,...,7 on actual Sym^s(C³) representations,
1260 arbitrary lattice momenta and all three reciprocal shifts per
momentum, with direct independent construction of the circular
tensor TT projector. Max spectral/periodicity errors below 3e−15
(numerical, not interval). Axis polynomial identities and normalization
checked over exact rational arithmetic.

## 3. Minimal-degree locality theorem (continuum rotational covariance)

Suppose the leading nonzero homogeneous term of a local analytic
field-strength Poisson symbol on spin-s is rotationally equivariant,
annihilates all lower helicities on EVERY nonzero p, and is nonzero
on the extreme opposite helicities. At p along z it is diagonal in
m. The angular rank l of an equivariant homogeneous polynomial of
degree d is <=d. End(V_s) decomposes under conjugation into one
copy of each spherical tensor rank l=0,...,2s. Its axial m=0
operator is a polynomial of degree l in J_z (construct as the zero
component of the symmetrized traceless product of l generators,
or by successive angular-rank projection of J_z powers).
Thus the axis diagonal is a polynomial in m of degree <=d.

It must vanish on the 2s−1 distinct numbers −s+1,...,s−1.
Therefore d>=2s−1. F_s attains equality. For a parity-even positive
filter with equal values on ±s, odd degree 2s−1 cannot suffice;
minimal degree 2s. Exact Lagrange interpolation for spins1..7 verifies
both minimal polynomials and their values.

This theorem assumes a rotationally covariant leading tensor
on an irreducible spin representation, exact lower-helicity annihilation,
and local analytic symbol. It does not rule out lattice anisotropy,
nonlocal projections, gauge potentials or extra fields and first-class
constraints. A first-order curl on the *constraint subspace* is still
possible; the theorem concerns an unconstrained local bracket that
already annihilates every unphysical direction.

Similarly a local analytic discrete unitary that is identity on all
lower helicities and has a nontrivial rotationally equivariant phase
on extreme helicities cannot start at lower order than this filter.
This is why preserving constraints and deriving constraints are
different jobs.

## 4. The curvature energy and source problem

On the nonzero-p TT subspace let (q,pi) be independent canonical
metric/potential helicity variables with H=(||pi||²+|p|²||q||²)/2.
Make field-strength variables E=C_s^s q, B=C_s^(s−1) pi.
Then their physical bracket is F_s and the Hamiltonian is

    H = [||E||²+||B||²] / [2 |p|^(2s−2)].

The resulting equations reduce to the linear curl of section 1.
For Maxwell s=1 the electric/magnetic field Hamiltonian is local
and its bracket first derivative. For actual spin2 curvature E,B,
the bracket is third derivative and the canonical Hamiltonian in
those curvature coordinates involves an inverse Laplacian.
If we instead keep a local positive squared-curvature energy with
the local bracket, the physical frequency is |p|³, NOT |p|.

More generally for any bounded local curvature energy kernel H_s(p)
paired with F_s, the frequency magnitude is bounded by
||H_s(p)|| |p|^(2s−1). To obtain omega=|p| on the lowest nonzero
momentum of side L, its norm must be >=[2 sin(pi/L)]^(-(2s−2)).
Spin2 at L=256 already needs >=1660.13 in the unit coefficient
normalization; a fixed bounded strength and range cannot give uniform
linear speed across refinement. The cure is a canonical potential,
nonlocal energy in curvature variables, or another supplied enlarged
local symplectic system, not merely matching frequencies.

Also distinguish source response. A source linearly coupled to
canonical q has response 1/(|p|²-(omega+i0)²). A local coupling
to curvature E instead has response |p|^(2s)/(same denominator).
Static response scales |p|^(2s−2) rather than |p|^-2, and the
positive-frequency pole residue scales |p|^(2s−1)/2 rather than
1/(2|p|). For gravity s=2 the curvature response is derivative
suppressed. A physical metric source must carry the inverse derivatives
or additional metric constraint potentials; this does not itself
yield Newtonian sourcing by coupling stress to curvature.
This analysis is for the TT response, not the separate lapse/shift
constraint contribution to Newton's potential.

Thus one can represent all spins by one free field-strength exchange,
but matching their spectra and even imposing their transversality does
not determine their symplectic/energy structure or universal sources.

## 5. A qutrit pair can select a spin2 carrier, but not the two
helicities energetically at all scales

Two spin-one carriers obey 3⊗3=5⊕3⊕1. Native ferromagnetic
bilinear exchange H=-J S1·S2 has eigenvalues -J,+J,+2J in
spin2,1,0 respectively: exact ground spin2, gap 2J. Polynomial
P2=(S1·S2+2)(S1·S2+1)/6 is the rank-five projector, numerical
and exact eigenvalue checks passed. This supplies a local microscopic
way to select a spin2 multiplet from two vector carriers. More
spin-one factors can similarly select higher spins, so this does
not derive why physical gravity uses exactly TWO carriers.

Within the spin2 multiplet or general spin-s irrep no analytic
rotation-covariant energetic penalty can isolate two helicities
with a uniformly nonzero gap to the rest near zero momentum:
at p=0 Schur's lemma makes the kernel a scalar on the entire irrep.
If the extreme helicities are gapless, all components approach zero
energy in any such penalty. Example local positive penalty
Delta(s² |p|² - (J·p)^2) has desired zero extreme helicities,
but the first unwanted helicity is separated by
Delta(2s−1)|p|², closing under refinement. This highlights
why exact first-class constraints (not finite energy substitution)
or a different auxiliary mechanism remain necessary for actual photons
and gravitons. Tests included explicit qutrit pair and finite-size gaps.

## Replay and limits

Run helicity_exchange.py, curvature_energy_response.py,
qutrit_spin_penalty.py with NumPy/SymPy, JSON outputs supplied.
The derivative symbol, underlying spatial cubic base, qutrit spin
representation and canonical potential action are explicit choices.
No unique physical constants, universal gravity or full nonlinear
diffeomorphism algebra derived. These exact locality/source constraints
are a diagnostic for future microscopic exchange candidates.

## 6. Pascal-like arithmetic of the primitive helicity filter

This additional result concerns integral symmetric tensor representations
and finite-field registers, not a claim that physical momentum is F3-valued.
It is important for the user's native qutrit architecture.

Use the real cross-product matrix R=p× (integer entries for integer p),
and A_s=sum R on the s tensor slots, acting on the integral symmetric
monomial (coinvariant) basis. Let P²=p·p and

    K_s = A_s product_(j=1)^(s-1) (A_s²+j² P² I).

Up to signs/i from real-skew vs Hermitian convention, this is F_s
times (2s−1)!: on an extreme axis weight the magnitude coefficient is
s product_(j=1)^(s-1)(s²−j²)=(2s−1)!.

However the primitive integer polynomial does not require dividing by
this factorial modulo ternary arithmetic! Its exact coefficient gcd is

    content(K_s)=(2s−1)! / 2^(s−1).

Proof: write the two circular transverse projectors as
Pi_±=(T∓iR/P)/2 with T=I−pp^T/P². The difference of their s-fold
tensor powers contains only odd subsets of R slots. Multiply by
P^(2s−1), then each odd subset of size l has denominator 2^(s−1)
and an integer polynomial numerator built from l copies of R,
s−l copies of (P² I−pp^T), and (P²)^((l−1)/2).
An overall factor i/sign converts to real skew convention.
The induced map on integral symmetric coinvariants has integer
coefficients after multiplying by 2^(s−1). This proves divisibility
of K_s by the claimed gcd. To see no additional content, reduce
the rescaled polynomial at p=(1,1,0) mod2. Then P²=0, only l=1
terms survive. Acting on the symmetric monomial e1^(s−1)e3,
all terms except the one R acting on e3 vanish (pp^T e3=0).
The surviving result is p^⊗s, with coefficient 1 on e1^s mod2.
To exclude other odd factors, for axis p=e3 one can use the complex
projector formula: over any odd characteristic with P²!=0, the
two circular eigenspaces are independent and their tensor-power
difference is nonzero (2 invertible). Hence the rescaled integer
coefficients have no common odd prime. Together this proves the
exact content formula, including all integer s>=1.

The primitive integer operator, K_s/content(K_s), has extreme
eigenvalue coefficient magnitude 2^(s−1), not (2s−1)!.
Thus simply reducing the raw factorial numerator modulo3 would
incorrectly discard real primitive exchange information.

A sharpened all-rank ternary theorem: at nonzero nonisotropic
p over F3, the two circular projector lines exist over at most
a quadratic extension; their s-fold powers stay independent, so
the primitive filter has rank 2 for every s. At a nonzero isotropic
p (P²=0), only l=1 terms survive. Its output lies in the span
of p^⊙s and p^(s−1)⊙Rx where p·x=1. R maps p-perpendicular
vectors to the line p. Apply to x^s: the second output has coefficient
s; apply to x^(s−1)y with p·y=0 and Ry nonzero proportional to p:
the first output is nonzero. Hence rank is 1 if 3 divides s,
otherwise 2. (The same argument works in odd characteristic p_char
with collapse iff p_char divides s.)

The actual native ternary p census has eight nonzero isotropic,
six norm-one, twelve norm-two vectors. Symbolic integer coefficient
calculation for s1..4 and all 104 finite-field momentum tests confirm
the content formula and rank rule. Spin2 preserves the two-rank
filter at every nonzero ternary momentum; spin3 loses one rank at
the eight isotropic points. This is an arithmetic constraint on a
specified polynomial representation, not an explanation of the
observed particle spin content or a physical F3 dispersion.
Run arithmetic_helicity_filter.py for the exact coefficient/census
replay. It uses unnormalized symmetric monomials, not the orthonormal
real carrier of the numerical curl tests.
