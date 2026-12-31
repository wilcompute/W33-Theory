# Interacting E8 Cartan carriers: pair exchange, exact loss transparency and locality hierarchy

Context: master 2affee803c8836acab52efc832e51b5db13b6837 (Life v0.127), whose moving memory result identifies the four-dimensional affine-line code with the E8 Vinberg Cartan in the third exterior power of nine orbitals. The established algebraic identification is discussed by [Gruson and Sam, 2013](https://arxiv.org/abs/1301.5276). The distinction between correctable gates and error-transparent Hamiltonians was developed in [Vy, Wang and Jacobs](https://arxiv.org/abs/1210.8007). Here body order refers to number of fermions acted upon, not Pauli support in a Jordan–Wigner compilation.

## 1. Full continuous internal SU(4) using only pair exchange

Let C be the 84-by-4 isometry of line-direction superpositions in the three-fermion space. Let a_x denote annihilation in orbital x. The previous loss theorem gives C† a_x† a_y C = δ_xy I/3. Since 9×4=36=binom(9,2), the map
\[
D=(\sqrt3 a_0 C,\ldots,\sqrt3 a_8 C)
\]
is a square unitary, not merely an isometry. Each two-particle basis pair has a unique missing point and line direction; D is a signed permutation.

For every Hermitian logical matrix h, define a physical pair operator
\[
B(h)=D(I_9\otimes h)D^\dagger/3.
\]
The second-quantized number-conserving two-body Hamiltonian T(h) is B(h) on N=2, and on N=3 it is the canonical lift T_3(h)=Σ_x a_x† B(h) a_x. Consequently
\[
T_3(h)C=\tfrac13\sum_x a_x^\dagger a_x C h=Ch.
\]
This is an exact *invariant* band, not just projected first-order control. Diagonal h is a sum of nine pair-density terms; each Hermitian off-diagonal elementary generator is 9 physical pair exchanges plus their conjugates. A pair centered about a given missing point switches one direction to another. The script checks all 16 Hermitian basis directions. Arbitrary su4 now requires no finite group sequence or outside-code orbital rotation, though pair interactions and coherence are supplied. G32 orbital gates are still available as finite exact normalizer actions.

## 2. A no-go theorem for an energetically isolated code with at most two-body interactions

For any pair operator B on Λ², the average physical three-particle energy is Tr(B)/12: each pair occurs in exactly seven three-particle determinants. The average code energy is also Tr(B)/12:
\[
\mathrm{Tr}[C^\dagger (\sum_x a_x^\dagger B a_x) C]/4
=\mathrm{Tr}(B)/12,
\]
because Σ_x a_x C C† a_x†=I_36/3. Single-body terms have the same property by the KL identity and uniform full-sector occupation; constants likewise. Hence for **any** number-conserving at-most-two-body H,
\[
\frac{\mathrm{Tr}(P_C H)}4=\frac{\mathrm{Tr}_{N=3} H}{84}.
\]
The complement average equals the same number. All four code states cannot form an invariant isolated lowest band with a positive gap, even allowing nondegenerate logical energies or signed couplings. If the code is a ground eigenspace, the entire sector must have that same ground energy. This does not preclude an approximate dressed code with ancillary modes, or exact codes at the center of a spectrum.

A positive three-body parent does exist. The four physical affine orbital unitaries translating either coordinate or multiplying by its linear character commute in their third exterior powers (Weyl phase cubed is one). The sum of 2I−V−V† has code ground rank four: the two character constraints require each occupied triple to have vector sum zero, i.e. a collinear triple, and translations select the four parallel-class sums. Spectrum 0^4,3^8,6^24,9^32,12^16, gap 3 in coefficient units. It can be normal-ordered as a three-body operator in the physical Fock space, with zero action below N=3. This yields a supplied positive protecting parent compatible with T(h) on the code, not a pair-interaction parent.

## 3. Minimum three-body exact internal loss transparency

Although T_3(h) gives perfect storage-sector dynamics, T_2(h) gives h/3 in the loss syndrome. An unknown loss time produces a random logical rotation: elapsed time before loss contributes h, and after loss contributes h/3. Loss is correctable after free orbital propagation, but is not automatically transparent during pair-controlled internal computation.

For any at-most-two-body Hamiltonian, exact loss transparency with the same target h on the original code and all syndrome blocks would require H_2=D(I_9⊗h+S⊗I_4)D†, allowing an arbitrary syndrome Hamiltonian S independent of logical data. Lifting to N=3 and compressing yields 3h+(Tr S)/3 I; subtracting the overcounted one-body and constant terms changes scalars only, by KL. Thus h=3h modulo scalars forces h scalar. This obstruction assumes exact Markovian Hamiltonian evolution in the code and syndrome with a fixed final decoder, and no extra systems. It allows harmless syndrome mixing; it is not an impossibility theorem about every corrected sequence.

There is an economical exact repair:
\[
\widetilde T(h)=(7-2N)T(h).
\]
Since N commutes with T, this is Hermitian and of body order ≤3 after normal ordering. On N=3 its factor is one and on N=2 its factor is three. It gives h in both sectors, so the logical state continues to evolve correctly after unknown loss time and orbital. It has no claimed useful action on other number sectors.

## 4. Interaction between two carriers: four-body exact, five-body transparent

For distinct carriers A,B with separately conserved particle counts, K=T_A(h)T_B(k) preserves C_A⊗C_B and gives h⊗k. It is a four-body interaction, with finite bounded norm on the specified sectors. For traceless h and k with ±1 eigenvalues, duration π/4 entangles product superpositions into a state of Schmidt values 1/√2,1/√2. Physical full sectors have dimensions 7056 (3,3), 3024 (2,3) and 3024 (3,2); the calculation evolves actual sparse matrices on them.

When either carrier loses one particle K gives logical coupling h⊗k/3. If there is at most one loss in total, exactly repair by
\[
\widetilde K=(13-2(N_A+N_B))K.
\]
The count multiplier is one at total six and three at total five. This has body order ≤5. For one loss *in each* carrier a product of the individual factors is possible but of body order six. This is genuinely entangling and exact under the specified single-loss model; no loss-time readout or feedback is required.

A matching minimum bound for nontrivial exact ET entangling terms: suppose a Hamiltonian of total body order ≤4 conserves both carrier counts and preserves the original product code and individual one-loss subspaces, implementing H_logical there up to syndrome-only terms. Take partial trace over the B logical code against any traceless logical k. Every term with ≤1 B-body vanishes because of KL, hence the surviving physical operator on A has ≤2-body support. Its logical target is the coefficient of k in H_logical. The single-carrier proof above forces that coefficient to be scalar; doing this for all traceless k excludes entanglement. Terms acting only on one carrier do not change the argument. Thus 5 is minimal under these assumptions (not including competing particle-transfer or auxiliary-control constructions). 

## 5. Frame transport while actively interacting

Let W(t) be any prescribed single-particle frame unitary, and Γ_n(W) its action in n-fermion sector. Conjugate the above ET control and parent by Γ(W(t)), and add the actual quadratic frame generator i dΓ(W)/dt Γ(W)†. In the moving frame the dynamics is the fixed-code ET gate, and a single loss transforms covariantly to a linear combination of fixed-frame losses, irrespective of its time. Therefore final recovery in the destination frame still returns the desired logical operation. Independent W_A,W_B work identically for the interacting ET Hamiltonian. A computed moving frame uses a nontrivial continuous off-diagonal orbital hopping plus simultaneous logical X control, testing five loss times on all nine orbitals. The proof extends to independent link frames on the two-carrier product. A physical implementation of the frame schedule and interaction couplings remains supplied.

## Replay and scope

Run `OPENBLAS_NUM_THREADS=1 python matter.py`. The 16 exact invariant pair controls have max residual 1.11e−16. The trace obstruction was checked on 50 arbitrary Hermitian pair operators (8.88e−16). Single-carrier ET 54 unknown-mode/time tests max residual 1.67e−16; unrepaired comparator .2969. Full two-carrier ET 90 tests max 6.21e−17; unrepaired comparator .15415. Moving frame 45 tests max 1.67e−16. The algebraic proofs, rather than sampling, cover arbitrary times, complex linear loss superpositions and arbitrary selected logical Hamiltonians. These are optimal body-order theorems only in the explicit fixed-code separately-number-conserving architecture. Real spatial range, synthetic pair matrix elements, conversion among carriers and field dynamics, many-body loss recovery, imperfect pulses and ancillary-mediated low-body implementation are still open. No particle masses or Standard Model gauge interaction have been derived from this operator algebra.
