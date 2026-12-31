# Quiet coherent heirs: optimal local energy spreading, Pascal capacity and causal exchange

Baseline d3226da (gapless patch birth, Life v0.86), 9c701d2 (Pass13156: endings can preserve all witness information but the new heirs are loud; quiet births demonstrated in two worlds), and parallel reservation cfe6f95 (quiet heirs, prices of memory, neighbors-only birth). Previous quiet-birth theorem gave a volume-uniform approximation for the vacuum of a growing 3D massless harmonic graph. Now we give an independent exact, number-conserving record operation that keeps the information of an ended oscillator while making every recipient as quiet as possible under stated resource constraints. It also yields a sharp Pascal law for collective memory. This is a controlled oscillator memory bank, not an assumption that physical geometry already contains blank degenerate-energy cells.

## 1. Exact universal quiet-heir bound and saturating code

Use M identical oscillator modes of frequency omega, Hamiltonian H=omega sum N_i (subtract fixed vacuum energy, hbar=1). Initially one mode contains arbitrary state rho, possibly entangled with the world/reference, and M-1 modes are blank vacua. Define nbar=Tr(rho N) finite and p_exc=1-<0|rho|0>. Consider any unitary commuting with total N followed by no trace-out. Number conservation preserves both total mean occupation and the global vacuum probability, since its number-zero sector is one-dimensional. Therefore every such encoder satisfies

max_i <N_i> >= nbar/M,
max_i Pr(N_i>0) >= p_exc/M.

The first is the pigeonhole bound; the second follows from sum_i 1_{N_i>0} >= I-|vac><vac| as commuting operator projectors. These bounds are simultaneously sharp for every input state, including arbitrary coherences and purifying witnesses.

Define |n;i> as the Fock state with all n>=1 quanta at site i and none elsewhere. The packet encoder is the isometry

V|0>=|vac>,     V|n>= (1/sqrt(M)) sum_i |n;i>   (n>=1).

It saturates both local bounds exactly: each local mean is nbar/M and local nonvacuum probability p_exc/M. Orthogonal Fock labels, including their complex superpositions, are preserved globally. In particular the reduced world/reference state is unchanged, not merely its entropy. The result spreads excitation rather than erases or cools it: total excess energy remains omega*nbar, and all local reduced vacuum fidelities (squared convention) are 1-p_exc/M. With p_exc>0 an exactly quiet vacuum at every site is incompatible with information conservation under this model.

This is the precise resource tradeoff relevant to a "loud heir": distribute a record among M blank equal-gap modes to approach locally quiet storage. To attain worst local mean <=epsilon_N requires M>=nbar/epsilon_N; to attain local vacuum infidelity <=epsilon_0 requires M>=p_exc/epsilon_0. Both are attained by V. Their meaning is oscillator marginal quietness, not a guarantee that these records' stress tensor is zero or a particular geometric mode is quiet.

## 2. A genuinely local causal implementation with bounded interactions

For an adjacent pair i,j define the bounded Hermitian generator

G_ij=i sum_{n>=1} (|0,n><n,0|-|n,0><0,n|).

Each total-number n>=1 sector contains an independent two-level Pauli-y block acting on the all-at-one-end states; the other Fock basis states are unchanged. These orthogonal blocks give ||G_ij||=1 exactly and [G_ij,N_i+N_j]=0. The local gate exp(-i theta G_ij) rotates |n,0> into cos(theta)|n,0>+sin(theta)|0,n> for **every** n>=1, and fixes |0,0>. It does not measure n, and preserves phases across number sectors. This is a supplied bounded nonlinear interaction, not the ordinary linear-optical beam splitter and not a derivation of the native exchange Hamiltonian.

Choose any rooted spanning tree of the available connected memory graph. Let m_v be the number of vertices in the subtree rooted at v. Starting at the root, if r is the remaining number of vertices to be assigned at v (initially m_v), allocate its child c of size m_c by the angle sin(theta)=sqrt(m_c/r), cos(theta)=sqrt((r-m_c)/r); then replace r by r-m_c. The packet amplitude at v was sqrt(r/M); the gate transfers precisely sqrt(m_c/M) to c and leaves sqrt((r-m_c)/M) at v. Induction from root to leaves gives uniform 1/sqrt(M) at every vertex, simultaneously for all n. An exactly reversed sequence decodes the full quantum oscillator. M-1 gates suffice, the minimum possible for pair-local gates to reach M distinct sites from one supported input.

For a breadth-first tree of height h (maximum graph distance from root), schedule all gates from parents at level d in parallel subrounds, with each parent's children serialized. At most Delta*h layers suffice, where Delta is the maximum number of children. Every layer contains disjoint nearest-neighbor pairs. A finite propagation lower bound is h layers for any local circuit reaching all sites from the root, so the bounded-degree schedule is optimal in asymptotic depth. With coupling g G_ij, each gate takes time <=pi/(2g); no gate changes the free number energy during its application. If a tree is not supplied, a classical neighbor flood can choose BFS predecessors, return subtree counts bottom-up, and distribute angles top-down; this uses local topology and O(M log M) bits on tree edges after graph discovery. Classical control and pulse timing are supplied and consume real resources; this is not intrinsic clock generation.

