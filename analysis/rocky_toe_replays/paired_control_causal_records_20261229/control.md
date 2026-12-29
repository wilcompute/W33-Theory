# Completing mixed cubic control with one paired cosine, and its causal firewall

The preceding mixed ternary contact packet recovered W33 after adding
one ternary digit and selecting a code. Its 18-element cubic return
group fixes the four projective points of an isotropic plane K, while
the full mixed isometry image fixes a distinguished point. This is
a rigorous obstruction to obtaining all Clifford operations by
isometries alone.

## An exact obstruction to any single Pauli direction

A symplectic transvection along v fixes every point in v^perp.
Because dim K=2, K intersect v^perp contains at least a line.
The cubic return group fixes every point of K projectively.
Consequently adjoining ANY one Pauli transvection leaves a
fixed point, and its group order cannot exceed 1296. This is
independent of the choice of direction. The verifier enumerates
the 12 point orbits of H and checks the assertion. Adding a
transvection on the high register's X direction actually attains
a 1296-element point stabilizer, now a different preserved point.

## One dwell, paired physical terms, full logical group

On the actual 27-level carrier = low qutrit times high nine-level
system, choose the code X9^3=+1. Both the primitive high X9 and
low Z3 commute with that code projector, and on the code reduce
to two independent ternary Pauli axes. Use the SINGLE summed
Hamiltonian (equal primitive coefficients in the chosen units)
 H = X9+X9^dagger + Z3+Z3^dagger .
At dwell time 4*pi/9 the two commuting cosines implement the
product of two ternary transvections on the code. Indeed each
logical order-three Weyl unitary has cosine eigenvalues (2,-1,-1),
so the dwell yields relative phases (1,omega^2,omega^2),
i.e. a quadratic Pauli phase. The axes have independent
pairings with K. No independent dwell settings are necessary.

Exact BFS on the four-coordinate ternary symplectic action gives
the full Sp4(3), order 51,840, generated from the cubic returns
and this one simultaneous pair pulse. Worst abstract word
length 17 in the chosen three cubic generators plus pair pulse,
using forward letters. Allowing the two transvections as separate
controls reduces the diameter to 14. The return subgroup and
full group are not statements about the number of elementary
physical exchanges in a compiled circuit. Native Pauli
translations then give all 4,199,040 projective logical Cliffords.

The full physical pulse is NOT a mixed-module Weyl isometry.
On a primitive high phase operator, its largest normalized
Hilbert-Schmidt overlap with any mixed Weyl operator is only
0.580906, despite exact code invariance. Thus it crosses the
characteristic filtration obstruction without moving out of
the chosen code. The explicit 27x27 unitary checks all 81
logical Weyl conjugations (residual 2.3e-15) and leakage norm
1.2e-15. It is a supplied physical cosine Hamiltonian, not yet
derived from the exceptional matter vacuum. Nor does the code
detect its own logical Pauli errors.

With continuously variable dwell and native Pauli translations,
conjugation by the now-certified full Clifford group makes
continuous SU(9) control possible: average the paired
Hamiltonian over a Pauli that commutes with the first axis
but gives a primitive phase on the second to isolate the first
cosine in the real dynamical Lie algebra. Another Pauli
translation gives its sine. Clifford conjugation gives all
40 projective nonzero Pauli axes with two Hermitian quadratures
each. They are orthogonal under the trace inner product, so
span su(9). The analytic proof concerns the generated control
algebra, not efficient autonomous scheduling or fault tolerance.

## A decisive distinction: physical two-qutrit versus temporal Choi

A complete logical two-qutrit Clifford group is NOT the same
as a permissible operation on a single input/output quantum
channel. Normalized Choi trace preservation requires that all
nonidentity input-only Pauli coordinates vanish. For stabilizer
projectors the constraint is equivalent to the stabilizer
label subgroup having trivial intersection with the input-only
symplectic plane. This yields 325 channels (identity-mixed 1,
108 rank-one-subgroup projectors, 216 pure Clifford Choi states).

Any symplectic map preserving every one of these channels must
preserve the forbidden input plane: otherwise an allowed
one-dimensional subgroup would be mapped to a forbidden one.
Conversely preservation is sufficient. The input plane is
nondegenerate, so its symplectic complement is preserved too.
The causal group has order 24*24=576, or 46,656 projective
Clifford unitaries with translations. Thus only 1/90 of full
logical Clifford transformations are universally TP preserving
as Choi conjugations. For the unital TP set both local planes
may be interchanged, giving 1,152 symplectic maps.

The obstruction is not limited to stabilizer channels. All
strictly positive Choi matrices with input marginal I/3 span
the affine TP space. A bipartite unitary conjugation preserving
this whole affine set normalizes the input-only observable
algebra. Its induced automorphism is inner and its residual
commutes with the input algebra; hence the unitary factors
into input and output unitaries. General temporal superchannels
with memory or ancillary operations are not restricted to this
special conjugation form.

The exact channel-survival histogram can be computed without
enumerating all 51,840 matrices: enumerate the 90 possible
nondegenerate forbidden preimage planes of PG(3,3). Each
occurs 576 times. Intersecting their allowed label sets with
the original 325 gives 205 channels for 13,824 maps,
232 for 18,432, 235 for 18,432, 313 for 576, and 325 for
576. Of the 18 cubic logical returns, just six preserve all
325; the other twelve each preserve 235. Among the 24
unitary Choi contexts those twelve preserve only 15.
The paired local cosine pulse itself preserves the input
plane, but not all the cubic return operations do.
Hence a unitary that entangles the two-logical-qutrit code
can be useful for a physical quantum processor while being
invalid as a universal one-qutrit temporal channel map.

Relevant prior work: PASS20260923 extended Clifford point
stabilizer and TOE_20261215_TEMPORAL_NATIVE_PROCESS discuss
point stabilizers and temporal Choi tomography; the prior
mixed_contact_weak_exchange packet supplies this specific
carrier. The current project novelty is the explicit
pair-pulse completion and the causal survival census.
Standard Clifford/Weyl and subsystem context: Daniel
Gottesman, *An Introduction to Quantum Error Correction and
Fault-Tolerant Quantum Computation*, https://arxiv.org/abs/0904.2557 .
Causal supermaps context: Chiribella, D'Ariano and Perinotti,
https://arxiv.org/abs/0804.0180 . No derivation of locality,
relativistic gravity, or complete temporal processor claimed.

Replay python control.py; python pulse.py (NumPy, SciPy);
python causal.py. All group and incidence calculations exact;
matrix replay numerical with reported tolerance.

The September 23 report's order-1296 group specifically lives in
PGSp(4,3) and includes a determinant-changing, anti-linear
completion. Our order-1296 point stabilizer lives in Sp(4,3)
before quotienting by the scalar -I, and is not asserted to be
that other group. Its projective symplectic image has order648.
This distinction is necessary when discussing physical Clifford
vs anti-linear transformations.
