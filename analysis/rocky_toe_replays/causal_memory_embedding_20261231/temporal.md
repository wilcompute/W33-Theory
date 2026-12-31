# Odd-qutrit causal incidence: all-rank comb tower and temporal quantum-memory census

Baseline cfe6f957 (parallel work and preceding causal reference/temporal support investigations). The W(3,3) geometry is the commutation geometry of two qutrit Pauli factors, but treating those factors as the input and output of one qutrit imposes a causal condition not present on arbitrary two-qutrit states. We now characterize every stabilizer Choi comb with equally sized qutrit input/output slots, rather than assume a two-qutrit stabilizer Choi label defines a possible process. Primary sources: Chiribella–D'Ariano–Perinotti quantum networks and recursive comb trace condition (https://arxiv.org/abs/0904.4483); process-tensor context (https://doi.org/10.1103/PRXQuantum.2.030201); qudit stabilizer entanglement structure (https://doi.org/10.1103/PhysRevA.84.052306). The specific incidence filtration, closed extension counts and classical-memory equivalence in this restricted class are derived below.

## 1. Exact causal filtration

Let n slots have input I_j and output O_j, each dimension 3. A normalized deterministic comb Choi state J_n on the 2n qutrit factors satisfies positivity and the recursive constraints

    Tr_(O_j) J_j = J_(j-1) tensor I_(I_j)/3,

where J_j is the reduced Choi state on the first j slots. These are the standard characterization of a causally ordered channel on the n inputs/outputs, with later inputs unable to signal to earlier outputs. Such a comb can be implemented by sequential interactions of the qutrit with a memory, not necessarily by one memoryless qutrit. The trace equation fixes which factors are inputs and which outputs.

Write V=(F_3^2)^(2n), one 2-dimensional symplectic Pauli label space for each I/O factor, with total alternating form omega. For an isotropic linear subspace L<=V and character chi, the normalized stabilizer Choi candidate is

    J_n = 3^(-2n) sum_{v in L} chi(v) W_v.

It is positive (normalized scaled projector) of rank 3^(2n-dim L). Define L_j=L intersect V_(first j slots), with later labels zero, and L_0=0. Reduction to prefix j keeps precisely L_j by the trace orthogonality of Pauli operators. The exact necessary and sufficient comb criterion is

    ker(proj_(O_j) | L_j) = L_(j-1)     for every j.

Indeed tracing O_j retains precisely vectors with O_j=0. For the causal trace condition they cannot carry a nonzero label on I_j, and their remaining coefficients must be exactly those of L_(j-1). Pauli basis independence proves both directions, and the character restriction is automatic. Hence increments r_j=dim L_j-dim L_(j-1) are at most 2. The rank law is

    rank(J_j) = 3^k_j,  k_j = 2j-dim L_j = sum_{a<=j}(2-r_a).

The prefix rank is monotone. Isometric implementation can retain a purification memory of this rank at each cut; a given implementation may discard parts, and this rank is **not** asserted the minimum active quantum memory when disposable or classical environments are allowed. For any comb, not only stabilizer, global rank-one and all equal I/O dimensions imply every prefix rank one: the rank of tracing the last output of a pure state is at most 3, whereas the recursion makes it 3 rank(J_(n-1)). Recursion and purity then force a tensor product of pure slot Choi states, hence a sequence of unitaries. Thus a *pure* temporally entangled deterministic Choi state of just these equal qutrit I/O factors is impossible. This does not exclude a pure enlarged joint state containing coherent memory.

## 2. W33 causal subgeometry

At one slot W33 has 40 projective Pauli points and 40 isotropic projective lines (two-dimensional maximal commuting subspaces). A point on the input-only factor is forbidden; there are 4. The other 36 are admitted (4 output-only and 32 with both input and output nonzero). A whole Lagrangian line is causal iff it projects bijectively onto the output phase plane. It is then the graph of an anti-symplectic isomorphism from output to input. There are |SL(2,3)|=24 such maps, determinant -1; the 9 independent characters per map yield 216 pure stabilizer unitary Choi states, matching single-qutrit projective Clifford count. The other 16 Lagrangian lines are not causal unitary Choi states.

Each of the 32 mixed points lies on exactly 3 allowed lines. Each of the 4 output-only points lies on no allowed pure line (an invertible graph has no vanishing input for nonzero output). They are still valid rank-3 channels, e.g. overwrite/dephase comparators. In all, the one-slot causal stabilizer geometry has 61 isotropic subspaces including zero and 325 character-labelled states. The W33 spatial commutation relation survives, but its temporal use is restricted by the causal boundary.

