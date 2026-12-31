# Backreacting rotor gate, reversible coherent feedback, and the stopping-record tradeoff

Baseline: the prior exact spin/rotor comparator (clock.md in preceding packet), 3-binary-flag timing-transparent activation involution (protected.md in dec31j packet), two-copy history cursor and verified Steane resource factory (dec31k). The new result does not assume scalar external time during the activation pulse: a genuinely quantum dynamical rotor interacts with the flag/data Hamiltonian. Coherent feedback can then return the rotor approximately, or exactly on a heralded branch with a supplied filter. This is a conditional programmed model, not a derivation of spacetime, a native elementary interaction or hardware fault threshold.

## 1. Noncommuting quantum rotor and exact conditional gate

Write G for the desired logical activation reflection (Hermitian involution). The prior three-binary-flag unitary U_G is a Hermitian involution satisfying, with flag initial |000>,
    U_G|000> |psi> = |100> (3/4)G|psi> + |010> (2+i)/4 |psi> + |001> (1+i)/4 |psi>.
The input flag differs from the success flag. Let H_R be the genuine dynamical rotor Hamiltonian (for example the prior compensated spin/rotor with p²/(2M) and α-dependent matter turn). Couple it by a supplied self-adjoint rotor observable K_R:
    H=H_R tensor I + K_R tensor U_G.
No commutation [H_R,K_R]=0 is required. Since P_±=(I±U_G)/2 are invariant,
    exp(-itH)= A_R tensor I + B_R tensor U_G,
    A_R=(exp[-it(H_R+K_R)]+exp[-it(H_R-K_R)])/2,
    B_R=(exp[-it(H_R+K_R)]-exp[-it(H_R-K_R)])/2.
Therefore all endpoint flag Kraus blocks factor:
    000: A_R tensor I
    100: (3/4)B_R tensor G
    010: ((2+i)/4)B_R tensor I
    001: ((1+i)/4)B_R tensor I.
Every branch, including failures, is exactly data-unitary up to the rotor operator. Data and rotor can have initially arbitrary entangled state; each branch operator still factors, though postselection can of course change prior correlations. For an initially independent rotor, no conditional data-dependent rotor record is generated. Noncommuting rotor dynamics are not an obstacle to this exact factorization: it follows from the two-dimensional algebra of U_G, not a semiclassical angle approximation.

For uniform lower success probability, set K_R=kI+ε F_R with bounded self-adjoint F_R (cos α for instance), and kt=π/2. At ε=0, B_R=-i exp(-it H_R). The bounded-perturbation Duhamel inequality for each of the two branch unitaries gives ||B_R-B_0||<=|ε|t||F_R||. Thus
    (9/16) B_R† B_R >= p_min I,
    p_min=(9/16)(1-|ε|t||F_R||)^2,
when |ε|t||F_R||<1. This bound holds on the full rotor Hilbert space for bounded F_R and self-adjoint H_R, not just its finite Fourier truncation. An arbitrary strong coupling may have dark zero-success rotor states, so no unconditional bound then follows.

Numerical comparator uses the earlier compensated two-clock spin sector with angle .2, inertia 3, five physical Fourier modes and two spin states (10D rotor). K_R=π I/2+.2 cos α, [H_R,K_R] norm .162006 in the chosen truncation. The entire 240-dimensional pulse (rotor, flags, one-marker triplet G) agrees with operator factorization at residual 1.48e-15. Actual minimum success .545940 vs the rigorous cutoff-specific lower bound .384519. This is genuine quantum rotor backreaction, but still an engineered coupling between rotor and data-flag involution.

## 2. Coherent resource feedback without measuring the relational clock

Use a fixed finite horizon N. Each round coherently tries a resource preparation/check and, if ready, the above activation pulse. A rejected resource is retained as a separate record and data is untouched. A successful activation disables later data gates; rotor may continue its supplied free evolution in padded rounds. Every stopping record s has a common operator R_s on rotor and available resource/control environment. The coherent output isometry is
    V_N = sum_s |s> R_s tensor G^{success(s)}.
Importantly the comparison isometry W_N replacing G by I in the flag generator has *the same* R_s. It is implementable by replacing A=3G by 3I in the three-flag involution, retaining all resource gates, rotor operators and coherent branching. Completeness sum_s R_s†R_s=I holds for coherently realized unitaries and stored measurement outcomes. One may use any supplied verified resource circuit with a coherent acceptance predicate, including the actual preceding 234-location Steane stabilizer factory (all outcomes retained instead of irreversibly measured), followed by supplied coherent correction on its correctable accepted branches. Resource operations must be independent of the unknown data, and all noise environments to be uncomputed must be accessible. An uncontrolled external noisy preparation or irreversible measured classical record does not qualify. The simulation uses its verified acceptance statistics only as a scalar independent readiness oracle, not the full 54-qubit resource circuit.

Define all-failure effect E_N=sum_(s all failures) R_s†R_s. If each ready-and-activation round conditional failure effect <=q I with q<1 then E_N<=q^N I even if rotor evolutions do not commute. For a supplied independent readiness probability r>0, q=1-r p_min. Execute V_N, then the *inverse of the complete reference protocol* W_N on rotor+records, with no data interaction. Since G acts alike on every success history, the difference from ideal output G with rotor/record restoration has norm
    || V_N - (W_N tensor G) ||=2 sqrt(||E_N||)
