# The actual Jacobian 8-torsion, octit realization and coherent arithmetic interface

## Scope, source and archaeology

This builds on Life 0.132's `winding.py` and `klein.py`, which supplied the
eight actual Heawood torus parameters (0,1,infinity,2,6,4,3,5), canonical
conic, [8,5,4]_7 evaluation code, divisor halving spaces and 35
complementary-quartic tensor addresses. We do not re-claim the Klein quartic
special-fibre theorem. See Elkies, [The Klein Quartic in Number Theory](https://uat-library.msri.org/books/Book35/files/elkies.pdf), equations 3.22–3.23, and
[Poonen–Schaefer–Stoll, Proposition 11.1](https://klein.mit.edu/~poonen/papers/pss.pdf).
The general fact that a maximal genus-g curve over F_(q²) has rational
Jacobian (Z/(q+1))^(2g) is standard; the basis, generator matrices and
logical quantum representation below are independent arithmetic calculations.
Composite-dimensional modular-qudit encoding is standard (Gottesman,
Kitaev and Preskill, [Encoding a qubit in an oscillator](https://arxiv.org/abs/quant-ph/0008040)).
Exact eight-torsion curve matrices, their Pauli signs, and the arithmetic
address obstruction are the new calculations, not claims of primacy for
Mumford arithmetic, Weil pairing or modular stabilizer encoding.

Repo searches included Jacobian torsion Frobenius octit, Klein quartic
orientation sign, octit modular code, F7 winding charge Klein,
two-primary octit, and hyperelliptic Jacobian Weil pairing. Relevant
earlier work is the Klein arithmetic and exchange packet, the prior
2026-11-27 metric/fracton/Klein spin work, the native winding-charge
packet and 2026-12-04 Csaszar associahedron bridge. The latest
parallel fa32c7a37c5e812289645b2037667f95a85a83cb
exchange-volume packet works with the actual 3-torus prism
triangulation, forward bistellar count E−3U, and independent equilibrium
stress/record vectors. It does not identify those moves with the curve
automorphisms here. One cannot infer the determinant sign from a mere
number of projective moves: the unit translation and the dualizing
involution each cost one supplied group-generator step yet have
opposite determinant-square characters. A native stress-record to
arithmetic automorphism map remains to be derived, along with its
orientation/action law. This is a complementary finite model.

## 1. Explicit six-generator Z8 basis

Let F49=F7(i), i²=−1, represent a+bi by integer a+7b, and let
C:y²=x⁷−x. Independently enumerate all 92 points. Maximality gives
J(F49)=J[8]=(Z/8)^6. Use actual reduced Mumford divisors, Cantor
composition and reduction. Six point-minus-infinity classes suffice:

    P_j = [(j+i, 6+i)-infinity], j=0,1,2,3,4,5.

The certificate checks that 4P_j span all 64 two-torsion classes and
8P_j=0, hence the six classes are a basis of all eight-torsion. Mod8
coordinates of an arbitrary known divisor are decoded three binary
layers at a time: 4D recovers the low bits, subtract these P_j,
double the remainder to recover the second bits, subtract their
2P_j, and finally recover the 4P_j coefficients. This avoids a
supplied abstract representation or a 262144-divisor lookup.

The actual Möbius lifts of x→x+1, x→−x and x→1/x were applied to the
points, subtracting the image of infinity. The y lift uses
sqrt(det A)y/(cx+d)^4. This produces explicit 6x6 mod8 matrices
whose generated group has order 672, containing central −I.
The field conjugation (x,y)→(x⁷,y⁷) gives a separate matrix F;
F²=I mod8 (consistent with maximal Frobenius-square −7).
F G F = (−1)^χ(G)G on all three generators, where χ is the
nonsquare determinant character. This is an explicit higher-torsion
representation of the duality of the two Fano planes.

The actual mod2 Weil pairing is overlap parity of branch masks.
We recover the mod8 alternating form without assuming a coordinate
basis for it: all generator matrices preserve the Weil pairing, and
F is anti-symplectic because ζ8^7=ζ8^−1. Starting from the known
mod2 pairings, solve these linear invariance equations modulo4,
then modulo8. There are respectively 2 and 4 solutions, precisely
the unit multiples of one perfect alternating form. This is
sufficient to identify the pairing up to the choice of primitive
eighth root of unity. (We did not separately evaluate the Weil
pairing via rational functions.) Symplectic Gram–Schmidt gives
explicit standard X/Z coordinates, included in the certificate.

## 2. Rational and twist subgroups are the actual logical halves

Enumerate the 262144 Z8-coordinate vectors. The rational and quadratic
twist subgroups J+=ker(F−I), J−=ker(F+I) each have 512 elements.
All vectors are even; each subgroup is isotropic (524288 ordered
pairings checked across the two). Their exact intersection is
4J[8], of size64, and their exact sum is 2J[8], of size4096.
Thus, in the binary quotient,

    (J+ / 4J[8]) ⊕ (J− / 4J[8]) = 2J[8] / 4J[8].

Each quotient has eight elements, and its nonidentity labels are
the rational/twist Fano point and line halves of the earlier
Mumford certificate. The two spaces are commuting separately and
conjugate symplectically together. The higher torsion outside
2J[8] is a separate syndrome/orientation resource, not another
copy of the encoded logical labels.

## 3. Actual octit Hilbert-space realization

Use three 8-level Weyl registers (physical dimension 512);
τ=e^(iπ/8), X|k>=|k+1>, Z|k>=e^(2πik/8)|k>. For coordinates
v=(x,z) define W(v)=τ^(x·z)X^x Z^z.

The 64 stabilizers 4J[8] select a three-qubit code of dimension8:

    |b_L> = (1/√8) Σ_{a∈F₂³}|2b+4a>, b∈F₂³.

On this code, 2J[8]/4J[8] are precisely the 64 Hermitian Pauli
directions. The bare J[2] labels 4J[8] would themselves commute:
the doubled lift is essential, not just a numerical embedding.
No arbitrary octit-error distance or fault-tolerant hardware is
claimed; this is an exact supplied modular Weyl encoding.

For each symplectic generator matrix G, form a common +1 eigenvector
of W(G e_zj) by projection, and build all 512 columns of U_G by
applying W(G e_xj). This gives concrete full unitaries, not
only finite-field matrices. For anti-symplectic Frobenius use
G_F diag(I,-I) followed by ordinary conjugation, hence an antiunitary.
All four maps were tested on six full Weyl generator matrices,
on the encoded subspace, and on all 64 logical Paulis. Max
unitarity residual 9.84e−14, Weyl conjugation residual 2.11e−14,
code leakage max amplitude 6.16e−15 and logical Pauli residual
4.59e−14. The signed Pauli action is exact modulo 4, independently
of these numerical controls, and generates 336 transformations
(the hyperelliptic centre is invisible on the encoded logical
operators).

Central inversion on octits is the actual permutation k→−k.
It acts as identity on the all-plus eight-dimensional code
sector. On each of the other 63 stabilizer eigensectors, trace
is exactly zero (four + and four − eigenvalues). Thus central
orientation can be detected by leaving the zero-syndrome
sector, but is not a free observable in the protected binary
code. Nonzero syndrome sectors are not asserted invariant
under the full group. These exact distinctions matter when
attempting to read the arithmetic orientation in protected states.

## 4. The sign character reveals an exact optical obstruction

Track the induced signed action on all 64 logical Pauli labels,
identifying them by the actual branch masks. The native orbit
sizes before signs are 1,14,21,28. The signs give sizes
1,14,21,56 over those orbits. On every 28-orbit stabilizer (order12),
six elements reverse the Pauli sign. On the other orbits there
is no reversing stabilizer. This sign cannot be rephased away.

In fact one global phase convention removes signs on all 35
singular labels and identity, and makes the sign on every
optical label exactly the determinant-square character:

    P_v -> (−1)^(χ(G) q(v)) P_(Gv)

where q(v)=1 for the 28 anisotropic optical/antiflag labels,
0 otherwise. All 336×64=21504 identities pass exactly. Thus
dualizing Fano point and line planes is the missing global
optical phase, not a local orientation of each neutral hexagon.

A tempting alternative fails: normalize the 28 exterior conic
directions to the 56 actual norm-one vectors (the two orientations
of each vector). Under determinant-normalized Sym², the signed
optical stabilizer has determinant character and the oriented
conic stabilizer has independent character. At a chosen
antiflag stabilizer all four (conic sign, determinant sign)
combinations occur three times; Pauli sign always equals determinant.
Neither ordinary nor determinant-twisted norm-one-vector action
is equivariant with the logical signed Pauli action. This is a
concrete no-go for conflating oriented local seven-field shifts
with binary Clifford phases.

The unsigned permutation representation is not even unitarily
equivalent to the signed Clifford representation on the whole
64-dimensional operator space: 56 group elements give unsigned
trace2 versus signed0; 28 give unsigned8 versus signed0. In
the displayed rephasing convention, ignoring the missing sign
has process entanglement fidelity 1 for square determinant
and 1/64 for nonsquare determinant, because 36 directions are
unchanged and 28 have opposite phase. Uniform group-average
fidelity is 65/128. This is the naive permutation-vs-signed
adapter comparator, not an optimum over arbitrary channels.

The field Frobenius itself gives an even sharper result:
on binary data it fixes the Pauli labels and reverses precisely
the 28 anisotropic signs, with zero mismatches. It is the
actual antiunitary real-structure action in this comparator.
Applying it to an unknown density matrix is not an ordinary
CP unitary gate: the Choi matrix of transpose is swap/8, with
28 negative and 36 positive eigenvalues. A unitary-equivalent
antiunitary conjugation has the same non-CP obstruction. On a
separate operator-label quantum register the corresponding
sign is a perfectly valid unitary diagonal gate. Distinguishing
these two operational interpretations prevents an erroneous
claim of time reversal for arbitrary physical quantum states.

## 5. Coherent septit address interface, with explicit resource boundary

Associate every logical Pauli Choi basis vector with a unique
tagged F7 address on eight septits. The address is:
- identity: all zeros;
- 35 singular labels: tag 1 plus seven selected coordinates of
  the actual complementary branch-quartic symmetric tensor;
- 28 optical labels: tag 2 plus the normalized exterior-conic
  direction, padded to seven coordinates.

The characteristic-seven tensor and conic transformations were
reconstructed from actual Möbius generator actions; all 192
generator/address identities passed. The orthonormal Choi basis
P_v/sqrt(8) isometrically maps to these selected computational
basis states. Use the single label rephasing above and act by
the arithmetic address permutation followed by the conditional
sign (−1)^(determinant-bit × tag-is-optical). All 21504 signed
matrix identities were verified exactly, not merely projective
incidence. This is a sparse signed-permutation unitary on the
64 used addresses (extend by identity on unused addresses),
and therefore a concrete finite coherent adapter for operator
labels. It requires the determinant sign resource and address
selection; it is not presented as an available native photonic
gate or efficient code-switching circuit.

No nontrivial homomorphism can map the additive binary
Pauli label group into additive F7 translations (orders 2 and
7 are coprime). The signed operator-label adapter preserves the
specific curve-lift action, not the full Pauli algebra as raw
translations. In particular, it does not convert an arbitrary
unknown state into a septit code with physical error correction.
Higher Jacobian torsion, binary logical operators, and the septit
address geometry are now tied by actual matrices and exact
intertwining identities with a clearly quantified obstruction
and missing phase reference.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json
and compare to arithmetic.json. NumPy is the sole third-party
dependency. All arithmetic results are exact modular integer
calculations, with full numerical Hilbert-space verification for
the supplied Weyl realization. No universal TOE, native field
Hamiltonian, measured constant or physical signature is derived.
