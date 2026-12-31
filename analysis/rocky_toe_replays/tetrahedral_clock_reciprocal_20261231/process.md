# Recoverable non-Abelian temporal holonomy: the exact quantum/classical record budget

The earlier record-geometry theorem established that a pure unitary qutrit Choi record has no local Abelian Berry curvature, while arbitrary geometry of a hidden Stinespring dilation can be invisible to the input/output channel. This pass turns the latter obstruction into an actual operational discrimination experiment. The same nonunitary qutrit channel supports a physical rank-three memory geometry with noncommuting loop operations; the experiment specifies exactly which quantum and classical records are needed to recover it, and how much discrimination is lost when each record is unavailable.

## 1. A fixed mixed channel with a moving physical dark memory

Let the input and visible output be qutrits. Use the actual isometry

    V|j> = |j>_S ⊗ |j>_M, j=0,1,2,

where M is a four-level physical carrier with a three-dimensional encoded dark subspace initially orthogonal to bright level |3>. Tracing M gives the completely dephasing channel Δ(ρ)=diag(ρ), with Choi rank three. The memory is a specified physical system, not merely an unused index of a Choi vector. The isometry can be extended to a unitary on the same finite output hardware when the memory is prepared blank.

Now choose any controlled path of normalized bright rays b in C⁴. The instantaneous dark projector is P_b=I−|b><b|. Its rank remains three. For two neighboring rays b,c with nonzero overlap, define the full ambient unitary by the polar part of

    D=(I−|c><c|)(I−|b><b|)+|c><c| |b><b|.

