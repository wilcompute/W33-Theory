# Exact exceptional mirror gap from an elementary vector mediator

## Scope, source and relation to prior work

The previous Life 0.142 packet (61cf1f14083) obtained conditional
hypercharge vacuum alignment from primitive anisotropy and a finite
gauge response; it does not derive the anisotropy or the gauge gap.
This pass attacks a complementary but central unresolved question:
whether ordinary local exceptional matter couplings, rather than the
previous engineered high-body singlet projector, can produce a
genuinely symmetric many-body mirror gap. We find an exact answer
for a 16-component chiral Spin10 matter site, with a rigorous
finite oscillator-mediator bound and concrete obstructions to naive
extension along the actual Wilson domain-wall slab.

Latest parallel check: 61cf1f14083, portable replay 74f4220be,
and Pass 13167 (2458d2e6898), which addresses atom-supporting law
selection, repair interference and family counts. We do not claim
those criteria derive the present mirror Hamiltonian. Earlier
repo work includes the abstract Spin10 onsite projector gap in the
native state-update research (ad609b7f...), the exact finite Weyl
interface in native duality frontiers (1c057f9c54...), and mirror
localization limitations (58097200985). The 1c057f9c54 root-normal
Wilson recurrence is checked explicitly below.

The general 16-Weyl/Spin10 symmetric-mass-generation idea and ten
real vector Yukawa fields are known: Wen,
[A lattice non-perturbative definition of an SO(10) chiral gauge theory](https://arxiv.org/abs/1305.1045),
and Wang and Wen [A Non-Perturbative Definition of the Standard Models](https://arxiv.org/abs/1809.11171).
Exact-lattice anomaly/decoupling limitations are discussed in
[Poppitz and Shang, Lattice chirality and the decoupling of mirror fermions](https://arxiv.org/abs/0706.1043).
We do not claim to originate that approach. Our additional result
is the exact quartic spectrum and its finite-mediator certificate
from the specific E6 cubic, without an externally supplied
high-order many-body singlet projector.

## 1. The actual exceptional cubic supplies the pairing matrices

Use the three-matrix 27 representation and the exceptional form

    D(X,Y,Z)=det X+det Y+det Z−tr(XYZ),

whose actual weight and Lie generator construction was verified
in the preceding arithmetic work. Choose one rank-one singlet,
X_00, defining the standard Spin10 sector. The five monomials
containing this singlet pair ten coordinates in the 27: these
form the vector 10. The remaining sixteen coordinates are the
chiral spinor. From each vector-coordinate monomial with two
spinor coordinates read the symmetric 16x16 pairing matrix B_v.
Every complex B_v has exactly eight nonzero signed entries.

For each signed vector pair (v+,v−,s) appearing in the singlet
cubic, take the real vector coordinates
v+=(x+iy)/sqrt(2), v−=s(x−iy)/sqrt(2).
The resulting ten normalized matrices are
B_+ + s B_- and i(B_+−s B_-); the common sqrt(2) factor is
absorbed into the coupling normalization. Exact integer Gaussian
matrix arithmetic verifies their symmetry and all identities

    B_a B_b† + B_b B_a† = 2 δ_ab I_16.

Thus the matrices come from the actual exceptional cubic, not
a generic guessed set of gamma matrices. The selected Spin10
singlet breaking is an input; we do not derive it dynamically.

Introduce two spin components a_i,b_i of the sixteen Weyl
flavors at one mirror site. The symmetric internal B permits
an antisymmetric spin-singlet pairing. The particle-hole Nambu
change of variables d=(a,b†) is a canonical fermionic
transformation (32 fermionic modes). Set

    G_a = [[0,B_a],[B_a†,0]],  J_a = d† G_a d/2.

The physical J_a are the Hermitian spin-singlet pair creation
plus annihilation operators, divided by two. They are not
bilinear number-conserving operators in the original fermions.

The ten Hermitian G_a satisfy the full Clifford10 relations.
The one-particle generators
J_ab=−i G_a G_b/2 (a<b), J_a,11=G_a/2
generate Spin11 on its 32-dimensional spinor. All 1,485
commutator identities are verified exactly, with the signs
and half factors supplied by the Clifford identity. The two
chiral Nambu halves transform as conjugate Spin10 spinors,
and reversing particle-hole gives the same chiral Spin10
representation on original a and b. Thus these are the
actual invariant gauge pair operators. We also verify all
32 rank-one joint Cartan weight projectors exactly, whose
weights are (±1/2,...,±1/2).

## 2. Exact interacting many-body spectrum at its bottom

Let the uncoupled-site quartic Hamiltonian be

    H_4 = −J sum_{a=1}^{10} J_a²
        = −J (C_2(Spin11)−C_2(Spin10)),     J>0.

Squaring the fermion pair bilinears produces at most quartic
fermion terms; no high-weight singlet projector is supplied.
The Casimir identity follows from the exactly verified
one-particle Lie algebra and its canonical lift to fermionic
Fock space. Compact Casimirs use long roots of length squared
two; for example the direct one-particle sums are 55/4
and 45/4 respectively.

The Nambu-number k sector is the exterior power of the
32-dimensional Spin11 spinor, for every k=0,...,32.
The total Hilbert space has dimension 2^32. No truncation
to a few paired Gaussian states or specified total original
particle number is used.

Write dominant Spin11 weight lambda=(lambda1,...,lambda5)
and a Spin10 restricted highest weight mu. Use the standard
multiplicity-free interlacing branching rule (e.g.
Goodman and Wallach, [Symmetry, Representations, and
Invariants, Chapter 8](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/goodwallx.pdf)):

    lambda1 >= mu1 >= lambda2 >= mu2 >= ... >= lambda5 >= |mu5|.

The compact Casimirs are
C_B5=sum lambda_i(lambda_i+9,7,5,3,1), in coordinate order,
C_D5=sum mu_i(mu_i+8,6,4,2,0).
The smallest permissible C_D5 occurs at
mu=(lambda2,lambda3,lambda4,lambda5,0), with last coordinate
±1/2 instead of zero for half-integral weights. Consequently

    C_B5−C_D5 <= lambda1(lambda1+9) − sum_{i>=2} lambda_i.

Each of the 32 one-particle weights has first coordinate
±1/2; sixteen have each sign. Therefore in exterior degree k,

    lambda1 <= min(k,32−k)/2 <= 8.

Equality lambda1=8 requires k=16 and *all* sixteen positive
first-coordinate spinor weights, with no negative weight.
Their remaining coordinates cancel. There is precisely one
highest-weight vector of this extremal weight 8e1; thus
the rank-eight symmetric-traceless vector representation
of Spin11 occurs once. Its dimension is 35,750.
Restriction to Spin10 gives precisely symmetric-traceless
ranks 0,1,...,8, each once. In particular there is one
Spin10 singlet, with C_B5−C_D5=136.

All other irreps have lambda1<=7.5, hence Casimir difference
at most 123.75. The first excitation within the extremal
irrep is the rank-one Spin10 vector whose D5 Casimir is 9.
Thus the full 2^32-dimensional site has precisely

    ground energy = -136 J,
    unique Spin10-invariant ground,
    exact many-body gap = 9 J.

The first excitation is tenfold degenerate, not a
symmetry-broken Goldstone manifold. The calculation is
analytic over the complete exterior algebra. Independent
direct small-sector Fock diagonalizations at k=0,1,2
(dimensions 1,32,496) verify all normalizations and signs,
with exact integer times-four spectra and trace moments.
For k=2 the times-four energies and multiplicities are
−32:45, −28:120, −16:210, −12:120, 0:1.

### Fermionic spectral gap (different from many-body gap)

In odd Nambu number, the bound lambda1=15/2 can only be reached
at k=15 or 17. The remaining four absolute coordinates must
then all be 1/2 (omit or add one spinor weight from the
extremal construction), giving lambda=(15/2,1/2,1/2,1/2,1/2).
Its lowest Spin10 branches are the two half-spinors, with
Casimir difference 243/2 exactly. Other odd highest weights
have lambda1<=13/2 and smaller Casimir difference; the next
odd branch in the extremal irrep is ten energy units higher.
Therefore the exact minimal odd excitation is

    Delta_fermion = 29 J/2.

The tensor product of the extremal rank-eight irrep with the
minuscule Spin11 spinor decomposes into highest weights
(17/2,1/2^4) and (15/2,1/2^4). Only the latter can appear
in k=15 or 17 by the number bound. The exact Weyl dimension
identity is checked (1,144,000=777,920+366,080).
Applying a single d or d† to the Spin10 singlet transforms
as a half-spinor, so its nonzero spectral amplitude lies
exactly in the lowest odd branches.

Spin10 invariance of the unique ground forces its one-body
Nambu density to be scalar on each chiral half. A rotation
by pi in a plane (a,11) normalizes Spin10, preserves H_4,
and exchanges the two halves. Therefore the density is
I_32/2, since k=16. This proves pole weight 1/2 for each
single Nambu creation/annihilation mode at the exact
fermionic gap. Pair order parameters transforming as the
vector cannot have nonzero expectation in the singlet.
This is an actual gapped quantum response, not a supplied
mean-field mass term.

## 3. Finite microscopic ten-vector oscillator mediator

To avoid supplying the quartic directly, let ten real vector
oscillators have equal gap Delta, coordinate x_a=(b_a+b_a†)/sqrt(2),
and the exceptional Yukawa coupling to the actual J_a:

    H = Delta N + g sum_a x_a J_a.

Here N is total mediator boson number and the vacuum zero
point is subtracted. The oscillator vector gap and coupling
are supplied, but *no orientation or anisotropy* is supplied
among the ten vectors. On the boson-vacuum sector P, the
second-order interaction is exactly
−g²/(2Delta) sum J_a², with invariant Spin10 symmetry.
We give a conservative explicit finite-coupling control of
the full infinite oscillator Hamiltonian.

Let Q=1−P. The norm of the vacuum-to-one-boson operator V
satisfies ||V||²=68 exactly, from the full fermion Casimir
calculation. On boson number n, the lowering combination
sum b_a J_a has norm at most sqrt(136 n), by Cauchy-Schwarz
and the same maximum of sum J_a². Consequently

    ||N^(-1/2) Q (sum x_a J_a) Q N^(-1/2)|| <= 2 sqrt(68) < 18.

For eps=g/Delta<=1/120, let r=18 eps<1. The Q-block is
bounded below by Delta(1−r)N and the Schur complement
then bounds the magnitude of any low negative eigenenergy
by 68 g²/[Delta(1−r)] <=80 eps² Delta.

The Q-resolvent sandwiched between the vacuum-coupling
operators only samples odd boson number. Since the
interaction flips oscillator parity, the odd-odd inverse
is the inverse of D_odd−eps² R_oe D_even^{-1} R_eo,
where D=I+|E|/(Delta N). This improves the naive odd-order
error to fourth order: the inverse differs from identity
by at most (80 eps²+r²)/(1−r²). Thus the error of the
vacuum Feshbach effective Hamiltonian compared with the
quartic on the whole fermion Fock space is bounded by

    [68*404 eps²/(1−324 eps²)] g²/Delta
         <= (404/207) g²/Delta.

Using the low-energy Schur complement inertia and the
min-max principle, the lowest exact eigenvalues lie within
these uniform bounds of the quartic eigenvalues. Indeed
Q is strictly positive, and comparison windows at the
ground and first excited quartic eigenvalues lie within
the conservative energy interval just bounded. The
quartic ground interval therefore contains precisely
one full-system eigenvalue, and the first excited interval
is separated by

    Delta_full >= (9/2 − 2*404/207) g²/Delta
               = (247/414) g²/Delta > 0.

The actual finite-mediator ground remains a unique Spin10
singlet by symmetry. This is a sufficient small-coupling
bound, not the maximal regime of the model. It is a
rigorous finite onsite gap for a real vector Yukawa
mediator and 16 chiral flavors with two spin components.

## 4. Centre and independent global symmetry are different

The quartic preserves original fermion parity and fermion
number modulo four, but not its continuous U1. The
Spin10 centre generator on the Nambu spinor has eigenvalues
+i and −i on the two halves (verified by the five pi
Cartan rotations); it becomes the same order-four centre
action on original a,b after particle-hole. The square is
fermion parity on these spinor modes.

For the full oscillator model the vector mediator also
changes sign under the centre, so the Yukawa bilinear
times x is invariant. A purely fermionic phase rotation
by i with the bosons held fixed is *not* a symmetry of
that full Hamiltonian; the combined centre transformation
is. A separate global fermion-number U1 is broken.
The local singlet does not prove a global anomaly theorem
on all spacetime/gauge bundles; the 3+1D anomaly-free
16 of Spin10 is established independently. For the
specific extra Spin×_{Z2}Z4 symmetry with charge one on
every left Weyl mode, the known mod16 index gives 16≡0
whereas 15≡15 and 27≡11. See Wan and Wang
[arXiv:1910.14668](https://arxiv.org/abs/1910.14668),
and García-Etxebarria and Montero
[Dai-Freed anomalies in particle physics](https://arxiv.org/abs/1808.00009).
One cannot silently impose an independent charge-one Z4
on a full chiral 27 and conclude it can be trivially
gapped. The 10 and 1 in the exceptional 27 have different
Spin10 centre actions; the original singlet-VEV may
supply their vectorlike and singlet gaps only with the
appropriate symmetry. We have gapped the Spin10 16
sector, not a separately anomalous charged full 27.

## 5. Actual finite-volume hopping control

Place the quartic cell independently at every mirror-side
site. At zero hopping the gapped product of even Spin10
singlets is unique. On a finite nearest-neighbor graph
with E edges, a standard same-flavor hopping t of the 32
fermionic modes has operator norm at most
v=32 |t| E. The same bound holds for independently
unitary-dressed individual hopping channels. By min-max
the exact full interacting ground gap is at least

    9J−2v = 9J−64|t| E.

For example, the native three-direction 40-site tangential
quotient has at most 120 undirected bonds. With |t|/J=10^-4
the bound exceeds 8.23J. This is a sufficient finite
bound; it is not a uniform thermodynamic-limit estimate.
The identical argument can use the smaller positive
finite-mediator onsite gap from §3. General local gapped
product stability results also exist (Yarotsky,
[arXiv:math-ph/0412040](https://arxiv.org/abs/math-ph/0412040)),
but applying them with an explicit fermionic/gauge
interaction norm to the thermodynamic system is separate.

More specifically, the isolated lowest total-odd band
consists of one local particle or hole excitation with
energy 29J/2. Its separation from all other odd states
is at least 9J (one extra even excitation), with a 10J
gap to the next local odd branch. Define its normalized
particle states by sqrt(2) d_i†|ground>. The exact 1/2
one-body density implies that projecting a physical
same-mode hopping onto this band gives amplitude t/2
between mirror cells (opposite sign for holes under
usual normal-order conventions). If ||V||<=v<9J/2,
a Feshbach projection into the band bounds energy
corrections from the other odd states by

    v²/(9J−2v).

For two sites at t/J=1/1000 the first-order odd energies
are 29J/2±t/2; the correction bound is 16J/139625,
less than the splitting t/2. This is a controlled
finite two-site quasiparticle band result following
from the exact local spectral weights, not an attempt
to ED 2^64 states.

## 6. Coupling to a Wilson slab exposes relocation and regulator doubling

Let the mirror sites have the preceding unique gapped
ground and let H_bulk be any finite shortened Wilson
slab, shifted to nonnegative ground. Project P onto
the onsite mirror ground and all bulk states. Single
fermion hopping between bulk and mirror has PVP=0
by parity. For low E<=E_cut below the mirror gap
Delta_m minus the norm of boundary hopping, the
Feshbach correction is rigorously bounded by

    ||V||²/(Delta_m−||V||−E_cut).

Thus the strong onsite-gap limit projects to a shortened
free slab plus vanishing induced interaction at fixed
finite volume. This is *not* automatically successful
chiral decoupling. For the actual earlier Wilson normal
block A=M I−upper shift, M=m+1+sum_j(1−cos p_j), taking
m=−1/2, p=0 gives M=1/2. Its surface recurrence and
exponentially small finite-width residual are unchanged
on the neighboring layer after removing a complete
outer layer. We certify the original and shortened
boundary residuals for L=4,8,16,32. At L=32 the residuals
are about 2.02e−10 and 4.03e−10. Strong pinning of all
outermost modes can simply relocate the mirror.

If instead one gaps **only** the two-component chiral
mirror orbital on each outer site (the more natural
implementation), there is another exact obstruction.
Remove the first column b_0 of A. The resulting
normal matrix C has shape L by L−1, and for every
tangential momentum its upper-chiral kernel is

    C† f=0, f_j proportional to M(p)^(-j).

Since the tangential Hamiltonian is identical on
all layers, the actual restricted Wilson update has
an exact two-component eigen-subspace with Hamiltonian
+sigma·sin p for *all* momenta. It therefore has zero
nodes at all eight corners of the tangential Brillouin
torus. At p=0, M=.5, its state is localized at the far
physical boundary. At each of the seven other corners
M=.5+2r>1 where r counts pi components, so the state
is localized near the removed mirror boundary.
Their Weyl chirality signs (−1)^r sum to −1, compensating
the physical +1. This is **regulator doubling** of the
chiral-only infinite-gap projection, not a single
anomaly-free surviving Weyl field. All corners at
L=4,8,16,32 and 64 off-corner momenta were checked
against the actual rectangular Wilson Hamiltonian
with residual below 1e−16. Finite Singer sampling may
miss some exact corners; it is the full momentum torus
or refinement limit that gives this obstruction.

The finite bound separates low-energy coupling from
the onsite proof and shows exactly why an arbitrarily
strong mirror penalty alone is not a solution. Finite
interaction at an appropriate intermediate regime,
distributed interactions, or a different lattice
construction could still remove these species; that
remains a substantive open problem. We do not claim
a volume-uniform chiral gauge theory, anomaly inflow
with fully interacting dynamical links, physical
generation masses or a complete TOE.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json;
compare with arithmetic.json. NumPy and SciPy required.
The Gaussian-integer matrix identities, Cartan weight and branching
bounds, finite oscillator bound, and exact spectral projection
arguments supply the proof. Small Fock and Wilson diagonals are only
supplementary numerical cross-checks.