## 3. General comb extension census

Suppose a causal prefix L_(j-1) has dimension l and rank exponent k=2(j-1)-l. The symplectic quotient K=L_(j-1)^perp/L_(j-1) has dimension 2k, the logical symplectic space of the remaining mixed prefix. Any isotropic extension must lie in the prior orthogonal space plus new I/O spaces. After quotient by the prior L, causality requires its projection onto the output plane to be injective, so it is a graph of a linear mapping from some subspace U<=O_j into K direct sum I_j. The graph's isotropy imposes pullback form -omega_O.

There are precisely the following geometry extension counts by increment:

    r=0: 1.
    r=1: 4 * 3^(2k+2).
    r=2: (3^(2k+2)-1) * 3^(2k+1).

For a one-dimensional output subspace, choose one of its four projective lines and an arbitrary image of a fixed basis vector. For the whole output plane choose two ordered images a,b in the symplectic target K+I: a is nonzero and omega(a,b)=-1 has 3^(2k+1) solutions. A graph in this quotient determines exactly one extension in the original space by inverse image, so there is no lift overcount. It changes rank exponent k to k+2-r. Each old stabilizer character admits precisely 3^r new character extensions.

This gives an exact positive-integer transfer recurrence for each rank exponent, starting with a single empty comb. Some totals:

   n    isotropic geometries                  character-labelled processes
   1                       61                                         325
   2                  270,745                                   3,875,689
   3               77,699,688,469                           3,915,224,909,677

The rank-one geometry count is exactly 24^n (all r_j=2 and k_j=0). The code evaluates the recurrence through eight slots without enumerating the huge spaces. The count is not all quantum combs; it is the finite stabilizer subfamily.

## 4. Exact affine hull and minimal coordinate basis

The latest active slot of a nonzero Pauli vector v is the last j carrying any nonzero I/O label. The causal trace equations permit precisely those expectation coefficients whose latest active slot has nonzero **output** label. Every word with latest output zero and latest input nonzero must have zero coefficient, and nothing else is forced to vanish by the linear trace equations.

The number of real affine directions is therefore

    dim_aff(n)=72 sum_{j=0}^{n-1} 81^j = (9/10)(81^n-1).

Indeed the latest nonzero output has 8 choices, its input 9 choices and all earlier slots have 81 choices each. Complex Pauli pairs +/-v give two real Hermitian coordinates. Every allowed direction is actually achieved in the affine span of causal stabilizer Choi states: the one-generator subspace L=<v> obeys the causal filtration; its three normalized character projectors average to the full maximally mixed comb, and two span the Hermitian real/imaginary directions relative to that average. Consequently the causal stabilizer states span exactly the entire deterministic-comb affine hull, not just a Clifford-diagonal slice. The minimal affine basis has one uniform state plus two suitable character states per admissible projective point. This is a Choi coordinate dimension/basis theorem, not a claim that a particular laboratory instrument measures each coefficient in one trial.

At n=1,2,3 the dimensions are 72, 5904, 478296. The corresponding projective point counts are 36, 2952, 239148. The one-slot point deletion is precisely the first level of the causal tower; at higher orders the forbidden directions cannot be inferred by treating W33 factors as independent simultaneous qutrits.

## 5. Exact temporal Bell-factor and quantum-memory witness

For any cut separating slots A (earlier) and B (later), restrict each Pauli label to the earlier factors. On L define the alternating form

    Q(v,w)=omega_A(v_A,w_A).

Global isotropy implies omega_B(v_B,w_B)=-Q(v,w). Let rank(Q)=2e. Pick symplectic basis pairs of the nondegenerate part of Q. By local Clifford changes of basis on the Choi factors of A and B, each such pair becomes matched Bell stabilizers (for example X_A X_B and Z_A Z_B^-1). Subtract those pairs from the other linear generators to make their local projections symplectically orthogonal to them. The corresponding Bell qutrit pairs then factor completely from the rest of the stabilized density matrix. The remaining restrictions all commute (both A and B), so its stabilizer state is diagonal in local common eigenspaces and is separable across A|B. Character phases merely select local Bell eigenvalues removable by Pauli relabeling.

