# Ordinary-exchange-only relational readout, arithmetic nonreachability and the screened-clock barrier

The preceding intrinsic detector theorem used a supplied invariant singlet-phase operation to decode the fresh retrieval pair. This pass removes that special decoder gate with an actual finite word of the fixed primitive, and finds a sharp obstruction to making it exact on its encoded conjugate register. A second independent theorem identifies a large unavoidable leakage caused by directly coupling a fully screened singlet clock to data with that same primitive. Thus there is a positive ordinary-exchange route for the readout, but a precise remaining physical barrier to the clock controller itself.

## 1. Encode the conjugate by ordinary fundamental constituents

For internal SU(3), wedge²3≅3bar, with isometry

    |bar i> → (1/sqrt2) Σ_(j,k) ε_ijk |j,k>.

The fresh invariant Bell state on a fundamental B and conjugate C therefore becomes the unique determinant singlet of three fundamental registers B,C1,C2:

    |det> = (1/sqrt6) Σ_(i,j,k) ε_ijk |i,j,k>.

The conjugate encoding is the antisymmetric subspace of the C1,C2 pair. In this way no physical fundamental-to-conjugate SWAP is required, consistent with the project's earlier center-charge obstruction. The previous optimal decoder was a relative phase on the singlet of B⊗C versus its octet, supplied as a Casimir projector interaction.

On the three actual fundamental constituents now use ONLY

    U_ij = (I+S_ij)/2 + ω(I−S_ij)/2,    ω=exp(2πi/3),

where S_ij swaps two ordinary identical fundamental registers. The opposite clock sign complex-conjugates all coefficients in this real permutation basis. Every U_ij commutes with the same simultaneous SU(3) action and conserves total occupancy. There are no external single-color rotations, tunable dwell angles or Casimir-phase decoder gates in this replacement.

The usual Schur–Weyl decomposition is

    3⊗3⊗3 = 10⊗[trivial] ⊕ 8⊗[standard two-dimensional S3]
                        ⊕ 1⊗[sign].

The last two sectors contain B⊗wedge²3. On the standard multiplicity plane, the conjugate code selects the -1 eigenline of S_C1C2. On the determinant singlet every U_ij is ω. Thus this is a precise neutral multiplicity control problem: recover a desired phase on one multiplicity line relative to the sign representation while retaining the global color symmetry.

## 2. Infinite compositional control, but no exact nontrivial leakage-free word

Let the three transpositions in the standard representation be S1,S2,S3. In an orthonormal basis their reflection axes form the three usual S3 directions. The two distinct normalized exchange product has trace

    Tr(U1 U2 / ω)=5/4,

so its eigenvalues are exp(±iφ), cosφ=5/8. The angle is irrational in units of π because 2cosφ=5/4 is rational but not an algebraic integer. The cube (U1U2)^3 has exponent sum zero modulo three, lies in SU(2) on the standard sector and acts trivially on the sign sector. Its powers are dense in a circle. Conjugate this circle by U1: the two axes cannot be parallel, because conjugation by either exchange is a proper Bloch rotation by ±2π/3; an invariant line would have to be an axis of both distinct nonparallel exchange rotations. The two one-parameter subgroups generate su(2) by their Lie bracket. Therefore the zero-exponent words alone have full SU(2) closure in the standard multiplicity representation. One can approximate any desired relative singlet phase on the conjugate-code line while making leakage as small as desired. The zero-angle and opposite-sign branches are handled by the same word and its automatic complex conjugate; selecting an absolute sign is not necessary.

But **no finite nontrivial exact leakage-free singlet-phase word exists in this three-fundamental gate set**. This is an arithmetic statement, not a failed numerical search.

Use the integral standard basis e1−e2,e2−e3. The three reflection matrices are

    S12=[[-1,1],[0,1]],
    S13=[[0,-1],[-1,0]],
    S23=[[1,0],[1,-1]].

Write any word over U12,U13,U23 with exponents 1 or 2 in reduced form, merging consecutive powers of the same generator using U_i³=I. All entries lie in the localized Eisenstein ring Z[ω,1/2]. In the residue field at the inert rational prime 2, F4, the numerator of either nontrivial power U_i is a nonzero field scalar times I+S_i; each I+S_i has rank one, with kernel equal to image. The three kernel/image lines are distinct. The product of any two different successive such maps is nonzero, so a reduced word of length m has exact denominator valuation m on any initial integral vector not lying in the rightmost map's kernel.

For the encoded conjugate line the chosen vector is v=e2−e3, coordinates (0,1). If the rightmost generator is U23, it multiplies v by ω or ω²; strip it. Otherwise v is not in the rightmost kernel, and inductively the numerator acting on v is nonzero modulo 2 throughout a reduced nonempty word. Its output truly has denominator 2^m.

