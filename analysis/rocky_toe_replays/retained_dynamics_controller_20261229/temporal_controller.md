# Recovering lost temporal order through the quaternion Bell contexts: exact controller cost and repeated-probe spectra

Baseline fbef3e6 (fbef3e6e318dca4767204ace06c4d00fff05b679). The earlier single-qutrit correlated order theorem (eceb1691, relational_exchange_foundations_20261229/temporal.md) proved effective depolarizing contraction 64^-g; unconditioned endpoints cannot distinguish schedules of equal genus. This pass asks what remains recoverable if the classical controller history is lost but the microscopic exchange tuple remains reproducible.

Repository cross-check: PASS20261109_Q8_DESIGN_PURITIES.md, PASS20261109_Q8_12SETTING_COMPLETION.md, PASS20261109_Q8_CORRELATION_FIVE.md already identify eight mutually unbiased maximally entangled bases from Q8 cosets and their 64-dimensional correlation span. NOTE_TWO_QUTRIT_UNEXTENDIBLE_MUBS.md and PASS12636_UMUB_CUBIC_SURFACES.md investigate unextendible MUBs. The present contribution is NOT the eight-base construction; it is the exact link between the *temporal error distribution* and the prior Q8 Choi basis, and an operational control/recovery calculation over tensor powers of that complete error ensemble. Primary context: [Howard et al., Bipartite entangled stabilizer mutually unbiased bases](https://arxiv.org/abs/1104.0945), [Magee and Puder, Surface words](https://arxiv.org/abs/1902.04873), [Eldar and Forney, square root measurement](https://arxiv.org/abs/quant-ph/0005132). The standard group-covariant state discrimination results are established; the spectra and protocol below are project-specific.

## 1. A finite controller memory survives arbitrary genus

The 216 projective single-qutrit Cliffords are F3² ⋊ SL(2,3). A genus-one order error is a group commutator [a,b]. All 46,656 ordered pairs give exactly the 72 elements of derived subgroup F3² ⋊ Q8, with no omissions. Exact multiplicities: one identity 2160, eight elements 1431 each, fifty-four 576 each, nine 216 each. The derived subgroup equal to Q8 semidirect translations supplies precisely the familiar eight Bell contexts: the Choi records within a symplectic coset are orthogonal, cross-coset overlap squared 1/9. The adjacent matrices are actual 3x3 unitary representatives; all 5,184 Choi pair overlaps verified and certified in the cyclotomic ring below. Thus the previous genus mechanism is connected not just by cardinality but by the *actual full distribution support* to the project's Q8 Bell algebra. General surface-word identity gives distribution of genus g by convolution of g independent commutators. Each distribution has the same 72 support, and exact convolution through g8 tends to uniform: total variation g1 .1666667, g2 .03587963, g4 .00201028, g8 7.6381e−6. Entropy g1=5.988385 bits, g8=6.169925 bits close to log2 72.

If the controller is allowed to compress the observed full sequence to its actual resultant projective W, then a fixed 7-bit record suffices to correct the endpoint exactly independent of history length and genus. A deterministic corrector given a classical label must distinguish all 72 distinct projective errors for exact arbitrary unknown input restoration: for a nonzero recovery Kraus B, identities B U_i=c_i I imply B invertible and the U_i proportional. Thus no label can exactly correct two distinct W. Repeated asymptotic optimal coding of independent endpoint labels requires their Shannon entropy, not the number of microscopic exchange labels. This is a statement about recovering endpoint payload, not reconstructing ordering or all physical histories, and assumes the controller computed W before forgetting.

For a uniform endpoint and receiver restricted to M inverse-Clifford representatives, selected by best overlap, codebook fidelity is exactly 1/9+M/81 when M>=2 and at least two Q8 cosets represented, and 1/9 for M=1. The proof: selected W gives fidelity one; any unselected W has a representative in a distinct basis with fidelity 1/9, no larger overlap available. This is optimal only in the specified inverse-group-representative class; arbitrary CPTP recovery may improve intermediate values. All representative codebooks checked against actual Choi overlap. Exact all-input recovery still requires 72 distinct labels.

## 2. Partial controller information: one known Clifford is almost never enough

For genus one W=a b a^-1 b^-1, retain a and discard b. Schur twirling over b gives on the eight-dimensional traceless adjoint
    E_b Ad(W) = [chi(a^-1)/8] Ad(a),
where chi(a)=|Tr(U_a)|²−1. The exact full character census is:
    chi=8: 1; chi=2:24; chi=0:135; chi=−1:56.
After correcting known Ad(a), depolarizing parameter is 1,1/4,0,−1/8 respectively. For a nonidentity all are entanglement-breaking (isotropic Choi separability includes −1/8≤lambda≤1/4). Only the identity branch (probability 1/216) gives exact undisturbed quantum transport. This is a severe controller retention threshold, not a claim no classical information remains. All 216 conditional trace/fidelity comparisons checked. It strengthens the unconditional genus law by distinguishing partial data from full endpoint information.

## 3. Probe the SAME frozen error repeatedly

Suppose the unknown projective W is still physically repeatable, e.g. the original exchange tuple is frozen, but its classical description cannot be read. Store the unknown output payload separately and interrogate W on fresh maximally entangled input/reference testers. This gives copies |W> = vec(U_W)/sqrt3 of its Choi state. It is not cloning the payload. Independent new random exchange tuples would NOT let probes identify the original error.

For a uniform endpoint (the large-genus limit; also a supplied uniform commutator-subgroup comparator), the 72 hypotheses are group-covariant. For k copies let G_k be their 72x72 Gram matrix, elementwise kth power of single-copy Gram. Since the orbit is transitive, sqrt(G_k) has constant diagonal, so the square-root measurement is minimum-error optimal:
    P_guess=(Tr sqrt(G_k)/72)^2.
For full-rank G_k, covariance allows equal success for all labels and the reciprocal-state measurement gives optimal unambiguous discrimination P_UD=lambda_min(G_k). If rank is deficient, no individual state can be unambiguously identified: by symmetry any one unambiguous state would imply all, hence independence. The reciprocal protocol gives constant success for each W, so its achieved probability also applies to any nonuniform finite-genus distribution with the same support (not necessarily optimal for that prior). 
Exact cyclotomic spectrum of B_k=3^k(G_k−I), k=1..12:
 k1,5,7,11: −3 (63),21 (9).
 k2,4,8,10: −9 (27),3 (36),15 (9).
 k3,9: −27 (3),0 (64),9 (4),45 (1).
 k6,12: −9 (7),0 (64),63 (1).
The rank changes because the shift damping factor 3^-k changes, not just these polynomial classes. In particular:
 k | rank | optimal uniform guess | equal-success unambiguous
 1 | 9 | .125 | 0
 2 | 45 | .6107022604 | 0
 3 | 69 | .9520283073 | 0
 4 | 72 | .9976238758 | 8/9
 5 | 72 | .9997426524 | 80/81
 6 | 72 | .9999714042 | 80/81
 7 | 72 | .9999967205 | 728/729
For k4, exact spectrum shift −9 etc implies lambda_min=1−9/81=8/9. For k5, 1−3/243=80/81. Heralded successful label readout followed by W^-1 restores any stored payload exactly. No perfect finite deterministic discrimination of nonorthogonal pure hypotheses. This distinguishes protecting a controller or retaining a reproducible physical reference from trying to infer an unknown lost history from the one disturbed payload.

## 4. Exact certification and limitations

Unitary representatives built by Fourier and phase shear BFS for SL(2,3) plus Weyl displacements. Each Fourier numerator is in Z[zeta12] and denominator sqrt3=zeta12+zeta12^-1; the verifier recomputes each trace numerator using four integer coefficients and z^4=z^2−1. This certifies all 5,184 overlaps including actual complex phases. For the proposed eigenvalues of B_k, multiply all distinct linear factors (B_k−rI) in the exact cyclotomic ring, obtaining zero. Exact trace moments through the number of roots minus one certify multiplicities by Vandermonde uniqueness. Hermiticity eliminates Jordan ambiguity. Numeric eigenvalues only propose roots; the annihilator and moments are the certificate. The full group multiplication and 216 conditional cases also replay. Frozen JSON uses complete exact integer distributions and exact spectrum certificates with floating measurement probabilities. Run OPENBLAS_NUM_THREADS=1 python temporal_controller.py. No assertion that these Q8 operations are physically Lorentz boosts, that temporal genus corresponds to spacetime, or that the controller arises autonomously. The new result is the precise quantum resource cost of forgetting exchange order and partially restoring the corresponding payload.

## 5. Two coherent trits suffice where a dephased controller needs seven bits

A stronger repair is possible if the record is retained AS A COHERENT ENVIRONMENT, not a classical mixture. Let the controlled history isometry send an arbitrary payload to 
    Σ_w sqrt(p_w)|w>⊗U_w|psi>.
Expand in the nine orthonormal Weyl operators W_v, U_w=Σ_v c_{wv}W_v, c=Tr(W_v†U_w)/3. Environment vectors e_v=Σ_w sqrt(p_w)c_{wv}|w> are orthogonal because the average channel of genus g is exactly depolarizing. Their squared norms are r_0=(1+8*64^-g)/9, r_v=(1−64^-g)/9 otherwise. The joint isometry is therefore exactly Σ_v |e_v>⊗W_v|psi>. A coherent environmental measurement in normalized |e_v> directions has nine outcomes (two ternary digits), induces sqrt(r_v) W_v, and each branch is exactly corrected by W_v†. This works independently of payload and reference, including superpositions. Nine outcomes are minimal for an exact all-branches recovery decomposition because the channel has Kraus rank nine, and each nonzero accepted branch must be proportional to a unitary. This is an explicit environment basis rotation and compression, not another claim about temporal topology.

If controller was initially a classical mixture, or its environment dephased in |w> basis, the interference necessary in this measurement is gone. The same nine-projector measurement has acceptance only .161898 at genus one, accepted entanglement fidelity .583036 rather than one; at genus eight acceptance .1250000 and fidelity .2222358 (large-genus limit 2/9). Complement must reject in this comparator. Thus two coherent trits can be sufficient where exact deterministic correction from a classical endpoint description requires distinguishing all 72 errors. Eight genus cases verified by constructing nine orthogonal environmental coefficient vectors and all resulting Kraus operations on the actual 3x3 unitaries. Physical access to the coherent environment and its joint basis rotation is supplied; no recovery after irreversible record erasure is promised. Resource information is compressed for endpoint correction only, not reconstruction of the full exchange history.