Thus the exact temporal Choi state contains e Bell qutrit factors across that cut after local Clifford transformations and a separable remainder. Its partial transpose trace norm is exactly 3^e, and log-negativity=e log 3. Local Clifford here is a Choi-state normal form/tomographic invariant, not necessarily an admissible time-local physical operation on I/O slots. A classical memory implementation cannot yield these Bell factors, since conditional paths produce a sum of product Choi operators at the cut. More generally a quantum communication memory of dimension q across the cut (plus arbitrary classical records, but no uncounted pre-shared cross-cut quantum resources) supports Schmidt number at most q: pure components factor through that q-dimensional index. Hence q>=3^e. This is a coherent-memory lower bound, not the prefix purification rank. The latter may be larger. Since L_A is in the radical of Q, rank(Q)<=min(2k_A,dim L-dim L_A).

For **two slots** the converse is exact in the stabilizer class: e=0 implies a classical-memory realization, not just separability. When e=0 the local projected Pauli sets commute. Resolve the first slot into orthogonal joint eigenspace projectors Pi_alpha for its projected Pauli group. The Choi state has a decomposition

    J = sum_alpha p_alpha tau_(A,alpha) tensor tau_(B,alpha),

with tau_A,alpha the normalized mutually orthogonal projectors and tau_B,alpha positive normalized conditional states. The comb constraint Tr_(O2) J=J_A tensor I_(I2)/3 and orthogonality force Tr_(O2) tau_(B,alpha)=I_(I2)/3 for every nonzero probability. The first factors p_alpha tau_A,alpha form a valid CP instrument (positive; sum a TP channel, hence each subchannel trace-nonincreasing). Store its classical outcome and run the selected conditional second-slot channel. Thus zero Q is sufficient and necessary for implementability with classical memory in this two-slot stabilizer class. This equivalence is not claimed for arbitrary separable combs, which may fail conditional-instrument constraints, nor for arbitrary multi-cut classical-memory constraints.

## 6. Two-slot exact memory census

At the first prefix the possible rank exponents k are 2,1,0 with geometry counts 1,36,24. An entangled two-slot Choi requires second increment r=2; r=0/1 gives no alternating pair. For r=2 parameterize image pair a,b in K+I_2 as in section 3, and classify by lambda=omega_K(a_K,b_K) in F3. For a symplectic space of dimension 2m, the count of ordered pairs with form value x is

    N_m(x) = (3^(2m)-1)3^(2m-1) + delta_(x,0) 3^(2m)    (m>0);
    N_0(x) = delta_(x,0).

Thus the exact number of extension pairs at lambda is N_k(lambda) N_1(-1-lambda). They have e=0 if lambda=0 and e=1 otherwise, by the local restriction form and the radical containing L_1. For k=0,1,2 respectively the triples of extension counts are (24,0,0), (792,576,792), (53784,51840,71280). Summing over prefixes and all increments gives

    total causal stabilizer geometries, two slots:       270,745
    require quantum memory:                              172,368
    admit classical memory:                               98,377
    character-labelled total:                          3,875,689
    character-labelled quantum memory:                 2,437,776

Every one of the 172,368 quantum-memory subspaces (including all its characters) has an exact temporal Bell qutrit factor across the cut, not just a statistical correlation. The fraction here is an unweighted finite census, not a statement about typical physical dynamics or a distribution of real processes.

## 7. Replay and limits

OPENBLAS_NUM_THREADS=1 python temporal.py writes temporal.json. It explicitly enumerates 40 W33 points/40 Lagrangians, verifies admissible pure lines and mixed point incidence, independently enumerates 531,441 raw ordered pairs in the largest quotient form test (729x729) plus smaller ranks, checks all Pauli words through three slots for the affine count (and causal span criterion on n<=2), executes 72 explicit four-qutrit 81x81 Choi density controls with different rank and increments, with TP residual 5.74e-17, eigenvalue residual 4.45e-16, and negativity trace-norm residual 1.07e-14. The rank and count identities are algebraic; the matrix controls are double precision. The dynamic recurrence has no per-subspace enumeration for n>1.

This result directly sharpens the single-qutrit input/output interpretation of W33: causal subgeometry differs from unrestricted two-qutrit commutation geometry; temporal Bell structure requires a memory resource, and is incompatible with a pure equal-input/output-slot deterministic comb. It does not derive autonomous time or the memory dynamics from W33. To use it as an intervention experiment, one would reconstruct or test the causal Choi Pauli coefficients (e.g. via informationally complete interventions) and detect the two local noncommuting restrictions. The exact geometry supplies a finite design space for such tests, not a proof of the one-photon hypothesis or a completed TOE.
