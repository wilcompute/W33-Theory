# Exact 99-pulse signed K7 processor with a protected two-level energy ledger

This extends Life v0.35, commit f0c22107, in particular analysis/rocky_toe_replays/pascal_signed_flag_dynamics_20261229/temporal.md and pascal_flag_geometry.md; the incoming d6a4a69 reservation does not alter this actuator. The signed metric kinetic target remains the supplied equal-magnitude signed Laplacian, not a derivation of physical gravity. The previous pass supplied a four-qutrit seven-label code and Lie controllability; this pass constructs an explicit compiler and a new exact fixed-energy encoding that corrects *loss of its work register itself*, as well as one flag-share loss. Related established results: Knill and Laflamme, https://arxiv.org/abs/quant-ph/9604034; Åberg's energy-conserving shift construction, https://arxiv.org/abs/1304.1060; clock-driven thermal engine shift coupling, https://doi.org/10.1088/1367-2630/17/4/045027 . The fixed-total-energy protected finite register is a different construction from borrowing a wide phase reference and discarding it.

## 1. Exact native pair pulses, not just Lie closure

Use the code C|x,y> = 3^(-1/2) Σ_a |a,a+x,a+y,a+x+y>, labels z=3x+y. Delete z=0,1, leaving seven labels 2,...,8. The three intact native triangles are (3,4,5), (6,7,8), (2,5,8). Each has cycle shift T realized by one physical pair, via a conditional stabilizer-normalizer shift; its adjacency T+T† is available. Each logical rank-one projector P_z uses the prior four pair-difference indicators minus identity, divided by three, giving a two-local diagonal sum. The replay explicitly reconstructs these operators on the full 81-dimensional physical flag space.

For edge a,b in a native triangle abc, write X_ab=|a><b|+|b><a|. Let H=T+T†+P_c, D_c=exp(-iπP_c). On the retained code, H=A+B and D_c H D_c=A-B, where A=X_ab+P_c and B=X_ac+X_bc. These commute: B couples the symmetric |a+b> direction and |c>, both eigenvalue +1 of A. Hence exactly

    exp(-it X_ab) = exp(+it P_c) exp(-it H/2) D_c exp(-it H/2) D_c.

This uses five pulse groups, each a simultaneous sum of available at-most-two-share Hamiltonians or its negative; code invariance holds throughout each ideal pulse. This is not a claim that arbitrary disjoint hardware gates can be applied simultaneously. A swap uses one additional diagonal exp(iπ(P_a+P_b)/2). For a non-native pair, route one endpoint by swaps along a shortest native graph path, apply its edge rotation, and undo the swaps. All 21 signed-graph pair rotations were explicitly compiled on the 81-dimensional physical space and verified against their intended logical matrices; maximum error 4.45e-16. Nine native edges require 5 groups, eight distance-two edges 17 groups, four distance-three edges 29 groups. Whole-graph first-order slices need 298 groups counting a diagonal-group pulse. A symmetric product approximation at t=.2 gives errors .112479, .0300821, .00764094, .00191767, .000479881, .000119999 for 1,2,4,8,16,32 slices, respectively; last entanglement fidelity .999999996281. This numerical comparator is now superseded by the exact spectral compiler below.

## 2. A 99-group exact full signed-graph evolution

Choose logical flag label 2 as centre. The signed Laplacian L has eigenvalues 0 on the uniform vector u=(1,...,1)/sqrt(7); -7 on the centre contrast v=(6,-1,...,-1)/sqrt(42); and +5 on the five-dimensional complement. Rather than Trotterize 21 simultaneous edges, diagonalize only the two exceptional vectors.

A native real planar Givens rotation R_ab(theta) is obtained by conjugating exp(-i theta X_ab) with exp(-iπ P_a/2), giving seven groups. On the graph's spanning tree rooted at label 2, eliminate the uniform vector by six Givens rotations: (5,3), (5,4), (8,6), (8,7), (2,5), (2,8), angle -atan2(leaf amplitude, parent amplitude). The transformed volume vector has support only on labels 5,8; one additional native rotation (5,8) eliminates it onto label 5. Let V be the resulting seven-rotation product. Then V u=|2>, V v=±|5>, and

    exp(-itL)=V† exp(-it[-7 P_5+5(I-P_2-P_5)]) V.

This is an exact identity for every time t, with 7*7*2+1=99 pulse groups (not claimed minimal; individual two-local term counts are larger). Actual full physical matrices for t=.02,.2,1,3,10 give max spectral error 1.06e-14. The entire ideal compiler never leaves the retained seven-state code. The time and coupling are supplied external controls, and the signed negative mode is not a stable unconstrained ground state.

## 3. A surprising energy assignment repairs the work-ledger erasure itself

Let each physical qutrit have a nondegenerate spectrum {0,1,2} in common energy units. Its assignment to computational symbols is allowed to differ by site. The explicit assignment

    E_0=(0,1,2), E_1=(0,2,1), E_2=(0,2,1), E_3=(0,1,2)

