# Clifford chord records: spinor transport, parity-Pascal diffusion, and oriented cells
Baseline b5620ead, new parallel chord_exchange_20261230/pointer.py, dual.py, events.py and birth.py. The parallel chord pointer uses rank-two Clifford projectors on unit four-vectors; its rates and stable classical geometry are separate. Here we reinterpret precisely the same comparison as a quantum instrument acting on a rank-half encoded spinor, derive parameter-free noise and reference-record costs, and add a signed cell witness. No actual optics, autonomous geometry, or derivation of physical gravity is claimed.

## 1. Exact two-branch spinor instrument and geodesic lift
Take Hermitian matrices Γ_i satisfying {Γ_i,Γ_j}=2δ_ij I in the irreducible complex Clifford representation of R^(d+1), with d odd and d>=3. For x on unit S^d, P_x=(I+Γ_x)/2 has rank D=2^((d−1)/2). Let Γ_* be chirality (Hermitian unitary, anticommutes with all Γ_i). For y=c x+s n, c=cos l, s=sin l>0, n unit tangent at x, put a=(1+c)/2, b=(1−c)/2. Clifford anticommutation gives

    P_x P_y P_x = a P_x, P_x(I−P_y)P_x = b P_x.

Measure {P_y,I−P_y}; on the second outcome apply the fixed Γ_* to send the state into P_y. For an arbitrary payload in P_x (even entangled with an external reference), outcome probabilities a,b are input-independent. Normalizing each Kraus map gives isometries V_+=P_y P_x/sqrt(a) and V_−=Γ_*(I−P_y)P_x/sqrt(b). The first is exactly the restriction of the Spin(d+1) short geodesic rotor

    R_yx = (I+Γ_y Γ_x)/sqrt(2(1+c))

to P_x. This follows by multiplying R_yx P_x. The relative map on the input fiber is

    V_+† V_− = P_x Γ_n Γ_* P_x ≡ W_n.

Indeed P_xΓ_*P_x=0, and the term Γ_y Γ_* reduces to its tangent term; s/2=sqrt(ab). W_n^2=−I, W_n†=−W_n, and Tr W_n=0 for d>=3. Thus either branch preserves an unknown quantum payload perfectly, and known branch-dependent inverse W_n can align it with the ideal geodesic transport. If the bit is erased after applying Γ_* but before that correction, the relative channel is a Id + b Ad_Wn. For S³ this is a qubit dephasing channel with Bloch eigenvalues (1,c,c); the identity-target Choi fidelity is a, independent of the logical input. In particular the native chord loss probability is exactly b=sin²(l/2), not an extra noise parameter. At l=0 or π only one branch is nonzero; the normalized positive-branch geodesic convention is not defined at the antipode, so comparisons use 0<l<π.

