# One finite-order gate and the exceptional cubic

December 19, 2026. This extends [the spin sign calculation](SPIN_SIGN.md) at 173f0d60b. All coordinates below are in the real Albert algebra J or its complexification, using row vectors, the trace metric diag(1,1,1,2,...,2) and the ordering in jordan_verify.py.

## Main result

For each of the four faithful groups G of order 64 in jordan_verify.json, and each of the 96 points listed in one_flow.json, adjoining one specified order-four unitary generates a **dense subgroup of compact E6** on the complex 27. The invariant cubic space drops from 79 dimensions to one. The added gate is an extra hypothesis. The finite group alone does not determine this interaction.

This is a density result for an exceptional subgroup of U(27). It neither supplies universal U(27) control nor asserts a particle spectrum. Compact E6 and the noncompact real determinant group E6(−26) below have different Lie algebras over the reals. See [Baez on E6](https://math.ucr.edu/home/baez/octonions/node17.html) for the underlying Jordan construction.

### Cubic and bounds

Write the diagonal coordinates as a,b,c and the upper octonion entries as u,v,w in positions 01,02,12. The norm is

    N = abc − a|w|² − b|v|² − c|u|² + 2 <uw,v>.

cubic_rigidity.py constructs its 89 nonzero monomials. For G, averaging the symmetric-power characters gives dimensions 2,16,79 in degrees 1,2,3. In degree three the character is (χ³ + 3χχ(g²) + 2χ(g³))/6.

For a traceless x, take twice Jordan multiplication 2L_x. The script verifies exactly that the 26 such basis operators and their pair commutators annihilate N. Commutators span at least 52 dimensions. The full operator span has rank at least 78 and the infinitesimal invariance system on all 729 matrix entries has rank at least 651. These complementary bounds establish equality. The real commutators are skew for the trace metric, and the multiplication operators are self-adjoint. Multiplying the latter by i gives the compact algebra. Two diagonal generators leave 621 zero-weight cubic monomials out of 3654. The remaining operators give rank at least 620 on these coefficients. N supplies the missing dimension. All lower bounds use reduction of integer matrices modulo 1009.

### One gate

For octonions a,b with binary coordinates, form the Hermitian array y from the column (a,b,1) times its conjugate row. The selected witnesses have six ones, h=tr y=7 and y²=hy. Thus p=y/h is a primitive idempotent. In one_flow.py the first-action search screens supports one through six by numerical rank, then proves each reported orbit rank separately modulo 1009 in all four actions. No minimality over arbitrary points is claimed. The centered orbit of 3y−hI spans the entire traceless space.

Let A=2L_y. Its eigenvalues are 0,h,2h. Define

    U = exp(iπ(3A/h − 2I)/2)
      = (h(A−hI) + i A(2hI−A))/h².

The three eigenphases are −1,i,1. The exponent uses a traceless Jordan multiplication, so U preserves N. Its square is the real Peirce reflection S/h² with S=h²I+2A(A−2hI). The square alone fixes the identity and stays in F4. U acts nontrivially on the identity.

### Proof that the closure is full

For M in G set B=MᵀAM, K=[A,B], R=MᵀSM and W=SR. In gate_family.py every pair in a point orbit is covered up to simultaneous conjugation by testing M against the base point. There are 96 × 4 × 64 = 24,576 such tests. Let t be the trace inner product of y and yM, u=t(h²−t), c=2t−h². Endpoint overlaps give K=0. In all other cases exact matrix identities establish the following.

* K² has eigenvalues among 0, −u and −4u. K is skew in the trace metric.
* W/h⁴ acts as identity on ker K, as (ch² I + 2h² K)/h⁴ on the −u space, and as ((2c²−h⁴)I + 2cK)/h⁴ on the −4u space. The code checks these identities by multiplying through by the unnormalized spectral projectors.
* Hence W/h⁴ equals exp(θ K/√u) with cos θ=c/h² and sin θ=2√u/h². Its trace is rational and nonintegral. Finite order would make the trace an algebraic integer, impossible for such a rational number.

Powers therefore fill a circle densely. Its infinitesimal direction K belongs to the Lie algebra of the closure. By conjugation and bilinearity the full centered span gives every commutator [L_x,L_z]. This supplies all 52 compact F4 directions. For the first witness reflection_gate.py independently gets ranks 41 and 52 using one pair and its conjugates. The pair has overlap 9/49 and trace −3653/2401. Conjugation of K by U and its inverse isolates an imaginary direction, and its G orbit has rank 26. This proves dimension 78 for the first witness. Since compact F4 acts transitively on primitive idempotents (the Cayley plane), once each closure contains F4 it also contains an F4 conjugate of the first gate. This proves the claim for all 96. See [the Cayley plane and its stabilizer](https://arxiv.org/abs/1806.09450).

## Two signs and five directions

Ordering the signs as 32,35, the joint spaces ++, −+, +−, −− have dimensions 7,4,8,8. In that order label them A,B,C,D. In N the only channels are AAA, ABB, ACC, ADD and BCD with 5,4,24,24,32 monomials. These counts are basis dependent. The parity rule itself is intrinsic. This grading describes the finite subgroup. The added gate need not commute with the signs.

pentagon_cone.py decomposes the spatial 9 into five inequivalent sign lines and an irreducible real quartet V. The signs exhaust the 16 even sign patterns. Hence the invariant three-planes are exactly the ten triples of lines. For each character χ find a matrix Q in the quartet image with QV(g)=χ(g)V(g)Q. Each is determined up to sign. Join two vertices when their Q matrices anticommute. The graph is the cycle 0,2,4,1,3,0. Only Q₃ squares to −I. Its closed neighborhood selects the triple {0,1,3}. This rule uses the commutation relation. Using its complement instead gives another distinguished triple {2,3,4}. No physical uniqueness follows.

The marked neighborhood consists of the diagonal difference, real off-diagonal and the second imaginary quaternion coordinate of the upper two-by-two corner. This is H₂(C) with its scalar time direction included. Of seven coordinate H₃(C) slices, three are G-stable. The marked neighborhood singles out one of these. The spatial Clifford volume squares to −I, and exactly 32 elements preserve its sign. Thus the entire finite group includes orientation reversals.

## From a null current to a massive symbol

projected_spinor.py works in the real determinant algebra. Twice multiplication by each spatial generator acts as twice a boost on the ten vector coordinates and as a Clifford matrix on the 16 spinor entries. The three generators on each cut and their commutators close on a six-dimensional Lorentz algebra. Polarizing the cubic along E33 gives the Lorentz norm of the upper block, with time the average of its diagonal entries. Here we use twice these coordinates.

For the first point, the last-column spinor s gives E=sᵀs=6 and v=sᵀγs=(4,2,2,2,2,2,0,0,0). The script checks v²=E² and γ(v)s=Es on all four orbits. Split v=k+m into selected and omitted directions. Then γ(m) anticommutes with γ(k) and squares to |m|² I. Thus E²−|k|²=|m|². On the marked cut the first witness gives 12. Across the 96 listed seeds the same projected squared norm is 12 for 32 and 24 for 64. These counts reflect the chosen binary chart. They are neither particle multiplicities nor measured masses.

There is also a general obstruction. A centered cyclic point must project nontrivially to every sign line and to the quartet. Every invariant three-plane omits the quartet, so the projected null current of a cyclic point in this chart must be strictly timelike. The massless limit loses cyclicity for this construction. The relationship of octonionic Dirac reduction to mass has precedent in [Manogue and Dray](https://arxiv.org/abs/hep-th/9807044). The finite cycle, gate and orbit tests here are the specific calculations.

## Flavor tests

slice_flavor.py verifies the multiplication table of the marked H₃(C). Under real SO(3) family conjugation it splits as scalar, traceless symmetric and imaginary antisymmetric parts. The commutant has dimension three by an integer rank bound and the three projectors. Consequently two SO(3)-equivariant linear maps of a **single** Hermitian seed have the shared tensor and vector form from Pass 13006. The centered common pencil passes the prior determinant test. These assumptions are essential. Two independent matrices in this same slice give a normalized invariant of −0.05258.

Among three single missing complex links, only 01 is preserved as a zero subspace by all 64 operations in this fixed frame. The others have stabilizers of size 32. In the previous lepton fits, taking this frame to coincide with the spectral basis, charged index 2 has a direct example at 193.49 degrees and 62.95 meV with effective mass 1.89 meV. These values depend on fitted inputs. The Jordan product of the two allowed real links regenerates the missing one. Thus linear stability does not supply nonlinear protection. No mass hierarchy or special family alignment follows just from E6.

## Resource test for the three-share route

routed_memory.py uses the [three-share code](https://arxiv.org/abs/quant-ph/9901025). From (x,i,0), with x in uniform superposition, two SUM operations into the last share and one into the middle produce (x,x+i,x−i). On any two surviving shares u,v, two SUMs give (u+v,u−v). Local sign changes recover the missing share value and logical i. The missing value is discarded. All ordered pairs and input coordinates are checked. Linearity gives the coherent decoder for the ideal code.

Two encoders and two decoders use ten SUMs and four extra photons. With independent heralded SUM survival g and pair success p, the ideal good fraction relative to the good source is g¹⁰(3p²−2p³). For g=p the encoded route loses throughout 0<p<1. At the prior reference C=100, eta=0.995, width 0.02, raw good yield is 0.15685 per six-photon trial. Equal-quality SUMs give 0.01557 and g=0.99 gives 0.15925. Break-even is 0.98850 per SUM. A mixture with 25% common pair outcomes, 0.5% false loss and 1% missed loss raises it to 0.99182. In the mixture all three pairs share one Bernoulli outcome on common trials. On the rest they are independent. The decoder selects the first two flagged good. Incorrect selections count as failures. The model assumes independent SUMs, perfect local Fourier and sign gates, and a good source for the conditional flag calculation. It does not simulate unheralded coherent faults, extra photon preparation costs or actual hardware.

## Reproduction

Run Python from this directory with NumPy and SciPy. Redirect stdout of each script to its matching JSON in UTF-8, in this order.

1. cubic_rigidity.py
2. one_flow.py
3. reflection_gate.py
4. gate_family.py
5. pentagon_cone.py
6. projected_spinor.py
7. slice_flavor.py
8. routed_memory.py

Inputs are the previous signed cover, Jordan matrices, link texture data and cavity/source modules. The binary screen uses floating SVD only for discovery. Each positive rank certificate uses integer reduction. Run without optimization so that assertions are enabled.
