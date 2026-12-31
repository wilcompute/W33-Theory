# Local Frobenius orientation and a 19-gate septit interface

## 1. A new operational connection, and its boundary

Life 0.133's higher-torsion certificate identifies signed optical labels by
the actual F49 Galois Frobenius. The 33-body ET result in its companion
control certificate is for a specific autonomous, no-ancilla Hamiltonian
that is error-transparent to arbitrary single marker Pauli faults. Here we
change the operational objective to a finite circuit with a final ideal
syndrome check. It does **not** refute the ET bound.

The latest repo heads include b77f44129e (Life 0.133) and parallel
0a88749323 (W33 Mermin pentagram record eligibility, E6 lift, reversible
entropy and tensor filter); the latter explicitly finds an eleven-state
growth process with half a bit per forward exchange under a supplied
local policy. Its unsigned six-Pauli tetrahedral frame fixes a neighboring
K5 modulo phase, not a physical orientation. Our actual signed
arithmetic comparator provides a candidate extra phase bit but does not
yet identify growth moves with these octit operations. Repo archaeology
used the immediately preceding arithmetic/control packets, the Klein
quartic and toroidal Jacobian packet 3e109cf80, and the above parallel
diff; no claim of complete repository audit.

## 2. The higher-torsion antiunitary becomes literal local exchanges

In the actual symplectic basis of the Jacobian Z8 realization, write a
binary logical Pauli label as v=(x,z). Reducing the supplied mod8
Frobenius matrix against the logical Weyl phase gives exactly

    q_F(v) = x·z + z_2 + z_3 (mod 2).

All 64 labels checked. Thus on ordinary three-qubit data the
antiunitary is, up to phase, A K, where A=X_2 X_3 is a local Pauli and
K is ordinary conjugation. It remains impossible to implement
unknown-data conjugation as a deterministic CP channel.

On a doubled quantum register, however, vectorized Pauli operators
are orthonormal quantum states. The transpose is an ordinary linear
SWAP there. The Frobenius action is consequently a genuine physical
involution on this separately prepared doubled register:

    S_F = (A tensor I) S_total (A† tensor I).

Each block uses three octits with real local basis
|0_L>=(|0>+|4>)/sqrt(2), |1_L>=(|2>+|6>)/sqrt(2).
Let R be the physical shift by two on an octit. The actual comparator
is a product of three commuting, disjoint physical pair operations:
one ordinary SWAP and two (R tensor I) SWAP (R† tensor I).
We constructed each full 64-dimensional pair operation and checked
code preservation. The global comparator has the exact +1/-1
multiplicities 36/28 on the 64-dimensional doubled logical register.
This is the previously arithmetic optical sign enacted as a physical
pair-exchange operation; there is no supplied optical-tag lookup.

An exact energy selecting its negative sector is proportional to
(1-S_F)/2 (the sign of the preference is a choice). Without extra
ancillas, an exact instantaneous Hamiltonian for this projector on
all doubled logical states requires six-site support. Each local
SWAP has nonzero Y tensor Y coefficient ±1/2 after projection into
the local real code. The six-site product has coefficient −1/16
in (1-S_F)/2 for the chosen convention. Every operator supported on
at most five physical octits has zero coefficient there because
the code embedding factors and the untouched logical Pauli is traceless.
This is an exact direct-generator bound, not a gadget or circuit bound.
These are sector parities, not a physical distinction between left and
right spatial chirality.

## 3. Finite optical phase with only three-site gates

Use one actual weight-three logical midpoint of the native
[[49,35,3]]_7 code, edge (3,9). The independently reconstructed
7x49 CSS matrix G satisfies GG^T=0. On physical sites (0,10,13)
let r=(5,1,1), z=(2,6,6). Then Gr=Gz=0 and z·r=1 in F7.
The marker logical |n> is defined by X(r)^n applied to the all-zero
logical computational state; each stabilizer summand has z·a=0.
Other marker logical coordinates are initially zero (or spectators
in a canonical complementary subsystem). No measurement of the
doubled octit data is needed.

For each physical pair comparator T_j let B_j=(I-T_j)/2, and define
n=B_1+B_2+B_3 with eigenvalues 0,1,2,3. Read n into the marker by
three controlled shifts per pair:

    U_read = product_{j,i in supp(r)} [(I-B_j)tensor I + B_j tensor X_i^{r_i}].

Each gate acts on two octits and one septit. The completed read
preserves the marker code and writes the integer count n exactly,
not parity modulo an assumed binary encoding. Intermediate marker
states can leave its code.

A polynomial on F7 supplies the parity phase without computing a
separate binary bit:

    f(n)=1-2n+4 binom(n,2)-8 binom(n,3)
        = 1+5n+6n²+n³ (mod 7).

