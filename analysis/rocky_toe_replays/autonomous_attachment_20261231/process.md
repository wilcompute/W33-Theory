# Charge-selected attachment and an energy-window-selected geometry graph

The previous autonomous work-ledger model had exact reciprocal raw/recovery transport on a supplied figure-eight graph. This pass replaces that graph of eligible geometry events by actual hard-core matter occupation, finite gauge flux and battery capacity constraints. It produces an especially useful new distinction: increasing the conserved energy of a finite-work cell does NOT necessarily open more routes. The physical configuration graph can lose all cycles and split into disconnected sectors, then recover non-Abelian holonomy and winding when the energy shell changes again.

## 1. The local rule generates its own allowed event graph

Use a four-site oriented ring, two hard-core charges with occupations n_i∈{0,1}, sum n_i=2, and ternary electric links E_i∈Z3. The fixed background is b=(1,0,1,0). Impose the exact finite Gauss law

    E_i−E_(i−1) = n_i−b_i mod 3.

For every occupation pattern there are three electric solutions (choose one initial link, propagate Gauss law; consistency is exactly neutrality). Thus the full kinematic gauge-physical space has 6·3=18 configuration labels. This is a finite Z3 electrical comparator; the local charge-hop/flux-shift structure is the usual lattice gauge principle, e.g. [Chandrasekharan and Wiese](https://arxiv.org/abs/hep-lat/9609042). No identification with physical continuum U(1), SU(2) or SU(3) is asserted.

At an oriented bond i→i+1 the only forward charge attachment is

    (n_i,n_(i+1),E_i)=(1,0,e) → (0,1,e−1 mod3).

This is a local occupancy eligibility check, preserves number, and exactly maintains Gauss at the two affected sites. A local bond with other occupation pair is ineligible. The charged particle's new position directly changes which bonds can next attach; no event adjacency list or predefined route is used. Reverse transitions undo both occupancy and flux. The verifier generates the 24 legal oriented forward hop operators by this one rule on all 18 configurations, including winding transitions.

To couple the process memory to actual geometric charge configurations, place one four-level internal memory in this finite four-site cell. For configuration g=(n,E), supply a bright ray b_g determined by charge positions and electric links:

    b_g = normalize[(.42 Σ_i n_i v_i + .17i Σ_i Ecenter_i v_i),1],
    v_i=(1,0,0),(0,1,0),(i,0,1),(0,i,−1).

Here Ecenter is the centered representative (-1,0,1), and the four v_i are explicit local-cell geometric coupling vectors. P_g=I−|b_g><b_g| is its rank-three dark memory. These coefficients/memory-frame directions are supplied constitutive choices, not selected by a deeper physical symmetry or used as numerical fits. This memory couples to all sites and links within a single finite cell; locality at arbitrary extended scale is not yet established.

Assign electric energy Δ e_g with e_g=Σ_i Ecenter_i², bright-memory excitation Δ, and one four-level work battery with energies 0,Δ,2Δ,3Δ. Their total dimensionless energy N=e_g+Q_g+N_B is an exact conserved integer charge, distinct from the Z3 Gauss constraints. A single hop changes electric energy by δ=e_h−e_g∈{-1,0,1}; this change is determined solely by its affected link. Energy transfer is therefore a physical accounting requirement of charge transport inside this supplied model rather than an independent fixed dwell-time cost.

## 2. Charge/work eligibility and reversible attachment

Define the interior shell memory embedding

    F_(g,N) ψ=P_gψ⊗|N−e_g> + Q_gψ⊗|N−e_g−1>.

For N−e_g=1,2,3 this is a full four-dimensional isometry into the charge configuration's physical equal-energy sector. The transition from g to h is enabled only if BOTH source and destination have this interior shell. Equivalently, if the source dark battery label is l=N−e_g, the local link energy change δ requires l and l−δ both in {1,2,3}. Thus the only work eligibility test beyond occupancy/Gauss is whether the work bank has capacity for the electric hop AND the transient bright component. That test depends on local δ and the work register. It does not require arbitrary graph numbering or global energy estimation during evolution.

At a legal oriented bond attach a neutral latch labeled by that bond and execute the raw hop. This changes the occupation and flux to h, with the latch remembering which bond attached. The physical memory operation on the shell is raw identity relocation F_(h,N)F_(g,N)†. Recovery from the attached configuration uses the polar direct rotation T_hg mapping the actual old dark projector to the new one, with lift F_(h,N)T_hg F_(h,N)†. It clears the latch and releases the next eligible completed configuration. An attached latch disables other forward attachments until it is recovered or undone; this models serialization by the shared internal memory. It is a supplied local-cell mutual-exclusion rule, not a proof that arbitrary extended systems require a global arbiter.

We do not use free erasure here. The total Hamiltonian contains both forward attachment/recovery matrix elements and their adjoints. The reverse from a completed h can reattach the matching latch in superposition, and the reverse raw hop restores its entire occupation, flux and origin record. Distinct incoming histories may interfere at a common completed geometry, as for ordinary coherent graph hopping. There is no many-to-one deterministic erasure of classical histories. If all histories need permanently distinguishable classical records, separate record resources would still be required.

For each allowed shell, the exact shell composition is

    F_(h,N)T_hg F_(h,N)† · F_(h,N)F_(g,N)† · F_(g,N)ψ
      = F_(h,N) T_hg ψ.

For old dark ψ, the final memory is in P_h and final battery label is N−e_h. The battery change is EXACTLY e_g−e_h: physically assigned electric work Δ(e_h−e_g) is fully paid or recovered. In contrast to the prior pure geometry cycle, a completed charge hop NEED NOT restore the same battery number, because genuine electric energy has changed. The transient bright occupation at the raw intermediate charges an additional mean battery debit Δ p_bright; coherent recovery refunds exactly that transient debit. Combined charge transport is exact for arbitrary old logical memory states. On a closed configuration-loop the final electric energy is identical, so its battery number returns exactly while its dark logical holonomy can be nontrivial.

Forbidden boundary shells are not artificially assigned a different polar map to make the full gate unitary. Their transition coefficient is zero, i.e. energy availability genuinely changes the allowed exchange graph. The raw and recovery maps are partial isometries; pairing them with their adjoints in the hopping Hamiltonian gives a Hermitian reversible continuous evolution. All assigned Gauss constraints and total energy are preserved.

## 3. Finite work capacity produces reentrant topology and holonomy

We independently generate the admissible graph in each N shell using only the local occupation update and the work test above. Cycle rank is edges minus nodes plus connected components. The exact resulting combinatorics and numerical holonomy data are:

| Total N | Eligible completed configs | Edges | Component sizes | Cycle rank | Max same-matter flux sectors |
|---:|---:|---:|---|---:|---:|
|0|0|0|none|0|0|
|1|1|0|1|0|1|
|2|5|4|5|0|1|
|3|7|8|7|2|2|
|4|10|8|5,5|0|1|
|5|13|16|13|4|3|
|6|11|12|11|2|2|
|7|7|8|7|2|2|
|8|0|0|none|0|0|

The nonmonotonic behavior is particularly important. At N=3 there are two independent graph cycles supporting noncommuting dark memory holonomies (maximal tested fundamental-cycle commutator operator Frobenius norm .375166). Increasing total energy to N=4 produces two disconnected trees of five vertices each. There is no loop holonomy and no ability to change electric flux at identical matter configuration within either component. Raising energy further to N=5 restores connectivity, cycle rank four, noncommuting holonomy (commutator norm .423739), and all three distinct electric flux configurations of some fixed matter occupations. This is an actual finite-capacity kinematic threshold, not a thermal phase transition or infinite-system confinement claim.

The explanation is the finite ledger window: admissible completed configurations satisfy N−3≤e_g≤N−1. As N increases a new high-electric-energy state may enter while low-energy states leave because their battery would overflow. The event connectivity therefore depends on both available energy and finite capacity, and can disappear on increasing nominal energy. This is a substantive contrast to merely assigning a charge sector an energy and assuming all locally conceivable exchanges remain reachable.

## 4. An exact transport/winding invariant independent of the energy model

Consider any sequence of signed nearest-neighbor hops, with integer j_i equal to forward-minus-backward hops across bond i. The occupancy continuity and gauge shift give identically

    n_i(final)−n_i(initial) = j_(i−1)−j_i,
    E_i(final)−E_i(initial) = −j_i mod3.

When the final matter occupation is identical to initial, the first identity forces a spatially constant net circulation j_i=w on every ring bond. Therefore the final electric configuration differs by a uniform -w shift on all four links. Full charge/electric configuration return requires w≡0 mod3, irrespective of energy/work coupling or local memory phase. Returning matter alone does NOT necessarily mean returning the geometry or work ledger. A winding path can change the gauge sector even when all matter positions recur.

The N=4 eligible components prohibit any path between different electric sectors of identical matter. At N=5 the verifier found actual shortest such paths with only four hops (one full unit of signed circulation distributed over the four bonds; each electric link shifts uniformly by one). This is a local-charge-selected mechanism for winding, not an inserted global flux gate. It also illustrates why retaining only matter occupation as the event record would confuse distinct physical geometries.

The exact continuity/winding identity is independently checked on every shortest same-matter different-flux path in these shells; 18 directed examples across N=3,4,5. This shows which finite discrete topological memory can or cannot move under the available work eligibility. It does not claim a continuum electromagnetic photon or a native non-Abelian gauge boson from the abstract Z3 charge.

## 5. Fully constructed autonomous closed Hamiltonian

The actual Hamiltonian has 18 completed charge configurations and 24 possible bond-attachment configurations, the latter carrying the destination charge/electric state and a neutral attachment identifier. With four memory levels and four battery levels this yields a 672-dimensional finite physical matrix (Gauss already exactly reduced). Define H0 to be the diagonal-in-configuration sum of electric, bright and battery energies. Define K as the uniform sum of raw and recovery partial-isometry edge couplings and their adjoints, each constructed from the local occupation/Gauss/work tests above. All operators are time independent. The actual computation verifies

    [H0,K]=0,

with numerical residual 1.78e−15. The Hamiltonian H0+J K therefore generates a closed energy-preserving evolving graph of charge configurations, attachments and memory. The total-energy N=5 invariant dark/ledger bundle has 87 dimensions: 13 completed and 16 attached configurations, times three logical levels.

Direct autonomous evolution in this exact invariant bundle accesses all 13 completed configurations by Jt=1.5. Every completed component is exactly in its dark subspace AND at its appropriate shell battery number N−e_g. Attached components retain the actual bright/electric/battery correlation. For instance at Jt=3, the mean electric energy, battery energy, and transient bright energy are respectively 3.622262Δ, 1.304248Δ, .073489Δ; their sum is exactly 5Δ. This is reciprocal charge work taking place during the autonomous evolution rather than a schedule of externally timed energy corrections.

Reversal of the closed Hamiltonian restores the entire state including attachment amplitudes and battery, because its edge maps are Hermitian-paired; no claim of an irreversible halt or a permanently accumulated event count is made. The graph is not prelisted, but the spatial ring, the local orientation of each bond, shared-cell serialization, bright-state constitutive rule and the work Hamiltonian are supplied. The raw energy-shell lift and the polar recovery are explicit controlled partial isometries, not yet derived from one isolated elementary two-body gauge interaction. That is the remaining microscopic control barrier.

## 6. Repo, primary literature and replay

Repository searches for “gauge attachment eligibility battery”, “ternary Gauss ring four sites two particles” and “energy shell gauge transport fragmentation” identified earlier [local attachment/lock eligibility and recorded fuel paths](https://github.com/wilcompute/W33-Theory/blob/b00d9db67d5435914def7db848f1e7a2e0385e90/analysis/rocky_toe_replays/recursive_records_reciprocal_thresholds_20261229/quiet.md), and existing distinct ternary gauge/cellular models across the project. The immediate prior result was the autonomous dark-memory figure-eight with exact reciprocal work-ledger cancellation on an explicitly supplied geometry network. The new advance is local Gauss/charge/work-generated dynamic eligibility, including nonmonotonic finite-energy-window cycle structure, quantized winding relation, and autonomous battery bookkeeping of true link electric energy. We credit standard gauge hopping and coherent energy-ladder methods ([Åberg](https://arxiv.org/abs/1304.1060)); no priority claim to those known techniques is made.

Replay OPENBLAS_NUM_THREADS=1 python process.py. Enumerates all 18 physical charge/electric configurations and 24 clockwise eligible hop pairs by local checked rule; independently checks nine work-shell graph components and their loop algebra; 56 reciprocal local electric-work tests; exact winding-current identities along 18 independently reconstructed paths; full 672D conserved-generator matrix; 87D invariant work/recovery bundle; actual five-time autonomous energy accounting and configuration reachability. The non-Abelian memory holonomy here belongs to the supplied dark subspace geometry, not the Abelian Z3 gauge group itself; that distinction is essential. No physical lab data, autonomous derivation of the underlying gauge group, continuum photon, gravity or complete TOE claimed.
