# One-carrier temporal W33: coherent order can recover entanglement, but not a reversible wire

Previous packet classified 325 fixed-order stabilizer channels. Four rank-three self-dephasers among their processes are random powers of Pauli rays in F3². Pick complementary rays X,Z, or any two distinct ones (12 ordered pairs). The dephasers D_X(ρ)=Σ_a X^aρX^-a/3, D_Z likewise, both entanglement-breaking. In either fixed order D_X D_Z(ρ)=I/3 for all normalized ρ. Their compositions erase the data.

In the coherent order construction physically supply one control qubit and the two independent dephasing-channel calls. In the quantum switch ([Chiribella et al. order-superposition communication](https://arxiv.org/abs/1809.06655)), the Kraus branches a,b∈F3 apply X^a Z^b and Z^b X^a respectively, whose difference is ω^(ab). Up to an overall phase or conjugating the flag convention, the switched channel from the original data qutrit into the output carrier and flag is

    S(ρ) = (1/9) Σ_ab W(a,b) ρ W(a,b)† ⊗ |f_ab><f_ab|,
    |f_ab> = (|0> + ω^(ab)|1>)/√2.

The environment flags a,b have already been traced. This is manifestly a CPTP map from one carrier qutrit into a qutrit and separate two-state record; no simultaneous second data qutrit is necessary but the order controller is a real extra degree of freedom. It is not the uncontrolled evolution of a qutrit through an absolute fixed time order: the ability to call the channels in coherent orders is supplied. A classical mixture of *orders alone*, with inaccessible environments, remains depolarizing even with its order label.

## Heralded entanglement witness

Measure flag in +/- basis and retain minus outcome. Probability = (4/9)(3/4)=1/3 independent of input. Its conditional normalized data channel is an equal mixture of four Weyls (a,b) with a,b≠0. For input maximally entangled with a qutrit reference, normalized Choi state is 1/4 Σ_ab |Bell_ab><Bell_ab| for the same four labels. Bell_ab=(1/√3)Σ_x ω^(b x)|x,x+a>. PT of the reference splits into blocks indexed by s=x+y (sum of output coordinates in bra and ket). In each block scaled by 12, the (i,j) entry is Σ_b ω^(b(i−j)) over allowed a=s−i−j,b. In the s=0 standard basis this is

    [[0,−1,−1], [−1,2,0], [−1,0,2]].

All three blocks have characteristic polynomial (z−2)((z−1)^2−3). Thus the PT spectrum includes three negative eigenvalues (1−√3)/12 and negativity (√3−1)/4>0. The heralded result is genuinely not entanglement-breaking although both supplied dephasers and both ordinary orders are. For all 12 ordered distinct ray choices, the verifier reconstructs all 36 matrices and their exact traces, square traces and determinants in Z[ω], proving the same characteristic polynomial. This is NPT, not a proof of positive asymptotic quantum capacity.

## How much can the physical order record repair?

The three possible flag vectors are trine states f_h, h=0,1,2 with multiplicities 5,2,2 across the nine equally probable Weyl labels. The unflagged data map is depolarizing, best full-input entanglement fidelity 1/9. **With arbitrary deterministic recovery on flag and system, the optimal value is 2/9**, attained by trine POVM E_h=(2/3)|f_h><f_h| and one chosen inverse Weyl representative per outcome. Proof: Pauli-covariantizing recovery by twirl leaves entanglement fidelity invariant. For a covariant recovery from system⊗flag into system, its Choi operator on input/output data is diagonal in the nine orthogonal Weyl Bell projectors (conjugation characters all distinct). The blocks are positive operators on the flag and TP means they are a POVM, with normalization from tracing a Bell projector. Thus such recovery is a flag POVM followed by data Weyl correction, including coherent joint recovery after the covariance average. Its fidelity is (1/9)Σ_ab Tr(E_ab |f_ab><f_ab|) ≤ (1/9)Σ_ab Tr E_ab = 2/9. The stated trine POVM saturates. A projective +/- readout gives at best (1+3/4)/9=7/36, so general flag measurement matters.

There is also **no nonzero-probability exact recovery of the full unknown qutrit**, even with arbitrary coherent heralding on data and flag. For successful Kraus correction K, the composite perfect branch must have Choi rank one proportional to identity, so each K(W_ab⊗|f_ab>) must be a scalar identity. Within each phase class h there are at least two distinct Weyls sharing exactly the same flag. If the restricted map K_h is nonzero, its product with every unitary in that class is nonzero and scalar identity. Then the two different Weyls would be proportional, impossible. Thus K_h vanishes for all h, leaving zero success. This is an irreducible ambiguity of the retained flag; environmental access to the individual a,b is not allowed in this statement.

The construction makes the single-carrier causal distinction concrete: order coherence produces an operationally quantum record with a finite-size witness even when ordinary data dynamics erase everything. The two-state record is sufficient for this switch; dimension one with no side channel cannot register coherent alternatives. It does not settle minimal memory for every conceivable simulator or how an autonomous clock generates the switch. The reference qutrit used in the Choi diagnostic is not a second data carrier in the operational protocol, but is required for a direct physical entanglement witness; process tomography is another way to reconstruct it.

Run node dec29e_temporal.js. Exact arithmetic test for all 12 cases. Read the previous temporal.md at master and compared live repo against 634e8bab; this switch/recovery extension is separate from the prior fixed-order 325-channel census.