For n=0..3 this is (+1,-1,+1,-1). Degree three is necessary for
a single F7 polynomial phase on these four addresses (all 343
quadratics checked); the cubic is a supplied level-three phase,
not a Clifford operation. See Cui, Gottesman and Krishna,
[Diagonal gates in the Clifford hierarchy](https://arxiv.org/abs/1608.06596).
The physical diagonal gate multiplies each marker basis vector
|u> by omega^{f(z·u)}, omega=exp(2 pi i/7).
It acts on just three physical marker sites and preserves the
completed marker code. All 343 values of these local digits checked.

Read, phase, and reverse read:

    U_read† D_f U_read (|data> |0_L>) =
        exp(2 pi i S_F/7)|data> |0_L>.

This is an actual cross-prime orientation phase using 19 supplied
gates (9+1+9), each acting on no more than three physical entities,
without a 33-body instantaneous Hamiltonian. It replaces the
expensive transparent generator by a scheduled, potentially
postselected operation. Both the cross-prime controlled shift and
cubic septit phase are supplied resources; no claim that native
Cliffords alone implement them. No unknown-data antiunitary is applied.
A corresponding phase-biased sector Hamiltonian is possible only
after specifying this action or an effective generator.

## 4. Physical-symmetry selection is still a nontrivial problem

One must distinguish the PGL point group from the full arithmetic
symmetry that includes Frobenius. From the actual three symplectic
matrices, enumerate the 336 signed operator permutations. For the
36 even and 28 odd Frobenius sectors the exact character inner-product
matrix is

    [[19,5],[5,5]].

Thus PGL alone allows five independent intertwiners between these
sectors. Adjoining Frobenius forbids all five. There are respectively
three and zero trivial-character multiplicities in the two sectors,
but each sector contains precisely one determinant-character vector.
We construct both explicitly by exact group averaging, with respective
supports 14 and 28 and coefficients ±1 before normalization, and
check all 672 signed eigenvector transformations. Consequently the
rank-two Hermitian Hamiltonian

    H_mix = |d_even><d_odd| + |d_odd><d_even|

commutes with every PGL transformation, anticommutes with S_F and
coherently transfers an even state to an odd state. This is a concrete
Frobenius-breaking, point-group-compatible interaction direction,
not a proof that the native local Hamiltonian supplies it. It also
demonstrates why PGL symmetry cannot force a unique orientation
sector: either determinant-character projector is allowed, and the
mixing is allowed too unless Frobenius is imposed. A nondegenerate
eigenstate of a Hamiltonian commuting with an involution has definite
parity; this does not choose the sign of a truly symmetry-odd spatial
orientation order parameter. The added rank-two interaction is
currently nonlocal and no spontaneous symmetry breaking is claimed.

## 5. Complete single-marker-Pauli boundary census

The reduced physical fault calculation tracks every marker single-site
Pauli X_i^a Z_i^b at every one of the 20 circuit boundaries, including
initial and final. There are 2352 distinct nonzero syndromes and
47,040 insertion cases. Let c_i(B) be the accumulated marker shift
at insertion time and t=a z_i. After ideal recovery of the marker
alone, the residual data phase is

    omega^{ b c_i(B) + I_before_phase [ f(n+t)-f(n) ] }.

This expression follows by commuting each remaining physical shift
through the inserted Pauli, allowing its X component to alter the
marker phase. It holds on every code summand, and is checked for all
eight simultaneous binary swap eigenvalue triples.

* 44,628 faults are benign after marker-only correction.
* 2,412 induce a nonconstant data phase.
* All 144 faults at the three active sites have at least two different
  insertion-time residual phase functions for the same final syndrome.
  Hence a fixed syndrome-only data correction cannot repair them all.
* All 47,040 nonidentity single-marker faults have a nonzero final
  syndrome. Ideal postselection accepts zero of them, eliminating
  precisely the studied fault family at the cost of rejecting a run.

Two faults can escape. Insert Z_i^b just after the read and Z_i^{-b}
after the final unread, for any active site and any nonzero b.
The marker syndrome returns to zero, while the data acquires
omega^{b r_i n}. All 18 such explicit cases verified. Consequently
this is not a fault-tolerance certificate for arbitrary physical
gates, octit errors, faulty syndrome measurement, correlated errors,
or faults during continuous pulses. The octit data code itself is a
product of local encodings and does not protect arbitrary one-site
octit faults. The ideal 19-gate construction is a genuine reduction
in *active interaction body size* but pays with scheduling, supplied
resources and an explicit protection boundary.

Replay: OPENBLAS_NUM_THREADS=1 python arithmetic.py > replay.json
and compare to arithmetic.json. NumPy is the sole dependency. No
hardware, fundamental constant, physical time reversal or complete
TOE is derived.
