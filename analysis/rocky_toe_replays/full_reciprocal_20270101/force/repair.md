# Native spectral-syndrome transparency: constructive parent repair, optimal support, and reciprocal universal force

This extends the previous force-as-error-correction packet (actual four-replica S11-protected 27D code; 132D V=(6,5) per replica). That packet established that two fixed same-ray transpositions on different replicas have an exactly correctable two-dimensional subcode at repeated paired Casimir eigenvalue C=7 or15, yet the native A11 3-cycle penalty resolves their otherwise indistinguishable syndromes into different energy components, producing different mixed force Hessians and correction-clock phases. Here we repair the actual native penalty rather than replace it by an all-space flat projector. We also derive exact all-order transparency for a full single-replica domain and for the repaired two-source subcodes. Related established context: [Knill–Laflamme–Viola, generalized noiseless subsystems](https://arxiv.org/abs/quant-ph/9908066), [Young restriction branching](https://mural.maynoothuniversity.ie/id/eprint/2033/1/JM_specht.pdf), [Kribs–Laflamme–Poulin, operator error correction](https://arxiv.org/abs/quant-ph/0412076).

## 1. Native correction-energy target

Let D(p)=V(p)^⊗4 be the common diagonal ray permutation. For a conjugacy class of S11, define the positive central penalty

    H_μ = I - (1/|class μ|) sum_(p in class μ) D(p).

Every class is inverse-closed and D(p) unitary, so H_μ is positive; alternatively it averages (I-D(p))†(I-D(p))/2. On irreducible shape λ its exact eigenvalue g_λ(μ)=1-χ_λ(μ)/dimλ.

The code is the S11-invariant kernel of H_(2), the transposition class penalty. The native former H_(3) gauge penalty selected A11 invariance including a separate five-dimensional sign sector, removed by parity selection. The single fixed-transposition error orbit is the permutation representation on the 55 two-element subsets, decomposing into trivial, standard (10,1) of dimension10, and (9,2) of dimension44. The latter two syndrome energies under H_(3) are 3/10 and 6/11; their imbalance caused the previous spectral transparency failure. The target is a positive parent with exactly equal nonzero gaps on those two irreps, while protecting all other excitations and retaining the actual 27D kernel.

The verifier computes every irreducible S11 character via integer Murnaghan–Nakayama rim-hook recursion, all 3,136 character orthogonality identities, and exact multiplicities in V^⊗4. All 56 irreps occur in the actual 303,595,776-dimensional four-replica singlet product (132^4), including multiplicity27 of trivial and5 of sign. Thus the following global positivity obstructions genuinely apply to the physical native sector and are not driven by unused representations.

## 2. Three constructive native repairs, with sharp support bounds in stated operator families

### A. Positive class penalties: minimum moved-ray support 10

If a permutation has f fixed points and t disjoint 2-cycles, the normalized characters of the two accessed irreps are

    r10=(f-1)/10,
    r44=[f(f-3)/2+t]/44.

The second follows from subtracting the vertex permutation character from the two-subset permutation character. For 2≤f≤10, using t≤(11-f)/2 gives

    440(r44-r10) = 5 f²-59 f+44+10t
                   ≤5 f²-64 f+99 <0.

Therefore every nonidentity class moving at most nine rays has gap44>gap10. No positive combination of such class penalties can equalize positive gaps. The first possible support is10, with one fixed point and t≥2. Choose the even class μ=(4,2,2,2), f=1,t=3. Its accessed gaps are (1,21/22). Then

    H_class = H_(2)+(18/5) H_(4,2,2,2)

has both accessed gaps exactly 19/5. The actual minimum nonzero gap is2, maximum136/25, kernel exactly27. This is termwise positive but moves up to10 ray labels (up to40 spins across the four replicas), so it does not yet supply microscopic spatial locality.

### B. Positive local projector repair: minimum support seven diagonal ray labels

A more efficient local positive term can be a projector in the group algebra of S_k acting on a selected k-ray subset, with global average over all ray subsets/permutations. The projector onto local standard shape (k-1,1) is

    P_std^(k) = (k-1)/k! Σ_(p∈S_k) (fix(p)-1) D(p),

an exact Hermitian orthogonal projector. On global shape λ its average eigenvalue is dim(std_k) times its restriction multiplicity divided by dimλ.

For 4≤k≤11, restriction to S_k gives
    (10,1) ↓ S_k = std_k + (11-k) trivial,
    (9,2) ↓ S_k = (k-2,2) + (11-k) std_k + choose(11-k,2) trivial.
This follows by restricting vertex and two-subset permutation modules, and subtracting the former from the latter. Exact Young branching verifies this and the small cases k=2,3. The ratio gap44/gap10 for a local standard projector is 10(11-k)/44 for k≥3 (at k=2 it is also20/11). Local nontrivial (k-2,2) projectors only increase gap44, not gap10.

Any positive local term in this diagonal permutation group algebra, annihilating the global trivial code, can be averaged by conjugation within its support before global symmetrization. Its central local decomposition is a nonnegative sum of local irreducible projectors, with trivial component zero. For k≤6, every term that contributes to gap10 contributes strictly more to gap44; terms with no gap10 cannot reduce gap44. Hence no positive frustration-free diagonal-permutation parent assembled from terms supported on at most six ray labels can equalize positive target gaps. This statement is scoped to covariantly averaged local terms of this permutation algebra, not arbitrary spin Hamiltonians.

At k=7 the standard contribution has global gaps (3/5,6/11), with ratio10/11<1. Thus the particularly simple frustration-free parent

    H_7 = H_(2) + 3 average_(7-ray subsets) P_std^(7)

has both target syndrome energies exactly 2. Its actual 56-shape spectrum has kernel27, minimum positive gap42/55 (shape (5,5,1)), and maximum2. Both ingredients are positive separately; no signed cancellation required. This attains the sharp support-seven lower bound within the stated class and directly selects the parity-even 27D code, without a separate sign projector.

### C. Signed central class repair: minimum support six

Allow central class coefficients of either sign, but require the entire Hamiltonian to remain positive and protect the full code. There is a sharp all-support-≤5 obstruction that holds even allowing odd permutations. On the actual shape V=(6,5), which occurs with multiplicity1443, its class gap for EVERY nonidentity class moving at most five rays obeys

    g_(6,5) = -(175/33) g10 + (14/3) g44.

This identity is verified in exact rational arithmetic for all six such classes. Consequently any signed linear combination equalizing the two target gaps at Δ>0 has an actual excited eigenvalue -(7/11)Δ. It cannot be positive. The witness is an actual present representation; no extremal numerical LP result is required. An initial floating LP found the witness, and the standalone exact check certifies its identities.

At support six, one explicit solution is

    H_6 = (31/4) H_(2) -12 H_(2,2)
          +7 H_(2,2,2) + (1/6) H_(3).

Exact evaluation on all 56 actual irreps gives equal target gap1, every nontrivial eigenvalue ≥1, kernel27, and maximum59/2. It is globally positive and support-optimal among signed central class sums, but individual local coefficients are signed and the high overall bandwidth is a tradeoff. An even-permutation-only signed support-six repair also exists, with gap1 and kernel32 including the sign sector; the full S11 solution above avoids the latter. Negative coefficients here denote coherent Hamiltonian terms, not negative probabilities.

For comparison, a cubic positive spectral filter of the old H_(3) also works: with a=3/10,b=6/11, f(x)=x[(x-a-b)^2+ab] gives equal f(a)=f(b)>0 and preserves its kernel. Degree two with f(0)=0 and f(a)=f(b)>0 is impossible on the actual H_(3) spectrum because it is proportional to x(a+b-x), which is negative at the present (6,5) energy21/22>a+b. The degree-three filter may involve products on up to nine ray labels and is less local than the explicit support-six signed parent or support-seven frustration-free projector parent.

## 3. Exact all-order native two-source transparency, not just a matched force Hessian

Fix a single transposition e and two distinct replicas a,b. Let A=g_a(e), B=g_b(e), commuting involutions. Their full algebra is span{I,A,B,AB}. On the two-dimensional subcode given by either repeated paired Casimir value λ=7 or λ=15, all compressions are scalars:
    P_sub A P_sub=P_sub B P_sub=s P_sub, s=4/11,
    P_sub AB P_sub=(λ/55)P_sub=cP_sub.
Every product of algebra elements stays inside this span, so the entire fixed-source algebra is perfectly jointly correctable on that subcode.

The diagonal conjugation orbit of each nonidentity algebra element A(e), B(e), A(e)B(e) is the same two-subset permutation module. Therefore the repaired H_7, whose energies are 0 on trivial and Δ=2 on the two accessed irreps, satisfies exactly, for every F in this algebra,

    H_7 F P_sub = Δ [F P_sub - P_sub F P_sub].

Proof: averaging the orbit over e projects it onto the global invariant sector; the averages are I, sI, or C_ab/55 on the native code, and these preserve the chosen Casimir subcode. The nontrivial orbit components both acquire the identical Δ. No other representation is reached by this orbit. Multiplying by A or B maps the same cyclic fixed-source space to itself, so the relation remains true after arbitrarily many interactions with those two fixed local sources.

By KL, the exact map from logical subcode tensor abstract syndrome vectors to the physical cyclic space is isometric after quotienting its Gram null space. In this factor, H_7 acts as Δ(I-|v><v|) on syndrome tensor identity on the logical qubit. The physical A,B act only on the same four-sign syndrome space. Thus *any* reciprocal geometry Hamiltonian with arbitrary coordinate-dependent, simultaneous or time-dependent polynomial coupling through these two involutions factorizes on the accessible space as

    I_logical tensor H_syndrome+geometry.

This proves all-order exact protection, state-independent force and geometry dynamics for every input in that actual two-dimensional subcode, including entanglement with external references. It is not merely an adiabatic approximation. The previous C7/C15 weighted force differences and correction-energy timing leak are gone exactly: the energy-outcome trace distance between the duplicated channels becomes zero, and their syndrome return amplitudes are identical for all times.

The full 27D code cannot have universal joint two-source frequency response under any positive penalty merely by spectral equalization, because the *unweighted* joint Gram C_ab/55 itself is noncentral. Spectral transparency implies ordinary KL by summing the energy projections; this exact obstruction survives every attempted parent repair. Our repair makes the previously perfectly-correctable subcode dynamically transparent, not the entire incompatible error family. Different ray transpositions in a long sequence generate additional orbit irreps and are not covered by this fixed-source two-replica theorem.

## 4. Full 27D exact universal force for a correctable single-domain algebra

There is a stronger constructive theorem for any perturbation confined to ONE complete replica, without gap equalization. Let E run over all operators on that replica V (dimension132). The known whole-replica erasure correction gives

    P E†F P = Tr(E†F)/132 P.

The map |ψ>⊗|E> ↦ E^a|ψ> is therefore an exact isometry from the logical space tensor Hilbert-Schmidt error algebra (dimension 27×132²) onto its image, using the normalized Hilbert-Schmidt inner product. Native diagonal group permutations act on this space as

    D(p) E^a |ψ> = (V(p) E V(p)†)^a |ψ>,

since the logical code is invariant. Hence **any** native central group penalty acts as identity on the entire 27D logical register tensor a syndrome superoperator (the class-weighted conjugation action). An arbitrary physical force source F^a on the same replica acts by left multiplication E→FE in the syndrome factor. Consequently the complete time-dependent or time-independent reciprocal Hamiltonian with arbitrary quantum coordinates coupled through that one replica preserves this exact isometric subsystem and is exactly logical-state independent at all orders, not only through a force susceptibility.

This theorem supplies a genuine geometry-syndrome realization of universality for a single correctable domain. The source can exchange energy, excite syndrome states and entangle different geometric coordinates without reading protected logical information. Its limitation is the boundary of the correctable domain: multiple separate replicas do not inherit this property from one-replica correction alone.

## 5. Full finite reciprocal oscillator replay

The previous flat-comparator reduction becomes an EXACT model of the repaired parent's cyclic fixed-transposition space, with Δ=2. Use two oscillator coordinates x,y (frequency one), g=.45,

    H_full = H_7|cyclic + H_x+H_y + g[x(A-sI)+y(B-sI)].

The exact protected logical factor is retained during syndrome exchange. For the two-source subcodes λ=7,15 and for two force coordinates acting on the same fixed transposition of one replica (c=1, full27 logical transparency theorem), compute ground spectra, covariance, negativity of the two reduced geometry modes, and real-time syndrome/geometry evolution. A Bell reference with two logical channels has exactly unit entanglement fidelity because the syndrome+geometry Hamiltonians are identical; numerical duplicate-block overlap checks agree within rounding even with nonzero syndrome occupations.

At oscillator cutoff14:

| channel | exact common mixed energy Hessian | oscillator covariance XY | geometry negativity |
|---|---:|---:|---:|
|λ7 two-source subcode|243/242000|-.000131740065|.0000988666|
|λ15 two-source subcode|-1377/48400|+.00797928445|.000116413|
|same-source full27|-1701/9680|+.0486450887|.0221553402|

Cutoff18 controls agree in covariance to <1e-9. At t=4 the syndrome excitation probabilities are approximately .00845874, .00995047, .01242853 and the Bell fidelity remains one within numerical precision. Thus the repaired parent has nontrivial reciprocal force response and geometry entanglement while preserving the relevant logical information exactly. The two correctable subcodes have different physical susceptibility values from each other; universality holds *within* each domain/subcode, not across every physical species or error architecture.

## 6. Physical interpretation and limitation

The force-as-correction hypothesis now has an explicit constructive condition: a correctable error-domain algebra and a syndrome Hamiltonian acting transparently upon that algebra. The repaired positive local projector parent satisfies this condition for the previously failing native subcodes, and low-support/positivity constraints quantify the cost of doing so.

This does not yet derive gravitational dynamics. When these passive gapped syndrome modes are integrated out, their induced inertia is a positive semidefinite sum of squared transition matrix elements with positive energy denominators, and its exact state independence within the relevant subsystem does not produce ADM's indefinite kinetic signature. The correction-induced scalar/geometry force is a possible universal response mechanism within a protected domain, but assembling universal interactions across distinct matter sectors and deriving the gravitational constraint algebra remain unresolved. Locality here is measured by moved ray labels in the native diagonal-permutation algebra, not by a derived relativistic metric or actual physically local spin network. The support bounds do not rule out noncentral general spin parents, arbitrary ancilla-mediated gadgets, or enlarged dynamical architectures.

## Replay

- python repair.py writes repair.json: exact S11 character/branching multiplicities, all three constructive parent spectra, support lower bounds and exact rational signed-parent infeasibility certificates.
- python dynamics.py writes dynamics.json: exact reduced repaired subcode/single-domain full oscillator dynamics and cutoff checks.

The spectral/branching/support and subsystem results are exact; oscillator values use double-precision sparse eigensolvers and matrix exponential action. The prior code and native force packet provide the exact underlying paired channel spectrum and energy-decomposition witnesses.