For a cubic Manhattan ball of radius R, M=(4 R^3+6 R^2+8 R+3)/3 and h=R. Hence local mean and nonvacuum probability scale as R^-3 using M-1 gates and O(R) depth. To attain uniform margin epsilon for fixed record energy needs radius of order epsilon^(-1/3) at bounded storage density, and consequently at least that much causal depth. The actual code also runs on the native W(3,3) incidence graph: construct the 40 normalized F3^4 projective points and 40 isotropic projective lines (four points each) using the symplectic incidence condition. Its connected bipartite degree-four graph gives M=80, height four, 79 gates in at most 16 layers (the implementation uses 13 nonempty layers).

There is a simpler passive Gaussian alternative: replace the block rotations with conventional nearest-neighbor beam splitters, choosing the same single-particle angles. Then a_root^dagger maps to M^(-1/2) sum a_i^dagger. This also gives exact mean nbar/M, exact energy conservation and full coherent reversal, using quadratic interactions. However n excitations distribute multinomially rather than all at a single site. The local nonvacuum probability is 1-sum_n p_n(1-1/M)^n; for a thermal marginal it equals nbar/(M+nbar), generally larger than the optimal packet p_exc/M. Thus the nonlinear bounded generator buys maximum local-vacuum quietness, while the passive Gaussian circuit buys a simpler physical implementation. The optical construction is established linear optics (Reck et al., https://doi.org/10.1103/PhysRevLett.73.58); the packet optimization and causal tree schedule are the specific comparison here.

## 3. Partial record loss and reference fidelity

If a known subset containing fraction f of sites is discarded, the uniform packet state factorizes for n>=1 as

V|n>=sqrt(1-f)|n>_ret|0>_lost + sqrt(f)|0>_ret|n>_lost

under inverse packet decoding separately on each subset, with vacuum unchanged. Hence the reduced retained channel has Kraus operators

K0=|0><0|+sqrt(1-f) sum_{n>=1}|n><n|,
Kn=sqrt(f)|0><n| (n>=1).

For a witnessed record with diagonal number distribution p_n, the exact entanglement fidelity of this decoder is

F_ref=(p0+sqrt(1-f)(1-p0))^2.

This follows from the standard Kraus expression sum_a |Tr(rho K_a)|^2. It is the achieved decoder fidelity, not necessarily the optimal recovery fidelity for arbitrary input codes. The retained mean number is (1-f)nbar. For a code excluding vacuum, the no-loss probability is exactly 1-f and the loss branch is an orthogonal vacuum flag: genuine quantum erasure, with exact conditional recovery. The full code including vacuum cannot perfectly distinguish a lost packet from the valid vacuum branch. No claim of a distance code or universal recovery from a macroscopic loss is made. This connects the record capacity to the usual erasure channel (Bennett, DiVincenzo and Smolin, https://arxiv.org/abs/quant-ph/9701015), not to a classical record of a measurement outcome.

For an illustrative two-mode squeezed witness r=1 (as in Pass13155's independent probes), p0=sech^2(1)=0.41997434, p_exc=tanh^2(1)=0.58002566 and nbar=sinh^2(1)=1.38109785. With M=80 equal blank record modes the exact local mean is 0.01726372 and local nonvacuum probability 0.00725032, while one lost site leaves F_ref=0.99274010. At M=129 (cubic R=4), local mean 0.01070618, local nonvacuum probability 0.00449632 and one-loss F_ref=0.99550000. These are controlled witness numbers, not fits to the random spherical floor experiments.

## 4. Sharp collective Pascal-capacity obstruction

The previous construction encodes **one** arbitrary oscillator record. Suppose instead that k input record modes have sharp total number n>=1. Their symmetric boson sector is D_n=binom(k+n-1,n)-dimensional. Demand number-conserving encoding into M recipient modes on the subspace in which precisely one site is occupied (all n quanta concentrated at that site). This is the subspace saturating the earlier global nonvacuum-count lower bound. It has dimension M.

A lossless isometry exists if and only if D_n<=M (with M>=k to house input and blanks if physically using only the same modes). Moreover the exact minimum achievable *worst-case* maximum local nonvacuum probability is D_n/M. To prove this, let W:C^D_n->C^M be the isometry assigning the logical sector to packet site amplitudes. The compressed projector for site i has rank at most one and largest eigenvalue equal to squared row norm ||W_i||^2. The sum of those norms squared is D_n, so max_i ||W_i||^2>=D_n/M. Take the first D_n columns of the M-dimensional unitary Fourier matrix: all row norms equal D_n/M and its columns are orthonormal, attaining equality. The pure input proportional to a chosen row conjugate attains that site's worst-case probability. A maximally mixed input instead averages to 1/M at each site. The same worst-case energy bound is n omega D_n/M.

Hence maintaining worst-case local loudness <=epsilon in this strict minimal-support collective code requires M>=ceil(D_n/epsilon), and this is sharp. To cover all number sectors 0<=n<=N in one finite-number quantum memory, choose M>=max_{1<=n<=N} D_n and extend each sector's isometry to a unitary (and other sectors arbitrarily). If k>=2 and the input has unbounded number, no finite M suffices with the one-occupied-site constraint. If more than one occupied site is allowed, this obstruction changes. The truth is a specific Pascal information-capacity theorem, not numerology and not a general limitation on unconstrained oscillator storage. The Fourier collective encoding is an existence theorem; the efficient local tree circuit above is only proved for the single-input packet. Universal local synthesis of the collective Fourier encoding is not claimed.

## 5. Total energy cannot be hidden by pure compression

If number conservation is relaxed on the memory subsystem, the minimum total occupation needed to store a D-dimensional record with sorted eigenvalues p_0>=...>=p_{D-1} is obtained by assigning them in descending order to the D lowest Fock energies of M equal-frequency modes. The rearrangement follows by the variational principle for sums of the lowest eigenvalues, or by exchanging any inverted pair. An equally probable D-dimensional witnessed record therefore has minimum average number equal to the average of those D lowest occupation integers. For unequal weights the same sorted assignment minimizes energy.

The infinite TMS distribution p_n=(1-lambda)lambda^n has lambda=tanh^2 r. The number of M-mode Fock states with total number <=q is binom(M+q,q); summing the thermal probability tails gives the unrestricted infimum of total memory occupation

E_min/omega = sum_{j>=1} lambda^{binom(M+j-1,j-1)}.

At M=1 this is lambda/(1-lambda)=nbar. At large M it tends to lambda, not zero, because a unique vacuum cannot hold more than its largest Schmidt weight. The infimum can be approached by finite-rank number truncations, which have vanishing TMS tail; no claim is made that a bijection onto the entire infinite memory Hilbert space extends the original proper input subspace to a unitary. At r=1, M=2 gives E_min/omega=.81784626 rather than conserved 1.38109785; M=8 gives .58745627. Energy-conserving packet storage retains the full original energy, and its local quietness comes from spreading. To realize the lower unrestricted memory energy, the difference has to go somewhere else.

There is a stronger exact obstruction to a reusable energy store. Suppose a fixed initial battery state |b> and a number-conserving total unitary map every number eigenstate |n> to |enc_n>|beta>, where enc_n is a sharp energy omega*k_n memory codeword and the final battery |beta> is the same for all n (required if all coherent logical superpositions are to survive on the memory alone without leaking information). Conservation of the energy characteristic function gives exp(i omega n t)<b|exp(iH_B t)|b>=exp(i omega k_n t)<beta|exp(iH_B t)|beta>. Both battery characteristic functions are nonzero near t=0 by continuity. Comparing any pair n,m forces n-k_n=m-k_m. If vacuum maps to vacuum, k_n=n. This does not require a finite mean battery energy. Hence the sorted compression that changes number by a label-dependent amount cannot be implemented exactly with a fixed final reusable coherent battery while keeping the full reference on the memory only. It needs label-dependent battery correlations (which carry information) or a different supplied energy mechanism. This echoes the phase/energy-reference ambiguity without assuming a classical time counter.

## 6. Reproduction and relation to geometric birth and ending

birth.py constructs W33 in F3^4, tests 13 tree schedules (balls through 377 sites; W33 incidence 80), verifies the local bounded generator and number-conserving two-mode gate on a finite Fock truncation, and runs 72 Kraus fidelity/energy and 72 Fourier-Pascal code cases. The tree amplitude uniformity/reverse protocol residuals are numerical; the count, depth, energy commutator, sharpness and Kraus/Pascal laws follow the exact constructions. No code is pushed directly.

The earlier gapless vacuum patch map and this memory operation can be composed. Reverse the finite patch symplectic construction to detach a coherent oscillator record (an exact inverse regardless of approximation to the target vacuum); then transfer that oscillator state into an equal-frequency blank memory bank by the number-conserving tree code. The record unitary acts only on the detached memory + blanks, so it never changes the remaining world's reduced state even if the record is entangled with it. The patch map itself may use squeezing, hence is not free energy conserving like the record transfer. The combined comparator preserves arbitrary quantum information but does not derive the existence of blanks, local record frequencies, work source for geometry, or an endogenous causal scheduler. The physical question remains how native exchange supplies these resources; the bounds specify separately how local quietness, memory capacity, conservation and causal delay constrain that law.
