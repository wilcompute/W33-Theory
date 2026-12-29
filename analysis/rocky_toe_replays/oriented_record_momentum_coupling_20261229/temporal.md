# A correctable temporal phase clock on the actual collision record

Reviewed parallel 12955c4 collision.md and overlap_shape_gravity/access.py context, plus 1bc7e9d volume-pointer README. The collision theorem already constructs classical environment-assisted reversal, and the GHZ example establishes proper-marginal invisibility of global phase. Here we encode the genuine coherent environment of that same native collision into an erasure-protected logical clock. In contrast to GHZ, its phase is accessible after **any one loss**. We derive exact phase-estimation, discrimination, physical-support and continuous feedback laws. No claim that temporal input/output Choi legs are independent particles from a bare carrier. This implementation explicitly uses extra environment memory; the native collision is supplied.

## W33 temporal channel and protected coherent record

The native collision U|x,j>=|x−2j,x−j> with flat program |+> leads to the isometry

    V|x> = (1/√3) Σ_e |2e−x>|e>.

Tracing the record gives the qutrit channel Phi(E_xy)=Σ_e E_(2e−x,2e−y)/3. In Weyl coordinates Phi(X^uZ^v)=X^(−u) when v=0, else 0. This is a W33 causal rank-three transfer process, an ordinary dephasing channel followed by label reversal. It is EB and has no bare self-entangled carrier at this intermediate time. However the actual environment remains available coherently before tracing. Encode it into three physical qutrits via

    C|e> = (1/√3) Σ_a |a+e,a−e,a>.

This is the standard three-share qutrit erasure code; see [Cleve, Gottesman and Lo](https://arxiv.org/abs/quant-ph/9901025). Given any surviving pair i,j, the coordinates reconstruct both e and the missing coordinate z linearly over F3. A reversible relabeling of the pair into (e,z) decodes the entire record including its coherence with data/reference, leaving an independent maximally mixed z. With only one surviving share, Tr_other C E_ef C†=δ_ef I/3 instead. Thus reducing to any one share and arbitrary data/reference loses all coherent record access. The verifier checks all 27 single-share matrix-unit identities and 243 independent pair cross-trace identities.

On the logical record write a phase gate exp(iθN), N=diag(0,1,2). It has an exact two-share physical representative: diagonal generator with eigenvalue e(x_i,x_j) (integer representative 0,1,2 of the finite-field linear reconstruction). This preserves the code exactly and implements the same logical phase on any selected pair. In contrast every single-share operator compresses to scalar on the code by erasure correction. A Hamiltonian sum of only one-share terms that continuously preserves the code cannot generate a nontrivial logical clock. This does not rule out leakage-mediated pulses or externally controlled geometric paths, which are different dynamics.

## Exact clock information before feedback

Let V_theta=(I⊗exp(iθN))V and optionally encode C on its memory. For ANY data input density rho, including mixed states:

    V†(I⊗N)V = I,
    V†(I⊗N²)V = (5/3)I.

The support projector onto V's image therefore compresses the generator to a scalar. For the output isometric mixed state, the quantum Fisher spectral formula has no in-support offdiagonal transitions; the entire phase information is from generator coupling to the orthogonal complement. Its QFI is exactly 4(Tr rho N²−Tr rho scalar²)=8/3, independently of input purity. For a pure input this is simply four times variance of the uniform record label. Appropriate constant encodings preserve it. Any two memory shares plus data can recover the unencoded joint state, so by data-processing monotonicity QFI after one flagged erasure equals the same 8/3. Any one memory share plus data/reference has phase-independent reduced density and QFI zero. No claim that observing one share or a distant local clock changes instantly.

With the record instead dephased in its e basis before the same phase operation, the phase operation acts trivially and global QFI is zero, even with all record shares accessible. This classical-record dilation nevertheless permits the previously derived classical e-readout and exact feedback recovery of data. Thus physical clock coherence is distinguishable from useful classical error information. The data-only channel immediately after collision is identical in both models, so single-time causal channel geometry alone cannot certify their multi-time processes. Related operational process-memory framework: [Pollock et al.](https://arxiv.org/abs/1801.09811).

For the three discrete ticks theta=2pi*r/3, isometry overlaps are V_r†V_s=delta_rs I: the phase-kicked subspaces are mutually orthogonal independently of unknown data. Hence optimal discrimination success on data+record is 1, and on one accessed memory share+data/reference is exactly 1/3 for equal priors. Decoding from a surviving pair preserves the optimal success. With independent share availability p and erasure flags known, the accessible-clock probability is F(p)=3p²−2p³, giving

    P_success = 1/3 + (2/3) F(p),
    QFI_flagged = (8/3) F(p).

These equalities use optimal measurement on each flagged branch; flag distribution is phase-independent. For concatenated threshold encodings with independent erasures, compose the same F map. This is a protection law for a single logical clock, not replication of unknown states or an entanglement-enhanced scaling from multiple copies.

## Causal feedback physically transfers clock phase

Decode environment coherently, then apply inverse collision U†. At the discrete ticks

    U† (I⊗Z^r) U = Z^r_data ⊗ Z^(−r)_program,

since e=x−j mod3. Output program Z^(−r)|+> is one of three orthogonal Fourier states independently of data. Measuring it identifies r exactly, and applying Z^(−r) to the carrier restores the full unknown input including reference entanglement. This is nondestructive tick readout with explicit coherent-memory access. With one physical memory share or dephased record there is no such phase readout, although classical e-assisted data correction is a separate protocol. The earlier irreversible two-step EB theorem assumes discarded environments; it does not forbid this retained reversible causal network.

For arbitrary continuous phase θ, using integer e labels before inverse gives reduced data channel after tracing program:

    rho_xy → rho_xy · (1/3) Σ_j exp(iθ([x−j]_3−[y−j]_3)).

Diagonal entries unchanged. If x−y=1 mod3 the multiplier is g=(2 exp(iθ)+exp(−2iθ))/3, otherwise for x−y=2 it is conjugate. Thus |g|²=(5+4cos3θ)/9; discrete ticks yield exact unitary phase, intermediate values can reduce coherence by as much as amplitude 1/3. This is an actual causal feedback formula, not a phase inferred from the earlier inaccessible memory region.

## Verification and scope

Run node dec29o_temporal.mjs. Exact cyclotomic checks: single-share privacy 27, surviving-pair decoding 27, pair cross trace 243, inverse-collision phase 27, mutually orthogonal isometry overlaps 81, moments 9, ordinary Weyl channel 9, all eight erasure masks, continuous modular-difference multiplicities 9. Input and environment preparation, phase gate and recovery are physical supplied resources. The logical phase operation is continuously code-preserving with pair support, not generated autonomously by single-body overlap count. Clock/data information is available only where the coherent record is transported and decoded. This is a protected temporal process construction and sharp local-access obstruction, not literal unassisted photon self-entanglement, gravitational dynamics, or fundamental time selection.

