# Robust independent magic sentinel: smooth-disorder quartic protection, flux covariance and thermal replay

Baseline checked master 56102aed7d9dede0fbb5de4a5e59ca0f0dc618d and prior same-source Galois obstruction in recursive_clock_20261222/processor.md. Extend the previous independent signed-incidence nine-cycle sentinel on one actual E8 D4 cell (dec22w) with explicit disorder and thermal preparation. Background primary literature: [Anwar–Campbell–Browne qutrit magic distillation](https://arxiv.org/abs/1202.2326), [Yu–Wang–Samworth spectral perturbation](https://doi.org/10.1093/biomet/asv008). The results below specialize elementary spectral estimates to the actual magic extraction; no literature priority claim.

## 1. Turn the previous X readout into an exact heralded spectral error detector

As before, on the 9-cycle define |χ_k>=1/3 Σ_n ζ^(-kn)|n>, n=a+3b, ζ=e^(2πi/9). The affine coordinate transformation from physical rook coordinates is a=x+y,b=y mod3. X measurement of b gives ω^k. **Reject outcome 1** (k=0,3,6). For k=1 mod3 apply a→−a and diag(1,1,ω); for k=2 mod3 apply diag(1,ω²,1). Exactly, the accepted branch outputs Z^e|T> with
 k=1,2,4,5,7,8 → e=2,1,0,0,1,2.
Consequently P_good=span χ4,χ5, P_bad=span χ1,χ2,χ7,χ8 and P_rej=span χ0,χ3,χ6 are *the exact pullback projectors* for good, wrong-accepted and rejected outputs. For arbitrary coherent input, same-branch χ vectors map to distinct orthogonal magic-basis states; across branches the X measurement discards coherence. In particular success = Tr[(P_good+P_bad)ρ] and conditional infidelity = Tr[P_badρ]/success. This is stronger than simply bounding generic leakage from the doublet.

If a classical phase distribution is needed for the native outer factory, twirl by random powers of M=T X T†. Its phase differences are (1,−2,1) mod9, so M=ζ X diag(1,ω^−1,1), i.e. a Clifford up to a global phase. This exactly dephases the three orthogonal states Z^e|T>; it is not free use of a calibrated T. Thus our finite-temperature/disorder outputs can be passed to the previous exact three-source error classifier even if the input sentinel was coherent. Logical gate/measurement faults in extraction are still a separate issue.

## 2. Exact ground-band isolation for nonuniform real coupling

Let B be the oriented nine-cycle incidence and D_w=diag(w_n), w_n>0. The single-excitation mediator Hamiltonian is H=[[0,h B†D_w^(1/2)],[h D_w^(1/2) B,Δ I]]. On each singular pair of K=B†D_w B, squared singular value ℓ, the energies are E_±(ℓ)=(Δ ± sqrt(Δ²+4h²ℓ))/2. The vertex weight in lower branch is p_−=(1+Δ/sqrt(Δ²+4h²ℓ))/2, upper p_+=1−p_−. At every h≠0 and Δ>0, lowest states correspond to largest ℓ. This remains exact even if weights differ, so we can study the nine-dimensional real symmetric weighted Laplacian without perturbatively eliminating the mediator.

Uniform K0 eigenvalues ℓ_k=2−2cos(2πk/9); highest ℓ*=3.87938524 at k4,5. Next ℓ3=ℓ6=3; highest *wrong-accepted* ℓ_bad=ℓ2=ℓ7=1.65270364. Gaps g=ℓ*−3=.87938524 and g_b=ℓ*−ℓ_bad=2.22668160. If |w−1|≤η, then (1−η)K0≤K≤(1+η)K0. By minmax the leading pair is isolated whenever (1−η)ℓ*>(1+η)3, equivalently η<g/(ℓ*+3)=.127828... . For common relative amplitude errors at each edge, h_n=h(1+δ_n), |δ_n|≤δ, use stronger (1−δ)^2 K0≤K≤(1+δ)^2 K0. Pair isolation follows for
 δ < (sqrt(ℓ*/3)−1)/(sqrt(ℓ*/3)+1)=.0641777725.
This is a uniform bound over arbitrary spatial patterns, not a numerical perturbation scan; it ensures band separation, not perfectly preserved magic fidelity. It assumes both endpoint amplitudes acquire the same positive edge factor, so their relative minus sign remains exactly fixed. Unequal endpoint errors or variable mediator energies require separate perturbation estimates.

## 3. Fourth-order error protection for the smoothest disorder mode

Take w_n=1+ε cos(2π n/9+φ). Its Fourier support is m=±1. Since B maps Fourier vectors to edge Fourier modes, V=K−K0 couples k only to k±1. A k4 state can flow in first order only to k3 (rejected) or k5 (good); k5 only to k4 (good) or k6 (rejected). **P_bad V P_good=0 exactly**, for all φ. This is not true for harmonics m=2,3,4 (checked modulo nine).

Let v=||V||≤|ε|ℓ*. For a normalized eigenstate ψ in the highest two levels with eigenvalue λ≥ℓ*−v, write Q=1−P_good. The projected eigenvector equations give
 ||Qψ|| ≤ v/(g−v),
 and using the zero direct bad/good matrix, 
 ||P_bad ψ|| ≤ v/(g_b−v) ||Qψ|| ≤ v²/[(g_b−v)(g−v)].
For v<g/2, accepted conditional error is therefore at most
 [v²/((g_b−v)(g−v))]^2 / [1−(v/(g−v))²].
This is **quartic** in smooth weight variation, rather than quadratic. Any incoherent mixture of the leading pair inherits the same ratio bound (conditional errors average with success weights). Generic rough disorder only gets the quadratic leakage bound. The mechanism does not require correcting coherences among the two split good states, but preparation should be a spectral eigenstate or equilibrium mixture; statements about arbitrary coherent perturbed-band states would need a subspace-norm bound. For ideal smooth disorder even with phase φ arbitrary, leading accepted error can be asymmetric in e, so do not assume equal ± phase rates.

## 4. Actual finite-temperature mediator simulation

The JS replay diagonalizes the weighted real K on the nine vertices, evaluates exact analytic E_±, p_± in its singular blocks, and weights both branches by Gibbs factors e^(−β(E−E_min)), including the ℓ=0 uncoupled lower/upper states. After vertex herald and X readout, Fourier overlaps give exact-model output phase populations; the eigenvalues/eigenvectors themselves are floating-point checked with residual <1e−10, not interval-certified. Sixty cases: m=1..4, ε=.005,.01,.02,.04,.08, φ=0,.37,1.11, h=Δ=1, β=80. Example φ=.37:

 ε          smooth m=1 thermal conditional error      rough m=2
 .005       5.849e−10                                  8.081e−6
 .01        9.211e−9                                   3.232e−5
 .02        1.395e−7                                   1.291e−4
 .04        1.930e−6                                   5.143e−4
 .08        2.342e−5                                   2.023e−3

For m=1, ε=.02, the actual thermal accept probability is .6217540 and the pure clean-ground-band conditional error bound is 1.232e−5 (measured-band mixture 1.514e−7). This is a thermal model including all 18 states, not a device performance claim. In general if out-of-band Gibbs weight is τ and v<g/2, the top pair contributes accept ≥(1−τ)(1−(v/(g−v))²)/2 since lower vertex weight ≥1/2. The conditional thermal error is bounded by the cold-band bound plus τ divided by this accept lower bound. Using minmax ℓ_top≥(1−η)ℓ*, ℓ_next≤(1+η)3 gives a mediator energy separation lower bound from the exact E_− formula. If that difference is positive, τ≤16 exp(−β gap) (at least one top state in partition function). This gives a conservative certified temperature/error envelope without assuming numerical thermal equilibrium actually achieved by a bath.

## 5. Genuine Wilson flux vs arbitrary gauge changes

For uniform amplitude and residual holonomy Φ distributed evenly, use incidence rows with relative phase e^(iΦ/9) next to the minus sign. Then eigenvalues are ℓ_k(Φ)=2−2cos((2πk+Φ)/9) with the *same Fourier eigenvectors in this gauge*. For every |Φ|<π the largest pair is still k4,5; either may be nondegenerate ground, but both yield exactly T. Separation to the next level is exactly
 4 sin(2π/9) sin((π−|Φ|)/9).
The gap closes at ±π, where an additional rejected state joins the lower pair; at larger flux one should not assume the old branch labelling. At Φ=0 the same spectrum and magic extraction apply; pure gauge changes on arbitrary edge phases can be transformed to a uniform representative. This statement is **gauge covariant only if readout operators are dressed by the same vertex-frame gauge transformation**. It is not a guarantee that arbitrary uncompensated vertex phase rotations are Clifford or harmless. Genuine flux defects, spatial amplitude disorder and local gauge calibration are distinct; no dynamical U(1) or Z3 flux-control model is derived. Seven exact-formula numerical tests cover Φ/π=−.99,…,.99.

## 6. Outer magic verification with independent sentinel phases

After Clifford twirl, take the raw source with probabilities p_e and two independently calibrated sentinels with r_e,s_e. The exact checker accepts only e=r=s, so acceptance =Σ_e p_e r_e s_e and accepted wrong fraction=(p_1r_1s_1+p_2r_2s_2)/acceptance. Applying the simulated smooth mixed-state result at ε=.02, φ=.37 to both *independent* sentinel units, with hypothetical raw p=(.97,.015,.015), gives conditional error ≈3.011e−16 and outer accept≈.969999729 (not including sentinel herald costs; not a hardware threshold). Real common-mode coupling involving the same disorder or phase fault can correlate errors; the independent product formula then fails. Likewise the sentinel Hamiltonian, local amplitude error model, opposite endpoint signs, and thermal preparation remain supplied. The distinctive robustness is algebraic: smooth disorder predominantly fails the stabilizer X readout rather than causing accepted wrong logical magic. Replay includes 18 exact correction identities, structural Fourier checks, 60 eigensimulations, seven Wilson flux checks and the exact classical audit formula. No push by this worker.
