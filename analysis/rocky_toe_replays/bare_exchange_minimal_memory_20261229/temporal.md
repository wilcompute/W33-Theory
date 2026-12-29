# Stabilizer tableau compiler and exact minimum persistent memory census

Prior one-slot classification established 3,875,689 deterministic four-qutrit stabilizer combs with legs external X,Y and slot A,B. Normalized Choi state obeys Tr_Y rho= rho_XA⊗I_B/3 and Tr_A rho_XA=I_X/3. Here we minimize persistent memory over *all* causal realizations, including dissipative ones, not just coherent prechannel purification. Memory includes any persistent classical register or shared correlation across the slot; no free pre-established resources bridging the cut.

## Canonical tableau across the temporal cut

Let L=XA and R=BY, S the stabilizer subspace of rank r. Local stabilizers S_L and S_R have ranks k,l; first map their independent commuting tuples to fixed local Z coordinates by local symplectic Clifford reduction. On the remaining modes, quotient by these local stabilizers. Correlation generators project injectively to both sides (otherwise there would be another local stabilizer). Let m=r−k−l be their count. Restrict the alternating form to their left projections; it has rank 2e and radical dimension c=m−2e. Symplectic Gram–Schmidt on these projections gives e hyperbolic pairs plus c radical generators; the right pairings have opposite sign because S is isotropic. Extend these to full local symplectic frames. This gives local Clifford normal form of the density operator:
- e maximally entangled qutrit pairs across L,R;
- c perfectly correlated classical trit pairs (each uniform diagonal over |j,j>);
- fixed local stabilizer factors and unrelated local maximally mixed factors.

Signs of the chosen independent generators are corrected by local Weyl operators and can be incorporated into the compiler. No generic non-Clifford rotations are needed for this decomposition. The local frames can mix X and A in the intermediate *Choi tableau*; they are not prescribed literal gates on an inaccessible reference. The actual channel circuit synthesis below handles that distinction. The elementary finite-field Clifford arithmetic and one/two-qudit decompositions are standard ([Hostens, Dehaene, De Moor](https://arxiv.org/abs/quant-ph/0408190)).

## Exact memory theorem

Minimum persistent Hilbert dimension is 3^(e+c).

Lower bound: measure c classical labels on the left before the post-step; right can distinguish the same labels perfectly. The later B input/reference is independent of earlier memory, so a future measurement is a POVM on M. The 3^c memory states conditioned on these outcomes require disjoint orthogonal supports. Within every sector the final left-right state still has e EPR pairs; creation from the pre-step, memory transmission, then post-step cannot increase Schmidt number. Each memory support thus has dimension at least 3^e. Summing the disjoint support dimensions proves the bound.

Upper and compiler:
1. Construct the pre Choi stabilizer state on XA,M by replacing each right EPR half with a memory mode, each right classical label with a memory mode, retaining the left local factors (including local maximally mixed modes) and inverting the left tableau frame. Trace on M gives rho_XA, whose X marginal is I/3. It is therefore a valid prechannel Choi operator.
2. Build a channel Q:M→BY from the memory by retaining the e quantum modes, dephasing the c classical modes in their label basis, preparing the fixed/mixed right local factors, and applying the inverse right tableau frame. Link with the pre Choi reproduces the full rho. The causal equation Tr_Y rho=rho_XA⊗I_B/3 implies Tr_Y Q(σ)=Tr(σ) I_B/3 on every quantum matrix element within each classical diagonal block: the left EPR matrix units and classical labels are linearly independent. Off-diagonal classical blocks are killed by definition of Q, so the identity holds for all σ. The normalized Choi of Q on M_ref,B,Y is a stabilizer state and has M_ref B marginal I_(M_ref B)/(3 dim M). Reinterpret it as the Choi operator of the valid postchannel M B→Y. Hence the physical memory cost is exactly 3^(e+c), not just an abstract bipartite-state factorization.
3. To compile either pre/post Choi stabilizer state to primitive circuitry, map its independent commuting generators to local Z by symplectic tableau operations, purify every remaining maximally mixed mode with an ancillary Bell pair, and invert that tableau. The resulting pure stabilizer Choi state has exactly a maximally mixed input marginal. Apply bipartite tableau reduction between the input reference and all output/purification modes: all input modes are paired with Bell halves, the remaining output modes are fixed pure stabilizers. Transpose the input-local Clifford through its Bell pairs to obtain a physical input Clifford, append the fixed output ancillas, apply the output Clifford, and discard the purification modes. Symplectic frames and signs determine the Clifford; elementary Fourier, SUM, quadratic phase, scaling and Pauli corrections generate it. One may use the published modular elimination decomposition or, less efficiently but finitely, enumerate the finite Clifford tableau group until the target is found. Thus the argument constructs actual stabilizer pre/post circuits for arbitrary admissible tableau, not just abstract post existence. Memories e,c are retained across the call; local disposable ancillas need not be retained.

The verifier independently links all 20 canonical (e,c,k,l) patterns fitting two local qutrits: in integer Pauli coordinates the connecting Bell trace keeps precisely the opposite-transposed memory labels, recovering the intended EPR/classical/local correlations. Some canonical patterns are not themselves causal combs in those raw coordinates; the link verification establishes the factorization, and the exact causal trace argument ensures admissible pre/post after undoing frames.

## Census for the complete one-slot subclass

In prior counting, K=S∩{Y=0} has dimension k and residual W_XA=K^⊥/K dimension 4−2k; S/K is graph of target map into W_XA⊕B over Y-projected domain of dimension t. The projection w of that map onto W_XA has rank m: its kernel consists exactly of surviving right-only stabilizers (rank l=t−m). For t≤2 the rank of the alternating form on its image equals 2e, with e=1 precisely when its two projected vectors have nonzero symplectic product. Hence memory exponent e+c=m−e. Enumerate residual pairing choices with these labels and multiply by K's 1,36,24 choices and 3^(k+t) characters. Exact arithmetic over 538083 residual vector pairs gives:

    stabilizer rank     dimension 1     dimension 3     dimension 9
    0                   1               0               0
    1                   216             8640            0
    2                   12096           1270512         414720
    3                   46656           2076192         0
    4                   46656           0               0
    TOTAL               105625          3355344         414720

The memoryless total 105625=325² is exactly the Cartesian product of the original single-qutrit stabilizer channels before and after. No pure comb needs memory; only rank-two combs require nine dimensions, arising from two independent commuting classical record coordinates, not two EPR pairs. This is a sharp minimum resource census for this specifically defined causal stabilizer subclass, not a universal classification of arbitrary higher-order quantum dynamics or an autonomous scheduling mechanism.

Run node dec29i_temporal.js. Exact quotient enumeration and canonical link tests succeeded. Current master comparison checked and prior causal W33 work used; no new physical claim from matching counts.