gives total physical energies {3,3,6} over the three gauge words of *every* retained flag z=2,...,8. Excluded label 0 has energies {0,6,6}; excluded label 1 happens to share the common retained histogram. Introduce just one work qubit with energies {0,3}, total energy 6, and define

    C_E |z> = 3^(-1/2) Σ_a |v(a,z)> |6-E(v(a,z))>_W.

This is an isometry into a fixed eigenvalue of the additive total energy. Its work marginal is diag(1/3,2/3), independent of z, including all off-diagonal logical matrix units being erased. A physical flag-site marginal is still I/3, because the other three flag sites alone fix the affine word. Hence every one of the five individual components (four qutrits or the work qubit) is exactly erasure-correctable. This is not an extra supplied infinite phase battery: the only work degree is a retained, encoded qubit with its given splitting. Neither a free preparation procedure nor exact correction of arbitrary unlocated errors follows.

The assignment is not universal but has nontrivial discrete solutions. Enumerated 6^4=1296 per-site permutations of the local energy labels and all 18 axial two-label deletions, 23,328 tests. Exactly 432 assignment/deletion pairs produce the common gauge-energy histogram on all seven retained labels, of which 216 have {3,3,6} and 216 have {2,5,5}. Exactly 24 safe permutations occur for our fixed deletion. This proves existence by construction and an exact census for this prescribed alphabet, not a general uniqueness theorem. In particular, two different ledger energy values suffice; one energy value cannot represent these tested safe histograms. General optimization over arbitrary qutrit spectra was not attempted.

## 4. Exact energy conservation of the compiled controls

For any local physical flag Hamiltonian H = Σ_ij H_ij |i><j|, lift each transition to an energy-conserving transition with the work system:

    H_E = Σ_ij H_ij |i><j| ⊗ Σ_{w in {0,3}, w+E_j-E_i in {0,3}} |w+E_j-E_i><w|.

This is Hermitian and commutes with total E. A native two-flag term acquires at most one additional work-qubit support (diagonals do not need it). Let J map all physical words with energy 3 or 6 to their corresponding word and work basis in energy 6. Because H preserves the seven-state code, H C has support only on these words, and H_E C_E = J H C exactly. Thus exp(-it H_E) C_E = C_E U_logical(t), even though the full fixed-energy sector excludes other physical energies. Linear combinations preserve this intertwining. The replay explicitly constructs all three native triangle adjacencies and seven rank-one diagonal operators on the enlarged 162-dimensional space, verifies Hermiticity and energy conservation, and finds zero intertwining residual for all ten matrices (834 total nonzero entries counted). It follows the exact 99-group graph compiler applies unchanged in this dressed encoding, maintaining five-component single-erasure protection at every continuous pulse.

The work qubit is part of the quantum encoding, not a disposable energy register. Its marginal stays fixed, but correlations are used. No fresh battery coherence or increasing work ladder is needed for repeated ideal encoded operations. This does not implement an arbitrary *bare-carrier* energy-changing gate with a two-level battery. A degenerate-energy carrier can be controlled as in the previous three-body probe using diagonal flag projectors, keeping flag and work erasure protection. If carrier levels are also {0,1,2}, one may lift the joint flag-plus-carrier Hamiltonian in total energy 8 with work energies 0,...,5 (flags 3/6, carrier 0/1/2), introducing a larger retained work register and possible loss of carrier energy coherence upon work erasure. No claim that the two-level work code protects an arbitrary nondegenerate carrier probe.

## 5. Recovery and quantitative fault limits

Exact matrix-unit cross traces on all five losses give 1,960 integer comparisons. For a lost flag, the remaining three flag coordinates recover (a,z) and hence the erased digit and logical label; a reversible relabeling maps surviving codewords to |z>|erased digit>, separating an input-independent uniform gauge mixture. For a lost work qubit, order the three surviving gauge words by their energy and an arbitrary fixed within-energy ordering, then relabel each word to |z>|gauge index>. The work-erased density is the logical density tensor a fixed gauge density (one E=6 component and a coherent pair of E=3 components). Both recoveries have an explicit inverse isometry; 105 surviving-word relabelings checked. Restoring encoded flags and work then uses a supplied preparation of the lost resource/gauge state. This is exact information recovery, not yet a gate-by-gate energy-conserving recovery circuit.

With ideal projection onto the complete dressed code, enumerate generalized Pauli errors using qutrit Weyls and qubit Paulis. Of all 35 nonidentity one-component errors, 34 reject, and work Z has exact scalar compression -I/3 (acceptance probability 1/9, no logical error). Of 384 distinct weight-two flag-only faults, 264 reject and 120 have nonscalar compression; of 96 flag+work faults, 88 reject and eight have nonscalar compression. In particular a native lifted pulse has up to three-body support and one fault there can cause multiple-component error; full circuit-level fault tolerance is NOT established. There are no claims of leakage-safe noisy syndrome extraction, independent work-free reset, nor of physical implementation. It is a constructive, energy-accounted, exactly compilable and erasure-protected signed seven-flag processor.

Replay: OPENBLAS_NUM_THREADS=1 python control.py (NumPy/SciPy). Exact integer tests cover the energy assignment and erasure matrices; operator compiler and Pauli compression numerical residuals are in control.json. All replay computations executed.