It exactly maps the dark subspace of b into that of c; its restriction is the positive-overlap minimal comparison map. This is the standard discrete polar/projector connection, related to Kato parallel transport; non-Abelian holonomic computation is established mathematics [Zanardi and Rasetti](https://arxiv.org/abs/quant-ph/9904011). The project-specific task is to place such an actual memory connection within a fixed temporal channel and derive the resource/readout distinction, rather than assert that any hidden Kraus gauge has physical curvature.

For a normalized vector v in the original dark subspace, perform the bright-ray triangular loop

    e3 → (e3+v)/sqrt2 → (e3+i v)/sqrt2 → e3.

Every comparison acts identically on the two dark directions orthogonal to v. In the active two-plane span(e3,v), the bright parallel-transport phase is the product of the normalized successive overlaps, e^(−iπ/4); the determinant-one polar rotation of the two-plane gives the opposite phase e^(iπ/4) on the complementary dark line. Repeating the triangle twice yields the rank-one dark phase

    U_v=I+(i−1)|v><v|.

The supplied polar comparisons are exact finite unitaries, not a claim of adiabatic implementation at arbitrary speed. Choose v=e0 and v=(e0+e1)/sqrt2, producing matrices A and B on the original dark qutrit. They do not commute; the relative order unitary

    C=(AB)† BA

has eigenvalues (exp(iπ/3), exp(−iπ/3), 1). Both loop sequences end in the SAME physical dark projector. The determinant-one two-dimensional block has half trace 1/2, and the untouched dark direction contributes one, giving tr C=2 exactly.

For any physical unitary H on the retained memory, the isometry (I_S⊗H)V gives exactly the SAME visible channel Δ. Thus an observer restricted to released visible output cannot distinguish the two orders, even with independent entangled inputs, regardless of tomography precision. The difference here is an actual implemented memory unitary accessible in a later causal retrieval, not a mere mathematical choice of a Kraus representation. If that memory is forever inaccessible, the operation is operationally invisible.

The minimum ambient dimension for this type of nontrivial rank-r projector geometry is r+1: when D=r the projector is identically I and the polar-comparison connection is trivial. The single bright level makes the construction possible and supplies arbitrary rank-one phase loops, which generate U(r) by spectral decomposition. For a full qutrit memory, four levels are thus necessary and sufficient for nontrivial projector-geometric holonomy of this type. This is not a prohibition on arbitrary *supplied dynamical* qutrit unitaries in three levels.

## 2. A released-output erasure record preserves the qutrit coherently

For each input j the visible register S contains its which-color label; if S is simply discarded, the memory itself is dephased. But before releasing/destroying S, measure it in the mutually unbiased qutrit Fourier basis |f_k>=Σ_j ω^(kj)|j>/sqrt3. On the independent reference and retained M the unnormalized conditional Kraus operation is

    K_k = Z^(−k)/sqrt3,

with each outcome probability 1/3 even for unknown entangled input. A single classical trit k is sufficient to apply Z^k to M and restore the entire input coherently before any geometry loop. This correction does not depend on which loop order will be chosen later. The output has been measured and released; no uncounted coherent access to it is required during the memory transport.

Equivalently, if the correction is deliberately postponed until after a known holonomy H, the appropriate correction is H Z^k H†; the recovered map is still H on arbitrary inputs. The physical order-discrimination experiment uses the first arrangement (correct before the loop selector), avoiding any circular choice of recovery depending on the unknown loop order.

This is a specific environment-assisted correction protocol using a Fourier erasure record, a known general principle [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025). The new quantitative result below is a sharp record-budget theorem for this actual channel and the geometric-order discrimination ladder it induces.

## 3. Exact minimum classical record alphabet and fidelity tradeoff

Suppose S can only be measured with a POVM having at most m classical outcomes; output S is then inaccessible. Give the receiver arbitrary conditioned CPTP recovery on the retained memory, which is at least the logical qutrit. Let E_l be the POVM effects on S. The unnormalized conditional reference/memory Choi operator, before the known H, is

    J_l=(1/3) Σ_(i,j) (E_l)_(j,i) |ii><jj|.

Since 0≤E_l≤I, J_l≤P_MC/3 where P_MC=Σ_j |jj><jj| projects onto the maximally correlated sector. For any trace-preserving recovery R_l the Bell effect B_l=(Id⊗R_l†)(|Bell><Bell|) is positive, and tr B_l=1 because R_l is trace preserving and the Bell marginal is I/3. Thus each classical outcome contributes at most

    tr(B_l J_l)≤tr(B_l P_MC)/3≤1/3

to unconditional entanglement fidelity. Summing gives the exact bound

    F_ent ≤ min(m/3,1).

It is attainable for m=1,2,3: start with Fourier outcomes, group them into m nonempty bins and correct one representative per bin. Corrected representative contributes probability 1/3 and the other relative Weyl phases have zero trace, hence zero Bell overlap. The optimal deterministic fidelity is exactly 1/3,2/3,1. The same result holds after a known holonomy (undo it for the fidelity test). It is not merely a bound for one fixed readout basis but for arbitrary POVMs of that many outcomes and arbitrary conditioned channels.

Consequently deterministic exact recovery requires at least three accessible classical labels. One heralded Fourier label can recover perfectly conditional on success 1/3, but does not give deterministic recovery. If all outcomes are accepted while only two labels survive, the best unconditional fidelity is 2/3. A further exact constraint is logical memory dimension ≥3 for perfect recovery of a qutrit with arbitrary independent reference, since a lower-dimensional coherent channel, supplemented by classical records, cannot transmit full Schmidt number three across the causal break. This is simultaneous with the four-level physical dark-carrier requirement for geometric rank-three holonomy; their meanings differ. There is no claim that a general non-geometric holonomy needs four physical levels or that all channels need a separate trit classical record.

## 4. Observable non-Abelian order: three access levels have distinct exact discrimination powers

Suppose the two equally likely physical loop orders AB and BA are chosen only after Fourier erasure and correction, or after the classical record has been intentionally discarded.

* **Only visible output, no retained memory:** both hypotheses are exactly Δ, so best success is 1/2 even with arbitrary ancilla. The geometry remains invisible.
* **Retained memory, classical correction record lost:** the two channels are H0∘Δ and H1∘Δ. The input is dephased before the holonomy, so any joint input/reference produces a convex mixture of classical j-conditioned reference states and H_a|j> outputs. Convexity of trace norm upper-bounds discrimination by the best basis-state pair. Here the diagonal entries of C are (1−i)/2, (1+i)/2, 1 up to the commutator convention, so best pure-state trace distance is 1/sqrt2, attained by either j=0 or 1. The optimal equal-prior success is exactly (1+1/sqrt2)/2≈.853553. Retaining memory alone does reveal some loop-order information, but not all.
* **Full coherent memory and classical Fourier record:** deterministic erasure correction gives the two unitary channels H0,H1. The numerical range of their relative unitary C is the convex hull of its three eigenvalues, whose nearest point to zero has modulus 1/2 (the midpoint of e^(±iπ/3)). A pure equal superposition of the two extremal eigenvectors attains it. Thus the maximum trace distance of their outputs, even with any auxiliary reference, is sqrt3/2, and optimal equal-prior success is exactly (1+sqrt3/2)/2≈.933013. An ancilla is not needed for this optimal binary discrimination because an input superposition already realizes the extremum.

An explicitly reference-based W33-compatible alternative is the qutrit Choi Bell experiment, using independent input reference and output basis. Its two corrected pure Choi vectors have squared overlap

    |tr C|²/9 = 4/9,

and equal-prior optimal Helstrom success (1+sqrt(5)/3)/2≈.872678. Testing the Bell projector corresponding to one calibrated loop order gives certainty for that order and false acceptance 4/9 for the other. The overlap is a gauge-invariant trace quantity under a common dark basis change and can be reconstructed without physically implementing an unknown-order adaptive inverse. A pure output-only channel Choi matrix before memory retrieval contains none of this distinction.

The qutrit Fourier and Z correction here are native Clifford controls. The corrected reference/output qutrit Choi system is the actual two-leg W33 tomography setting, not proof that a bare temporal carrier has two simultaneous physical factors. Its 80 nonidentity Pauli tensors form an orthogonal operator basis, organizing into 40 projective directions and 40 maximal commuting W33 lines; the verifier independently constructs these exact counts. These contexts suffice for complete Choi reconstruction after retrieval. The four-level geometric memory, released-output erasure measurement and physical loop selector are additional resources outside a bare W33 Pauli context; the distinction is the object of the result.

## 5. Source and prior-work reconciliation

Repository searches for “holonomy dephasing Stinespring”, “dark projector polar holonomy qutrit”, and “environment assisted classical feedback dephasing” found the earlier [finite common Stinespring memory construction](https://github.com/wilcompute/W33-Theory/blob/a5ac720863ffea80e5bb86b083eb1a8dca666042/analysis/2026-11-19_native_qutrit_memory_Welch_G2_real_causal_dual_SU3_calibration.md), [actual collision-record protection](https://github.com/wilcompute/W33-Theory/blob/a5ac720863ffea80e5bb86b083eb1a8dca666042/analysis/rocky_toe_replays/oriented_record_momentum_coupling_20261229/temporal.md) and [retained-controller classical context erasure](https://github.com/wilcompute/W33-Theory/blob/a5ac720863ffea80e5bb86b083eb1a8dca666042/analysis/rocky_toe_replays/reciprocal_optical_records_20261229/control.md). These already use environmental feedback and distinguish hidden/coherent records. The present result is the explicit non-Abelian rank-three projector holonomy behind IDENTICAL visible dephasing maps, the exact outcome-number recovery tradeoff, and the sharp access-dependent order discrimination probabilities. It extends the immediate pure-Choi record-geometry obstruction, not a claim to discover Stinespring feedback or Wilczek–Zee holonomies themselves.

Replay OPENBLAS_NUM_THREADS=1 python process.py. Constructs actual four-level polar comparison unitaries on two loop paths; checks rank return and exact phase/eigenvalue structures; constructs the physical 12×3 Stinespring isometry; verifies visible channel invariance on 64 random qutrit states under all three memory operations (maximum residual1.78e−15). Verifies independent-before-loop Fourier correction and optimum one/two/three-label fidelities, 330 arbitrary random POVM/recovery branch inequalities, exact binary order-discrimination metrics and W33 line census. No physical hardware, autonomous bright-state control, physical gravity gauge geometry, or bare single-photon anomaly is claimed.