for nontrivial reflection G, and is <=2 q^(N/2). Multiplying by the reference inverse preserves this bound. No direct rotor state measurement, reset, or classical phase knowledge is needed. One can append a chosen free rotor evolution after restoration (compare in an interaction picture), rather than regard this as physically reversing the universe's time. This uses supplied reversible feedback, reference inverse and bounded horizon blank record inventory. It is not continuous autonomous restoration on an uncontrolled open environment.

The current model contains a hypothetical 1% independent mixture of exactly one factory location Pauli fault (not a measured error rate), uniform across the previously audited 1760 cases of which 302 accept a correctable resource; readiness r=.99+.01*(302/1760)=.9917159. The quantitative model assumes ideal correction of the accepted correctable resource. Other resource failures leave data untouched. The simulated combined rigorous round success bound is .381334. Enumerated complete coherent record isometries through four rounds (341 branches at four), checked completeness, reference compression and exact norm formula; then iterated the all-failure effect via E_(N+1)=sum_fail R_f† E_N R_f through 64. At 32 rounds maximum failure 1.16756e-11, actual reset norm error 6.83391e-6; at 64 respectively 1.23765e-22 and 2.22499e-11 (matrix recurrence, not a full branch enumeration). Uniform analytic bounds are .00092115 and 4.2426e-7 in norm at those horizons. These numerical values are supplied rotor and readiness parameters; the structural bound is analytic.

## 3. Exact finite-round heralded restoration, at the cost of a supplied filter

There is also a finite-round exact possibility rather than an asymptotic approximation. Project only the aggregate success predicate (do not resolve stopping time), apply reference inverse, and project records back to blank. The resulting block is
    (I-E_N) tensor G .
By E_N<=q^N I, the rotor-only positive inverse filter F=(1-q^N)(I-E_N)^(-1) has norm <=1. A contractive filter always has a unitary dilation plus acceptance flag. Its composition with the above block is exactly
    (1-q^N) I_R tensor G .
Thus one can herald exact restoration of *arbitrary unknown coherent rotor states* and activation, probability (1-q^N)^2 independent of input, if the rotor filter can be supplied. In the four-round simulated comparator this lower success is .728469, filter norm .892863, final residual 1.89e-15. The inverse filter depends on the known dynamics, potentially rotor-nonlocal or experimentally expensive; this is not a native implementation. A known reference free evolution can again be appended. A fail/reject is not claimed to leave the rotor unaffected for this filtered route.

## 4. Why keeping an informative stopping-time record and preserving the rotor cannot both be exact

For commuting rotor timing sectors with θ, choose H=K_R tensor U_G and ignore free rotor evolution. Single-round success amplitude s(θ)=-i(3/4) sinθ and identity-failure flag vector
    f(θ)=(cosθ, -i(2+i)sinθ/4, -i(1+i)sinθ/4).
On infinite successful repeat, a retained coherent stopping record contains amplitude for n-1 failures followed by success. Its overlap between two timing sectors θ1,θ2 is exactly
    <rec_2|rec_1> = s(θ2)* s(θ1) / [1 - f(θ2)† f(θ1)]
provided both sectors have nonzero success and convergent geometric sum. For θ1=π/2 and θ2=π/6 the real overlap is 9/25: tracing the retained record reduces the rotor off-diagonal to 36% of its original value even though every successful data gate is exact. The pure-record optimal distinguishability sqrt(1-|overlap|²)=.932952. If an exact unitary rotor channel were to leave all superpositions intact, its complementary record would have to be independent of rotor input (standard Stinespring purity argument). Therefore one cannot retain an informative stopping-time history accessible separately while also restoring arbitrary rotor coherence exactly. Reversible reference uncomputation removes the timing record instead of erasing the rotor. If a classical external observer has already copied the stopping record, the same inverse does not restore lost coherence. This is a scoped operational tradeoff, not a universal thermodynamic arrow or physical gravitational time law.

## 5. Link to two-copy autonomous cursor and protected resources

The preceding two-copy history cursor can execute supplied ordered macro unitaries of the forward and reference inverse (including rotor gates): treat the rotor as part of program data, clock copies as separate cursor degrees. Exact history gauge implies conditioned completion carries the whole coherent rotor+data macro unaffected by data-independent cursor disturbances. Explicit four-stage noncommuting reduced rotor+marker macro, 25-position two-copy alignment clock, total 150D Hamiltonian, independently constructed path gates, endpoint error 1.12e-14. This test uses a small representative macro, not the full multi-round reference circuit nor a derivation of elementary gate interactions. If the same rotor is simultaneously used as independent clock environment and arbitrary program data, the prior scalar gauge cannot be assumed; the construction uses separate two-copy cursor. Fault-local protected-gadget scheduling and the prior single-location Pauli verifier can be used with ideal coherent syndrome recovery; actual faulty reference inverses, two-copy jumps and long-horizon correlated hardware noise remain open.

Primary literature: Bennett, logical reversibility https://doi.org/10.1147/rd.176.0525; information-disturbance theorem Kretschmann-Schlingemann-Werner https://arxiv.org/abs/quant-ph/0605009; RUS comparator Paetznick-Svore https://arxiv.org/abs/1311.1074; prior rotor, alignment cursor and resource circuit artifacts. Replay protected.py with NumPy/SciPy, all assertions passed. No completed native TOE or autonomous hardware threshold claimed.
