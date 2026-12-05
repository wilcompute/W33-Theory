# Transverse mirror hopping: many-body stability and a Wilson-corner falsifier

This extends the previous coupled [atomic and normal-direction dimer slab](https://github.com/wilcompute/W33-Theory/blob/e02487f2e/analysis/rocky_toe_replays/elementary_update_identifiability/mirror/README.md)
in two different directions. The first is canonical many-body hopping
and a bulk stability theorem. The second solves a Wilson-decorated
three-momentum model with a *frozen* atomic self-energy and is a
counterexample to diagnosing removal by looking only near zero momentum.
Neither construction supplies a native chiral gauge theory.

## 1. Sufficiently weak canonical transverse hopping preserves a real many-body gap

Use the old single-dangling-orbital termination with the exact Spin(10)
atom. At M=10,J=1,r=.1 the atom plus its first bulk dimer has unique
ground state and spectral gap >.85376. The residual bulk dimers have
unique ground states and gap J. Each boundary cluster involves 96
complex modes, each ordinary dimer 64 (add uncoupled empty orbitals
with gap ≥J where a uniform single-site CAR space is wanted). Group
each cluster or dimer as a site of the transverse lattice and
normal-direction half-space. Use fully paired termination at the
opposite wall, or work on the half-space with no opposite wall.
At these parameters the boundary interpolation from r=0 to .1
preserves its gap, so the even parity of the ground also persists.

Now add genuine bilinear transverse hopping, for example linking A1
orbitals to their counterparts across nearest-neighbor transverse
sites by `t sum_i(c†_(x,i)c_(y,i)+h.c.)`. One bond has norm at most
32|t|. Spin(10) invariance follows from contracting the component
identity. Even finite-range hopping on the other orbitals or between
remaining dimers is also allowed with bounded local interaction norm.

Let P_x be the corresponding unperturbed block ground projector. Shift
each block ground energy to zero. Then the GNS reference Hamiltonian
obeys K0≥g sum_x(1−P_x) with g=.85, as quadratic forms. This is exactly
the interacting graded-product hypothesis of [Teufel, Theorem 3.9](https://arxiv.org/html/2610.40299v1).
It covers finite-range parity-even CAR hopping on polynomial-growth
graphs, including this three-transverse-direction slab. For sufficiently
small nonzero hopping in the theorem's local norm, there is a pure
gapped thermodynamic ground state connected by spectral flow, with
gap ≥3g/4=.6375 on the theorem's interval. No gap parameter vanishes
with thickness or transverse size in that criterion; the prefactor
controlling allowed |t| has not been evaluated numerically. This is
an application of a cited preprint theorem, not an explicit range
of physical hopping values or a theorem about a system whose total
spectrum already has a gapless opposite-wall Weyl sector.

Even at r=0, ordinary hopping cannot be estimated as a relative
perturbation annihilating the product vacuum. For an atom-only bond
tV_xy, the squared excitation norm is (32/2)t², since both directions
have independent add/remove norms 1/2 times 1/2 per channel. The
intermediate energy is 2M; the ground energy shift on that bond at
second order is −32t²/(4M). The same two-site coefficient gives the `−8t²` reported for M=1
in [parallel afe2cadf0](https://github.com/wilcompute/W33-Theory/blob/afe2cadf0/analysis/TOE_20261204_DEEP_NATIVE_UPDATE_CONSTRAINTS.md).
Distinct bond contributions at this order are orthogonal by the two
odd-site parities. Thus hopping
really mixes the interacting product state; it is not assumed to
leave the product exactly invariant or to factor its many-body
problem into independent momenta.

## 2. Canonical whole-cell contrast in the strong-coupling limit

Put atoms on both A1 and B1, retain the normal J coupling B1–A2,
and give the untreated A2 layer a genuine transverse Weyl hopping
D(k)=u∑_i sin(k_i)σ_i. The internal spinor components are spectators.
In a periodic transverse volume V=L³, the projected block on A2 is
a free Weyl-layer Fock Hamiltonian h_perp, shifted to minimum zero.
It has at least two zero-energy Fock states because k=0 supplies
one-particle zero modes. Define P to project all atoms to their
singlets. The hopping between atoms and A2 has norm ≤32|J|V; the atom
gap is D=9M/17. Its offdiagonal block obeys
`||(1−P)HP||²=16J²V`: different x contributions produce distinct
odd-site sectors and the single atom covariance is exactly half.
The complement spectrum is ≥D−32|J|V. When this is positive, min–max
puts E0,E1≤0, and Feshbach or a completed square gives
`E0≥−16J²V/(D−32|J|V)`. Thus the full many-body gap satisfies
`gap ≤16J²V/(D−32|J|V)`. It collapses at fixed transverse volume
as M grows or with M/V→∞. This does not prove gaplessness at fixed M
in infinite transverse volume. In the strict strong-coupling
projected Hamiltonian A2 is a real dispersing layer, not a local
atomic excitation. The model deliberately leaves A2 untreated.

## 3. Frozen atomic Dyson + Wilson rails generates seven false mirrors

For an independently solvable Gaussian check, use physical
normal-direction SSH pairs A_j,B_j with intracell
`R(k)=.25+.5∑_i(1−cos(k_i))`, intercell J=1; add +D(k) to A and
−D(k) to B with D(k)=u∑ sin(k_i)σ_i, u=.2. This is a free
three-momentum Wilson-type control, not the many-body Hamiltonian
of section 1. Dressing A1 alone with the scalar *frozen* atomic
self-energy M²/z is exactly equivalent to adding an initially flat
auxiliary spinor C with hybridization M to A1.

In the spin helicity basis D has eigenvalue s=±u|sin k|. For
s≠0 a hypothetical E=0 eigenstate must have A1=0 from the C row.
Solving the B row and taking the inner product of the A row with A
gives s²||A||²+||T_phys†A||²=0, so all A,B,C vanish. Thus no other
zero-energy pockets occur. For each of the eight corners s=0 the
off-diagonal block has N rows A_j and N+1 columns (C,B_j). It has
rank N, since M≠0 and the recurrence solves for its sole kernel:
`C=−R B1/M`, `B_(j−1)=−(R/J)B_j`. There is one two-spin
zero-energy cone per corner in the full Bloch description.

* Γ has R=.25<J: the pole lives at the distant B_N edge, and the
  B1 weight is exponentially small.
* The other seven corners have R=1.25,2.25,3.25>J. The same kernel
  now lives on the **near** wall. At infinite depth its B1 pole
  residue is `[1/(1−(J/R)²)+(R/M)²]⁻¹`, strictly positive.
  These corners were bulk-trivial before A1 acquired the auxiliary.
  Raising M does not remove their exposed layer weight.

The slope at each corner is that of `−(1−|C|²)D(k)` in the
projected two-spin subspace. The R(k) change starts at order k²;
physical B weight is 1−|C|². If ν denotes the count of π components,
the cone chirality is −(−1)^ν. The eight chiralities therefore sum
exactly to zero. This Gaussian regularization displaced the usual
partner content from Γ to other lattice momenta rather than producing
one isolated Weyl cone.

At N=32, M=5 the replay finds Γ pole weights B1=4.41e−38 and
B_N=.9375. The near-wall B1 weights at R=1.25,2.25,3.25 are
.352078, .690296, .654847; their cone speeds are respectively
.19560, .17204, .14467. The Gaussian spectral pole can be missed both
by an onsite A1 diagnostic and by scanning only momenta near Γ.
The auxiliary is a mathematical realization of the frozen atomic
self-energy, not a claim that the true interacting theory exhibits
these same poles. The failure rules out treating atomic Dyson
substitution as sufficient evidence for mirror removal.

Replay: `OPENBLAS_NUM_THREADS=1 python transverse.py` (NumPy).