A supplied orientation reference is needed to identify the fiber spinor and apply Γ_* and the optional inverse; this is a legitimate ideal measurement model, not a claim that the physical exchange automatically performs these operations. Isoclinic projection theory and holonomies via degenerate projections are known (Kribs et al., https://arxiv.org/abs/1912.10100 ; Oi, https://arxiv.org/abs/1402.1104). The exact chord-error channel, spectral result and record accounting below are the project-specific construction.

## 2. Pascal row as an actual coherence spectrum; folded cube equality
At each step select the unit tangent n uniformly independently, compare the pointer y at fixed l, then undo the **ideal** geodesic transport when reading spin (equivalently express payload in the ideal comoving frame). The erased-record channel averaged over n is

    E_l = a Id + (b/d) Σ_i Ad_Wi,  W_i=Γ_(tangent i) Γ_* restricted to P_x.

Reason: E[n_i n_j]=δ_ij/d, and W_n is linear in n. The W_i anticommute, square to −I and realize Cl_d irreducibly on the D-dimensional spinor; the product of all d generators is central and scalar. Orthogonal Clifford words of grades k=0,...,(d−1)/2 form a full operator basis: words with complementary supports differ only by phase, and nonidentity products of degree between 1 and d−1 are traceless by a conjugating anticommuting generator. There are Σ_{k=0}^{(d−1)/2} binom(d,k)=2^(d−1)=D² basis members. Conjugation by W_i on a word of grade k gives sign (−1)^k if i absent and (−1)^(k−1) if present. Hence the exact eigenvalue on grade k is

    λ_k=a+b(−1)^k(1−2k/d), multiplicity binom(d,k).
    Set r=k if k even, r=d−k if k odd.

In terms of r, the entire spectrum is

    λ_r=1−(1−cos l)r/d, r=0,2,4,...,d−1; multiplicity binom(d,r).

This is not just numerical equality of counts. Modulo phase the d Clifford generators define the finite projective Pauli group F₂^d/<111…>, because their full product is scalar and all shorter nonidentity words are traceless. The channel is the random-unitary mixture of a stay with probability a or each generator with probability b/d. Products of errors therefore follow exactly the classical lazy random walk on the d-dimensional folded hypercube (opposite corners identified), whose characters are the even-weight binary vectors. The walk has the same eigenvalue λ_r by its elementary Fourier transform. The general folded cube graph is established (https://arxiv.org/abs/2106.08787, section 5); the actual chord instrument realizes its walk on **projective spinor errors**, not just a graph with similar spectrum.

For N steps, only the identity projective error contributes to Choi overlap (all other words trace zero), so target entanglement fidelity is exactly

    F_N = 2^(1−d) Σ_(r even) binom(d,r) [1−(1−cos l)r/d]^N.

With τ=N l²/(2d) held fixed and l→0, this becomes the even-Pascal partition function

    F(τ)=2^(−d)[(1+e^(−τ))^d+(1−e^(−τ))^d].

The generator has rates r∈{0,2,...,d−1} with Pascal multiplicities. At sphere dimension 7 the logical dimension is 8, the 64-dimensional operator space has rate spectrum 0^1,2^21,4^35,6^7 (grade multiplicities 1,7,21,35), and one-step Kraus rank d+1=8 (generic l, as I,W_i are orthogonal). This turns row seven into an actual coherence spectrum; it does not prove an identification with Császár/Szilassi vertices or physical particles.

The position process x→y at uniform tangent has E[y|x]=cos(l)x, hence position correlation after N steps is cos(l)^N→exp(−dτ). The spin grade-one eigenvalue is 1−(1−c)(d−1)/d, tending to exp(−(d−1)τ). Their decay exponent ratio is (d−1)/d, particularly 2/3 on S³. The prediction is about the stated fixed-angle random chord measurement rule in an ideal transported reference, not about unmodeled environmental spin diffusion. Actual geometry, l and independent tangent sampling are supplied, and averaging over paths does not identify the path.

## 3. Delay correction and the history cost
When the path (including all axes in its geodesically transported frame) is available, but correction waits until the endpoint, the flag sequence b_1...b_N indicates products of the corresponding W_n. For independent continuously uniform tangent axes on S³, different flag sequences almost surely give projectively distinct unitaries: choose an index in their symmetric difference and condition on all other axes. One product depends injectively up to sign/phase on this continuously distributed unit tangent while the other is constant, so equality has measure zero; finite union over pairs. For a given generic path, any exact deterministic decoder conditioned on a purely classical history label must distinguish all 2^N products to restore arbitrary unknown input. A recovery for two unitaries would have to equal both inverses as channels, impossible unless they differ only by phase. The flags alone (conditional on known path) are independent Bernoulli b and carry zero payload information. Thus full exact delayed classical correction uses at least N h₂(b) bits per trial in asymptotic entropy coding (one-shot support needs N bits).

At S³ Brownian scaling N≈6τ/l², b≈l²/4, expected failure count tends to 3τ/2, but record entropy is

    N h₂(b) = (3τ/2) log₂(1/l²)+(3τ/2) log₂(4e)+o(1).

The event timing burden diverges logarithmically even while mean failures stay finite. This is not a lower bound for all recovery schemes: immediate adaptive corrections need not store the full history, finite discrete axis sets can compress products, and coherent access to the environment permits another measurement basis (the ensemble folded walk has finite Pauli labels). Exact delayed classical records for known continuous paths and averaged channels without path access are distinct tasks.

## 4. Scalar chord records cannot see orientation, but one chiral trace can
Specialize to S³ and Γ5=Γ1Γ2Γ3Γ4 (phase chosen as in extra.py). Four vertex vectors x_i have oriented determinant d_X=det[x_1,x_2,x_3,x_4] with rows as listed, square fixed by their Gram determinant. Ordinary traces of any P_x word are invariant even under O(4) reflections: conjugation by Γ_n implements reflection through its line in R^4, and such reflections together generate O(4). For maximally mixed initial P_x/2, an ordinary projector comparison leaves the conditional mixed state P_y/2; untagged repeated outcomes see only the scalar inner-product Markov transitions. However, the coherent tagged word has

    Tr(Γ5 P_4 P_3 P_2 P_1)/4 = d_X/16.

Expand the four projectors: only its four-vector product contributes to the Γ5 trace, the coefficient is the alternating determinant because Tr(Γ5 Γ1Γ2Γ3Γ4)=4. Reflection flips the sign; this is a **relative calibrated chirality** measurement, not an absolute cosmological handedness. The Clifford representation must include a defined orientation observable Γ5. A straightforward unitary block encoding of P_x uses one ancilla and blocks [[P_x,I−P_x],[I−P_x,P_x]], exactly unitary. Four such blocks with independent ancillas initialized to zero give P_4P_3P_2P_1 in the all-zero corner. Apply Γ5 and use a Hadamard test with the other arm identity. With mixed spin state I4/4, the difference of unconditional control probabilities equals the real trace above, no postselection bias. Thus one specified coherent four-point intervention recovers the oriented 4-determinant from the same type of pointer. Source/interference controls are supplied.

For an inserted spherical point y=Σ a_i x_i/||Σ a_i x_i|| with all a_i>0, the consistently oriented child determinant replacing row i by y is exactly a_i/||Σ a_i x_i|| times the parent. This follows from multilinearity, so the chiral witness certifies that all new cells preserve parent orientation. It does not equate determinant to spherical Regge volume or prove that arbitrary geometry births preserve dynamics. This links to the parallel insertion operation at its actual normalized-positive-barycentric geometry scope.

## 5. Actual replay
Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python extra.py. All assertions passed, using:
- 200 arbitrary edges and all 720 edges of an independently reconstructed 600-cell; isometry/relative gate/rotor/Bloch-channel residual ≤9.55e−14.
- Actual 600-cell edge c=0.809016994, failure probability .095491503, isotropic direction comparator's spin factor .872677996 and branch entropy .454538851 bits. The 600-cell graph has discrete directions; no claim that its multistep walk equals the continuum uniform tangent model.
- All 600 actual spherical cells plus 100 random tetrahedra; reflection, determinant, untagged traces and all 2800 insertion children checked; tag residual 4.34e−17. All 40 explicit ancillary Hadamard controls passed at 2.23e−16. Regular 600-cell chiral X signal magnitude .00965678107.
- Exhaustive 1024 distinct projective history products in one 10-step qubit sample (minimum projective separation .04668).
- Three Monte Carlo comparators, 12000 paths each for position and spin conditional expectation; angle .42, N=12, spin .4883275 vs .4885836 predicted, position .3366287 vs .3358590. At l=.00625 and τ≈1 spin .135336 and position .0497871, ratio .66666450. Classical history entropy at that l is 27.12956 bits despite expected failure count 1.499985.
- d=3,5,7,9 actual Clifford spinors; complete operator eigenbasis checks, 2844 generator multiplication checks and direct folded-cube spectra. Max orthogonality residual 1.78e−15, eigen residual 1.12e−16, folded spectrum 2.23e−15, projective product residual 3.56e−15, return/trace agreement within 5.4e−15. This verifies the parity-Pascal spectrum and exact projective group action.
Background on channel noise tomography: https://arxiv.org/abs/1907.13022. All results are mathematical instrument/geometry models with controlled numerical certificates; no hardware, whole-repository CI, or complete TOE claim.
