# General causal Stinespring records: one retained binary port, nine canonical pairs, and fractional quotient curvature

Intake: master 1f7ebb765 (Life 0.49), followed by parallel a0720212 (Pass 13138, read round report: hop-counter/lot Poisson concealment assumes round cone, and five inherited letters correct prior 64-letter reading). This pass is independent of those constructions. Repo searches on Choi/Berry/unitary channels identified the directly relevant earlier [finite causal metric packet](https://github.com/wilcompute/W33-Theory/blob/a07202120621dfad9011dc99e2489bbb93ac9e15/analysis/rocky_toe_replays/finite_causal_metric_20261229/channel_record_geometry.md). It showed that one unitary Choi record has locally vanishing Berry curvature, and a coherently flagged **random-unitary** ansatz needs seven flags for six canonical pairs. Its explicit probe metric construction remains valid. But general Stinespring records have a different sharp resource bound. This pass derives it, gives operationally measurable commuting record coordinates, and identifies a global obstruction when the input frame is forgotten. Not a derivation of GR.

Established mathematical background: [Fujii, Introduction to Grassmann Manifolds and Quantum Computation](https://arxiv.org/abs/quant-ph/0103011) (frame/projector geometry); [Guillemin & Sternberg, The Gelfand-Cetlin system and quantization of the complex flag manifolds](https://doi.org/10.1016/0022-1236(83)90092-7) (commuting nested moment maps); [Singular fibres of the Gelfand–Cetlin system](https://arxiv.org/abs/1803.08332) and [Hamiltonian Systems on Complex Grassmann Manifold](https://arxiv.org/abs/quant-ph/0209141). These standard symplectic constructions are not claimed as inventions. The project-specific result is their exact application to the causal one-carrier Choi record, the distinction between available marginal readouts, and the fractional normalization/hidden-frame obstruction in that application.

## 1. Exact local canonical geometry with one two-state environment

For a single d-level input and a d-level output, retain an r-level environment. A deterministic coherent Stinespring isometry V is a dr × d complex matrix satisfying V†V=I_d. The normalized time-input/output record is vec(V)/sqrt(d). Its input marginal is exactly I_d/d, independent of V; it is one causal process, not two simultaneous physical input/output particles. The output/environment marginal is P/d, where P=VV† is a rank-d projector. Changing the input frame V→VU leaves P fixed but changes the actual channel in general. Forgetting the input is therefore not an innocuous gauge choice for complete process tomography.

On the open Grassmann chart where the first d rows of V are invertible, choose the positive polar frame. The exact isometry is

    V(Z) = [ S ; Z ],    S=(I−Z†Z)^(1/2),
    Z in complex ((r−1)d) × d,   Z†Z<I.

This is an actual local Stinespring chart, not a first-order Taylor approximation. The real trace of S dS has no imaginary part and the normalization derivative makes the total trace V†dV purely imaginary. Thus the Berry one-form and curvature are

    A = i Tr(V†dV)/d = − Im Tr(Z† dZ)/d,
    F = dA = −(2/d) Σ_ab d Re Z_ab ∧ d Im Z_ab.

All Z directions are nondegenerate. Right-input-frame directions V iH are null for curvature, since V†δV is anti-Hermitian and Tr products of two such matrices is real. Modulo the overall phase, these directions have dimension d²−1. Consequently the Berry rank on projectivized isometries is exactly

    rank F = 2 d²(r−1),
    number of canonical pairs = d²(r−1).

The formula holds globally by transitivity of the full output/environment unitary group. A single unitary channel r=1 has no continuous canonical pair. But for a qutrit r=2 the rank is 18: **nine** canonical pairs. In general the minimum retained environment dimension needed to support s pairs is 1+ceil(s/d²). Thus r=2 is necessary and sufficient for six pairs at d=3, rather than the seven coherent unitary flags required by the prior restricted ansatz. This does NOT replace the earlier specific metric-probe result: general isometries permit nonunitary branches and the nine coordinates are not yet Einstein's metric and momentum.

No measurement/postselection is needed to prepare this chart. At r=2 let T=(I−ZZ†)^(1/2). Then

    W = [[S, −Z†], [Z, T]]

is exactly unitary because SZ†=Z†T, and its first three columns are V. Start the environment in its first state. It is a supplied six-dimensional joint unitary, with continuous parameters; no autonomous dynamics implied. We tested 36 chart cases over d=2,3,4,5 and r=1,2,3, including exact rank and null direction checks. Analytic derivative S dS+dS S=−d(Z†Z) gives curvature residual 2.58e−17, six-level/general two-block dilation residual 2.11e−15. Reconstruct Z operationally from P through Z=P_10 P_00^(−1/2), residual 5.89e−16. Thus the chart coordinates can be estimated from output/environment tomography even if the input frame is unknown; the chart lift is a supplied positive-frame convention.

## 2. Where the six commuting metric coordinates can and cannot come from

A source of observables is the output carrier without the environment. At r=2 its density is

    ρ_out = [I−Z† Z + Z Z†]/d.

The unitary output action is Hamiltonian with moment f_A=Tr ρ_out A. Directly with the chart bracket {Re Z_ab,Im Z_cd}=d δ_ac δ_bd/2,

    {f_A,f_B} = −i Tr ρ_out [A,B].

This is the ordinary Lie-Poisson algebra of output expectations. A generic qutrit density has eight independent real coordinates and a rank-six symplectic leaf (two independent spectral Casimirs). A collection of mutually commuting, independent readouts depending solely on this generic output density has at most 2+6/2=5 components: their span must be isotropic in the nondegenerate six-dimensional cotangent quotient. It cannot furnish six independent commuting spatial metric coordinates in the ambient bracket. This is a statement about functions on a generic open set of output densities, not a theorem excluding constrained submanifolds with modified Dirac brackets, explicit input interventions or nonlocal record data. The witness map to output density has rank eight at the exact rational complex Z in the verifier and hence on an open dense set of the chart (analytic rank determinant); this justifies use of the generic bound rather than a dimension coincidence.

For an operational example, select three fixed output Hermitians A_i and infinitesimal probe unitary exp(i Σ y_i A_i), on the full pure retained record. Its Fubini–Study metric is

    g_ij = Re Tr(ρ_out A_i A_j)−Tr(ρ_out A_i) Tr(ρ_out A_j).

It can have six independently adjustable entries, but those entries need not commute as metric configuration variables. In 40 generic real/complex trials of random fixed probes and records, the metric Jacobian always has rank six and the six-by-six Poisson matrix rank six, norm 0.06447 to 6.95394 in the chosen normalization. The exact underlying moment bracket residual is <1.82e−15. Thus independent metric response alone does not imply canonical position variables.

**Positive construction with the retained port.** In contrast, retaining both branches gives the block Q=P_00=I−Z†Z, a positive 3×3 Hermitian block of *variable trace*. This is a conditional-branch density with its branch probability retained (not normalized by its trace). It is a moment block for the top-output branch group acting on the Grassmann chart. Its three initial principal subblocks Q_k (k=1,2,3) give six Gelfand–Cetlin-type readouts

    F_kl = Tr Q_k^l, 1≤l≤k≤3.

All six Poisson commute. Proof: for k≤k', embed the two gradients in size k'; the large-block gradient l'Q_k'^(l'−1) commutes with Q_k', hence the trace of Q_k' times their commutator vanishes by cyclicity. This uses the moment bracket of Q/d; its normalization only scales the bracket. Their independence is exact at the rational Z used in the script: symbolic derivative rank six and all 36 bracket components vanish as rational numbers. It persists on an open dense set by analyticity. The 40 corresponding actual chart tests gave rank six and residual <1.13e−15. This provides six independently measurable commuting local configuration coordinates from a single qutrit's input/output process with a **single binary coherent port**. Darboux-Carathéodory supplies six local conjugate coordinates inside the nine-pair phase space. An affine calibration of the six F's against a basis of Sym(3) at a regular point produces a local positive-definite candidate G=I+εΣ_a(F_a−F_a*)B_a, but that identification is supplied. We do not claim it is the same as the distinguishability metric of any fixed output probes; the preceding no-go shows why those are not interchangeable. Further constraints and reciprocal spatial dynamics are required.

## 3. Forgetting the input frame leaves a fractional global curvature, not an ordinary line bundle

The Berry curvature descends as a closed two-form to the span projector P (Grassmannian); the Berry connection itself does not descend to an ordinary line with that normalization. Its form is 1/d of the curvature of the standard determinant line of the column span. This follows also by taking the determinant-state connection: for the normalized antisymmetrized d-column state the overlap of two frames is det(V†W), and its Berry form is i Tr(V†dV)=d A. Under V→VU this determinant ray is unchanged because the state changes only by det U. The original normalized Choi vector is not equivalent to this d-column determinant state.

A direct 2-sphere calculation gives the global obstruction without relying on characteristic-class naming. Keep d−1 columns fixed and rotate the first between e_1 and e_(d+1),

    v_1 = cos(θ/2)e_1 + exp(i φ) sin(θ/2)e_(d+1).

Then P defines a Grassmannian CP1 and

    A = − sin²(θ/2)dφ/d,
    F = − sin θ dθ dφ/(2d),
    integral over sphere F = −2π/d.

An ordinary unitary line-bundle curvature has integral periods in units of 2π. For d>1 this reduced form is not integral. The smallest positive integer multiplier that gives integral curvature on all projector cycles is d: the sphere forbids any smaller one and the determinant line realizes d. This is a topological normalization result, not physical quantization of gravity or a claim that d tensor copies of the Choi state are the determinant. A d-column antisymmetric state is the explicit frame-independent replacement.

At θ=π, P is constant during the azimuthal path, but the actual Choi ray varies and returns with Berry phase −2π/d. The phase at d=3 is −2π/3, directly connecting to earlier central temporal phases without any spatial magnetic field. A coherent reference and a prepared input-frame path are needed to read it; the discarded projector by itself contains no path phase. The cyclic overlap product of actual Stinespring matrices confirms the result: at d=3, θ=π, 1024 steps the phase is −2.09439218190 versus −2.09439510239, while the determinant accumulated phase is −6.28318530718. Projector variation is only 1.11e−16. The other 59 loops (d=2,3,4,5,7, four latitudes and three mesh sizes) converge to the exact analytic phase. At south latitude the determinant ray is constant so its modulo-2π phase vanishes, consistent with integrality.

There is also a finite channel tomography statement: for any fixed V, the d² frame lifts V X^a Z^b obtained by input Weyl operators have orthonormal normalized Choi vectors, since their inner products equal Tr(W_i†W_j)/d. Yet all d² share exactly the same P and thus identical output/environment marginal, including all six commuting branch coordinates. In a full Choi tester they are perfectly distinguishable, while a tester with the input forgotten has no distinguishing information. This hides 2 log₂(d) bits in a uniform frame label in this finite ensemble; it does not mean the actual channel is unobservable with independent input preparation. All 36 computed projector/orthogonality cases pass (frame-marginal residual 5.56e−16). It is one more exact operational distinction between information retained and geometry seen.

## 4. Reproduction and boundaries

Run OPENBLAS_NUM_THREADS=1 python novel.py (NumPy and SymPy); all assertions executed successfully. Output is frozen in novel.json. The rank and symplectic theorem, exact rational witness, nested Poisson commutation, and fractional curvature calculation have analytical proofs; floating checks validate concrete isometries and loops. The earlier seven-flag ansatz was narrower and is not refuted. No physical gravitational lapse/shift equations are derived. The single binary port is a new minimal sufficient resource for local canonical information-record coordinates, not evidence that nature uses such a port. Discarded input orientation induces observable topological ambiguity rather than eliminating dynamical degrees of freedom by fiat. A serious next experiment is to construct reciprocal Hamiltonian coupling between these branch-readout coordinates on neighbouring temporal processes, and test whether the reduced bracket closes on physical spatial constraints without assigning metric dynamics by hand.

### Operational realization of the determinant record and Pascal count (late additional test)

There is a direct heralded construction of the integral determinant record: prepare d independently supplied copies of the same causal Choi isometry state vec(V)/sqrt(d). Project their d input reference registers onto the unique normalized completely antisymmetric input state. Because the input references have marginal I/d^d, acceptance has exactly probability d^(−d). Conditioned on success the remaining output/environment registers are in the normalized determinant state of the d columns. Its coordinate dimension in the determinant basis is binomial(dr,d); for d=2,r=2 it is 6 (row 4 of Pascal), and for d=3,r=2 it is 20 (row 6). These are actual determinant-basis dimensions, not an identification with the tetrahedron or toroidal polyhedra. Cauchy–Binet gives determinant-state inner products det(V†W). We explicitly summed the signed permutations for 18 cases (d=2,3,4 and r=2,3); the coefficient for each increasing subset is det(V_subset)/d^(d/2) before normalization, as predicted. Qutrit d=3 heralding probability is 1/27, independent of V, and the normalized determinant Berry phase is d times the original local form. This is a supplied multi-use source and measurement comparator, not cloning an unknown channel state or a proved minimal physical preparation cost. All updated verifier entry-point assertions passed.