If such a word returned the code line exactly, Wv=λv, unitarity requires |λ|=1 and λ∈Z[ω,1/2]. Since the Eisenstein norm is a²−ab+b² and 2 is inert, any element of this localized ring with norm one is integral: if λ=x/2^m then N(x)=4^m forces x divisible by 2^m (equivalently use the prime valuation of x and its conjugate). This contradicts the nonzero-mod-2 numerator. Thus the only reduced words preserving the line are powers of its own pair exchange U23. Those act on the determinant singlet by the SAME ω phase and cannot create any relative phase.

This obstruction applies only to finite words of this exact fixed-angle gate set on these three fundamentals, with exact return of the encoded conjugate subspace. It does not rule out additional ports, invariant interactions, measurement/postselection, approximate return, or a larger mediated construction. In particular it explains why the established tunable-exchange encoded universality literature ([DiVincenzo et al.](https://arxiv.org/abs/quant-ph/0005116), [Kempe et al.](https://arxiv.org/abs/quant-ph/0112013)) cannot be directly interpreted as an exact finite synthesis theorem for the project's one fixed order-three primitive.

## 3. An actual eight-contact ordinary-exchange decoder beats the full-qutrit witness

We found a short useful word even though exact return is impossible. Define the ordinary pair labels 12=B,C1; 13=B,C2; 23=C1,C2. The chronological decoder word is

    U13, U12², U23², U13, U12².

It has five reduced letters or eight identical primitive contacts. The relative standard-line target for the positive capture sign is -ω on the code line after dividing out the actual sign-sector phase. This word reaches squared vector error 1/64. Its conjugate automatically approximates the opposite sign target, so no orientation selection is inserted.

Execute the previous capture-and-charge-detection protocol: qutrit memory initially I/3; incoming A is entangled with untouched R; controlled order-three capture transfers depolarizing contraction 3/4; detector absorbs A by the same four-level primitive and records occupation, heralding nonzero clock without measuring sign. Inject a freshly initialized determinant singlet B,C1,C2 on the future side. B makes two identical retrieval contacts with M in the headless delay port, so the net retrieval is the inverse of capture. Apply the above eight primitive contacts on the three retrieval constituents, retain B and discard C1,C2. The old M and detector bank are never decoded or accessed by the future reference readout.

Exact Eisenstein-integer amplitude arithmetic (rather than inferred decimal rationalization) gives

    retrieval Bell fidelity = 2107/2304,
    capture-to-recovered Bell fidelity = 6577/9216 = .7136501736,
    retrieval conjugate-pair final leakage = 21/2048.

The last probability is actual leakage out of wedge²3 in the two discarded auxiliary constituents for Bell input to retrieval. It must not be confused with a fully leakage-free protected logical gate. Since those constituents are discarded, physical output B is still a valid qutrit; the full observable fidelity includes the leakage automatically. No postselection on their pair irrep is used. The exact optimal supplied-phase decoder from the previous pass had 13/18=.7222222222; this ordinary-exchange-only word retains almost all of that margin and still exceeds the two-level witness threshold 2/3 by exactly

    433/9216 = .04698350694.

This proves the same full three-level coherent data-memory requirement against arbitrary classical side memory. An actual charge herald p_click converts it into joint probability violation p_click·433/9216. For an initially fully unbiased coherent three-branch clock and one detector, p_click=1/2, giving unconditional joint Bell probability6577/18432 and violation433/18432≈.02349175. Zero-clock branch automatically fails the charge detection. Both signs give identical fidelities without measuring them because the entire determinant preparation, ordinary-swap word and final relational Bell measured projector are real except the shared conjugate primitive.

The program can be embedded spatially as eight fixed pair-contact stations addressed by the traveling B,C1,C2 packet bundle. Each successive local station couples the prescribed two packet rails with the SAME primitive, while counterpropagating transport and the earlier delay buffer supply ordinary locality. This is a fixed spatial program geometry, not a derived autonomous selection of that program or a fresh proof of translation without compensating transport rails. The verifier executes the eight chronological local interactions and the full closed detector state, not a new complete many-packet routing lattice.

The actual decoder synthesis is thus ordinary exchange only. The final detector still measures invariant singlet charge; its neutral pointer coupling and fresh initialized records remain explicit resources. This is a stronger physical route than injecting a separate Casimir phase but does not resolve the microscopic mechanism coupling the retained clock to every exchange.

## 4. Exact screened-clock cross-exchange leakage theorem

Suppose one tries to realize that neutral clock as an actual SU(d) screened system of several fundamentals. Let P_C project to ANY subspace of its total-singlet multiplicity sector, not necessarily the entire singlet sector. For any local constituent i and matrix unit E_ab there,

    P_C E_ab^(i) P_C = (δ_ab/d) P_C.

Proof: both bra and ket of every compressed matrix element transform trivially under global SU(d), while E_ab transforms under fundamental conjugation. Averaging that one-site operator over SU(d) maps it to its trace times I/d. This equality holds for all singlet multiplicity bra/ket pairs, including different logical clock states; it does not require choosing a particular singlet basis.

Take an external fundamental data register D. By the standard swap expansion S_iD=Σ_ab E_ab^(i)⊗E_ba^(D),

    (P_C⊗I) S_iD (P_C⊗I) = (P_C⊗I)/d.

Consequently the ordinary native pair gate U=aI+bS between a single physical clock constituent and data compresses to the exact scalar a+b/d. For every normalized joint clock/data state in the screened input subspace, including arbitrary logical correlations, its probability of remaining in that subspace is

    |a+b/d|² = |a|²+|b|²/d².

The interference cross term vanishes since a b* is purely imaginary. For the native t=|b|²=3/4, d=3, the probability of exiting the fully screened clock sector is

    1−|a+b/3|² = (3/4)(1−1/9) = 2/3.

This is state-independent and enormous. Even a larger singlet multiplicity encoding does not change the one-contact result. A direct elementary exchange which preserves the screened subspace cannot implement a nontrivial logical clock-data control: its projected action is scalar, and the only power of this pair gate returning all screened inputs exactly is U³=I. A screened projection after each contact would likewise erase the desired nontrivial control; it changes the model into a scalar probabilistic gate. This is not a universal no-go for a virtual multiconstituent effective interaction or a sequence temporarily visiting unscreened sectors and returning, or for an adjoint multiplicity clock whose gauge representation is not a singlet.

The concrete verification constructs six fundamental qutrits, spanning their five-dimensional total-singlet multiplicity by ten two-determinant partitions. For every one of the six possible constituent-to-data swaps, the compressed matrix on the full 15-dimensional screened-clock/data product equals I/3 within 2.78e−16, and the cross-exchange leakage Gram matrix equals (2/3)I15. Thus the no-go is not a handwaving invocation of gauge protection: it is an exact quantitative interaction obstruction in the actual neutral multiplicity resource.

It also exposes a important operational tradeoff. Pure singlet protection against collective color rotations makes all single-constituent color matrix elements informationally trivial; the clock can be manipulated freely inside neutral multiplicity via collective exchanges, but reading or driving external data through just one constituent cannot preserve its full screening. To derive an autonomous controller one must discover multiconstituent virtual controls, use unscreened excursions with protected recovery, or alter the elementary local resource. The present decoder construction does not make that choice for the theory.

## 5. Relation to intrinsic events, literature and previous results

The previous charge herald still defines the event, not an absolute color basis. The old A is absorbed into a number-conserving detector and irreversibility is operational (detector never participates in future station), not a nonunitary global law. The frame-free relationship remains relevant to single-photon hypotheses only conditionally: if original detection destroys the sole coherent carrier and no persistent quantum resource remains, old-reference Bell fidelity cannot exceed1/3 after a fresh independent input. The present protocol exceeds2/3 and explicitly supplies the needed memory M, along with a fresh determinant ancilla, neutral clock and ordinary exchange decoder. It is a falsifier for a constrained memory-free ontology, not a deviation from ordinary quantum mechanics, and the internal SU(3) labels do not imply physical photons carry color.

Repo searches for three-qutrit exchange multiplicity, Eisenstein leakage and screened neutral clock found [earlier native exchange/history work](https://github.com/wilcompute/W33-Theory/blob/8bf3eaa81c36796ec2fb1b71a020cc424546eb04/analysis/TOE_20261206_NATIVE_EXCHANGE.md), [the reciprocal neutral multiplicity/center-charge obstruction](https://github.com/wilcompute/W33-Theory/blob/8bf3eaa81c36796ec2fb1b71a020cc424546eb04/analysis/rocky_toe_replays/local_causal_phase_seams_20261231/clock.md), and [Eisenstein arithmetic/singlet related results](https://github.com/wilcompute/W33-Theory/blob/8bf3eaa81c36796ec2fb1b71a020cc424546eb04/analysis/2026-11-27_native_exchange_replica_monopole_bridge_injection.md). The last pass's intrinsic detector used a supplied exact invariant singlet phase. The new results are the concrete all-exchange replacement, fixed-angle arithmetic nonreachability proof, and screened-clock leakage theorem. They do not duplicate the existing neutral adjoint control or the standard tunable-exchange construction.

Replay OPENBLAS_NUM_THREADS=1 python temporal.py. Verifies the exact rational fidelity/leakage using an integer-pair representation of the Eisenstein amplitudes; 1,022 reduced mod-2 word checks; numerical multiplicity target error; four actual closed 104,976-dimensional detector/clock/reference configurations; and the full six-fundamental singlet/data compression and leakage matrices. The two substantive remaining resources are the initialized neutral clock-control gate and its geometry-selected pair routing program; a genuinely microscopic, fully screened clock-to-data controller is not claimed. No hardware, physical photon anomaly, or complete TOE is asserted.
