# Reversible feedback repair: exact coherent completion, finite records, energy and real processor retries

## Context

The previous `repair` packet reconciled the latest parallel copying law with an explicit six-neighbor quantum eraser: the proposed (1−g)n+g n² weights are conditional on a Fourier-heralding outcome. Unconditioned copying has linear weights, and physical attempt time differs from completed-repair time. The adjacent `monitor` and `exchange` packets also showed that readable records can change transport and even pump energy. Rather than interpret the normalized copying law as a free autonomous irreversible operation, we now construct a bounded-depth coherent completion mechanism, explicit reversible feedback with batteries and history slots, a finite-memory/energy obstruction, and exact nonperturbative retry accounting for the actual previously verified distance-nine Choi factory. The original neighbor copying remains a *classical law label* comparator, not cloning of unknown quantum states or a derived fundamental force.

Quantum amplitude amplification is established ([Brassard–Høyer–Mosca–Tapp](https://arxiv.org/abs/quant-ph/0005055)); the thermodynamic accounting is conditioned by [Reeb–Wolf's Landauer equality](https://arxiv.org/abs/1306.4352) and [del Rio et al. on quantum conditional entropy](https://arxiv.org/abs/1009.1630). The quantitative applications to the native copying law, finite feedback clock, and actual Choi verifier are project-specific. No claim of deriving all thermodynamics from geometry is made.

## 1. Deterministic coherent completion of the normalized copying law

Six neighbors carry labels a_i. Prepare uniform path i, copy its classical label into a proposal register, and attach partial marker |e_i>=sqrt(g)|0>+sqrt(1−g)|i+1>. Fourier transform the path. For path output zero and proposal a,

    P(0,a)=[(1−g)n_a+g n_a²]/36,
    p=sum_a P(0,a),     q_a=P(0,a)/p.

The prior work interpreted q correctly as a conditioned probability. Here we ask whether q can nevertheless be realized deterministically, if one is willing to pay for coherent reverse operations and control. Since p lies in [1/6,1], choose a supplied auxiliary flag whose success probability is p*/p, where

    p* = sin²(pi/10) = (3−sqrt(5))/8 < 1/6.

Define good subspace as path zero AND flag one. The prepared state's good amplitude is sqrt(p*)=sin(pi/10). Two Grover rotations (reflection in the prepared state followed by the good-subspace phase flip, equivalently alternating the two reflections in the usual operator order) transform amplitude theta=pi/10 to 5theta=pi/2. Success is now exactly one, with the normalized good component unchanged, hence proposal distribution precisely q. The flag rotation uses the local partition and g to compute p reversibly; exact controlled rotations and reflection gates are supplied operations, not derived from a primitive exchange law. The sequence uses 5 preparation/inverse-preparation queries (A, two A† and two A), plus flags and reflections. If p≥1/4, target p*=1/4 and one Grover iteration suffice (3 queries). If p=1 no amplification is necessary. These are **query-block counts**, not a claim that all gates cost a single fundamental exchange.

The verifier reconstructs all 203 partitions of six labeled neighbors, for g=0,.1,.3,.7,1, and evaluates the actual path/label/marker/flag state vectors. Across 1,015 controls the maximum success and target-distribution residuals are 2.89e-15; the inverse Grover sequence returns the prepared vector as checked numerically. The adaptive schedule uses 1/3/5 queries in 1/376/638 controls. A fixed 5-query schedule is available for every local partition and g in the modeled interval. It is not uniformly cheaper than measured retries: the latter need mean 1/p∈[1,6], and in highly ordered regions may need nearly one attempt. Coherent amplification is an option for a bounded deterministic checkpoint, not a guaranteed energy advantage.

There is a useful exact obstruction to avoiding the p-dependent control. In the usual two-dimensional amplitude-amplification subspace, any fixed finite sequence of alternating good-subspace and prepared-state selective phase rotations has a bad-component amplitude analytic in theta for p=sin²theta, with those phases held fixed. At theta=0 the input lies wholly outside the good subspace, the rotations cannot create a good amplitude, and the bad amplitude has unit modulus. It therefore cannot vanish on any open theta interval (analytic identity theorem). A p-independent fixed finite reflection sequence cannot deterministically amplify the continuum of possible g-dependent herald probabilities. Exact universal completion requires either count-dependent rotations, variable feedback/attempts, extra supplied knowledge, or a different circuit. This is a limitation of the specified oblivious reflection architecture, not a no-go for general computation of q by direct reversible arithmetic.

## 2. Reversible retry and an autonomous internal clock

We reconstruct a concrete coherent repeat network using a compact proposal isometry with exactly the prior instrument's joint success/label probabilities (a fresh synthesis, **not** free erasure of the full path/marker registers). For a two-law 5:1 neighborhood at g=.3, let each proposed attempt be represented by a blank slot plus r=2 failed-law and r=2 successful-law basis labels; local dimension 5. A Householder unitary maps blank to the square-root joint law distribution. Apply it to a fresh attempt slot only if all earlier slots failed. Controlled on this same predicate and the new success flag, swap current center law with the proposed law. The success slot retains the old law. Subsequent slots remain blank, not mistaken for success. This is a genuine sequence of reversible controlled unitaries, despite implementing feedback depending on previous flags. It never overwrites an unsuccessful history.

The explicit 250-dimensional three-attempt circuit (center and three slots) checks every controlled unitary, both initial old states and the global inverse. Since p=1/3, probability of first success at attempts 1,2,3 and exhausted budget is (1/3,2/9,4/27,8/27), and the completed-law marginal is exactly q while an exhausted branch retains the old law. Maximum residual 8.89e-16; the evolved old-state vectors remain orthogonal and the inverse restores them (residual 1.11e-15). Holding an unknown old superposition creates a quantum record rather than cloning it. A single fixed tick operator can shift a four-state internal clock and apply the three controlled steps plus identity at the end. Its dimension is 1,000; the shift-controlled form is unitary. An external observer may use the completion checkpoint, but the clock continues cycling, so it is not a permanently absorbing terminal process.

This distinction is unavoidable in finite autonomous reversible computation. If a finite-dimensional unitary U preserves a subspace S (an absorbing 'finished/clean' region), its restriction to S is injective and hence onto. Unitarity then preserves S-perp too. No state originally orthogonal to S can enter S. A genuinely absorbing ready sector cannot be reached from a disjoint unfinished sector by a closed finite reversible tick. A moving clock checkpoint, measurement/feedback with exported records, an infinite reservoir, or eventual reversal is necessary. It is incorrect to invoke a finite unitary clock as both a closed reversible system and a permanently absorbing repair reset.

Likewise, exact deterministic overwrite of d independent orthogonal old-law states to one common center state must distinguish the old labels in the rest of the closed state space. If L independent old labels are overwritten with a fixed pure resulting center (or a fixed output uncorrelated with history) and everything else claimed reset except the history reservoir, at least d^L mutually orthogonal histories must remain. A finite history space of dimension D is exhausted after at most floor(log D / log d) such worst-case resets. Correlated histories may compress; for independent classical distributions, asymptotic average compression is governed by their entropy. This is a capacity statement, not a particular erase-work theorem in the presence of quantum side information.

## 3. Reversible energy transfer and the equilibrium repair budget

Construct a microscopic energy-conserving feedback step rather than simply deleting energy. Use a center with energies E_x in integer steps of Δ, a degenerate proposal/record register, and battery ladder energy bΔ. For an accepted proposed label a, use the permutation

    |x,a,b> -> |a,x,b+E_x/Δ−E_a/Δ>.

If the shifted battery level would leave its finite range, act as identity. Otherwise the map is an involution, and the inverse shift is always valid. Center-plus-battery energy is exactly conserved. For rejected proposals act as identity. With three labels of energies (0,1,2)Δ and nine battery levels, every one of the 81 basis states verifies involution and exact energy conservation. This model is supplied, but fully reversible; it prevents mistaking a change in center defect energy for destruction of energy.

Combine the controlled swap with a three-slot proposal/flag tape and cyclic four-phase clock. For each attempt apply the energy-conserving swap if the current flag is success and all prior flags are failure; update the clock modulo four. All clocks, flags, old records and battery levels stay explicit. Every one of the 23,328 basis states is permuted energy-conservingly, and all 648 possible three-attempt histories at interior battery level 4 are tested: 567 succeed, every output matches the first successful proposal or initial state if none, and the inverse clock exactly restores every history. This is the classical basis version of a reversible finite quantum controller; preparing fresh tapes or invoking an ideal thermal reset remains a separate operation. The compact coherent retry in section 2 and the energy permutation are separate verified components, not a fully energy-conserving optical amplitude-amplification Hamiltonian.

An exactly solvable thermodynamic obstruction follows for unanimous faithful neighbors: a completed ideal update puts the center in the faithful ground label and leaves its old label on the record. Give one faithful state zero energy and d−1 wrong labels energy Δ. If the old center was Gibbs at inverse temperature beta, its wrong probability is

    q=(d−1)e^(−beta Delta)/Z,    Z=1+(d−1)e^(−beta Delta),
    H(old)=h(q)+q ln(d−1)=beta Delta q+ln Z.

The battery gains mean energy Δq from correcting wrong labels. But an isothermal cyclic reset of the **degenerate classical old-label record**, with no useful correlated side information and bath temperature T, costs at least k_B T H(old) in reversible average work. Therefore the net work extractable in this model is bounded by

    W_net <= Delta q − k_B T H(old) = − k_B T ln Z < 0.

Even though repair releases defect energy, a Gibbs memory cannot be made faithful and have its repair record cleaned for free. The minimum ideal work investment is exactly its free-energy increase k_B T ln Z. Fifteen controls for d=2,3,40 and beta Delta=.1,.5,1,2,5 verify the identity. For a genuinely nonequilibrium old population, replace H by its actual entropy and the sign may differ. With quantum side information, correlated reservoirs or nondegenerate record Hamiltonians the appropriate conditional free-energy accounting differs. For example a coherent stochastic proposal can have negative conditional quantum entropy; we do not apply the simple classical reset formula to it without dephasing/side-information assumptions.

This gives a stringent constraint on the idea 'forces are error correction': a reversible elementary feedback can move released defect energy into a battery or other degrees of freedom, but persistent repair requires an account of low-entropy proposal/record resources, nonequilibrium driving, or correlated information. No gravitational or electromagnetic force law follows from this comparator.

## 4. Exact nonperturbative retry law of the actual verified Choi processor

Prior direct T-Choi work found 517 candidate offline syndrome schedules on the two encoded halves, and a Pareto optimum with full joint checks X(B,C), Z(C), Z(B,C), X(C). Its favorable leading p^5 gate error coefficient came at more offline locations and a first-order rejection rate 552.0667 p. Until now that rejection rate was only a single-fault expansion. To record *all* attempted preparations we calculate acceptance at finite p, without truncating to one fault.

Use the same independent equal-location model: each actual offline Choi CNOT, code-check CNOT, H or destructive measurement fails with probability p; conditional on gate failure choose uniform nonidentity Pauli, measurement failure flips. The code-check ancillas themselves are supplied ideal (their separately verified preparations remain excluded). Compute every single-location syndrome-flag contribution by propagating through the actual checker circuit. For a column of 49-coordinate code, the exact distribution q(y) on m verifier flag bits is the XOR convolution of independent local location distributions, where m is the number of measured verification words (1,2, or4). Different physical address columns are independent in this comparator. Crucially, flag words within a column are correlated: they are never treated as independently noisy.

The concatenated Steane classical check structure makes exact joint acceptance tractable. The 49 coordinates form seven inner Steane blocks. For a 7-coordinate block and m correlated flag words, track each word's 3-bit inner syndrome and one parity bit. The state has 2^(4m) entries (65,536 at m=4). For coordinate j with parity-check vector h_j=j+1 and local flag vector y, XOR the syndrome coordinates with h_j for each set y bit and XOR the parity word with y. This is a finite weighted transfer, repeated seven times. Retain only zero-inner-syndrome states; the resulting unnormalized m-bit distribution Q records their logical parities. Run the same transfer on seven independent Q distributions, corresponding to the outer Steane checks of all seven inner blocks. Sum the zero-outer-syndrome entries to obtain exact total acceptance a(p). Degenerate accepted even errors and correlated verifier flags are included. This is exact finite-probability arithmetic in model structure, evaluated with floating-point summations. Independent exhaustive 2^7 one-word tests verify the transfer. No million/few-fault truncation, independence approximation between words, or Monte Carlo is used.

Four comparison schedules, all offline known-resource checks:

| schedule | offline locations per attempt | a at p=.001 | a at p=.01 |
|---|---:|---:|---:|
| partial X(C) |147|.90371718|.36428943|
| partial X(C), Z(C) |294|.79046996|.09589860|
| full separate |539|.64343972|.01224980|
| full joint |637|.57580201|.00403691|

This reveals a real tradeoff. The full joint schedule had a better leading logical failure coefficient than full separate checks but much larger retry overhead at finite p. For the full joint schedule:

| per-location p | acceptance | mean attempts | mean offline locations | 99%-completion attempts |
|---:|---:|---:|---:|---:|
|.00001|.99449455|1.00554|640.526|1|
|.0001|.94629027|1.05676|673.155|2|
|.001|.57580201|1.73671|1106.283|6|
|.003|.19099534|5.23573|3335.160|22|
|.01|.00403691|247.71403|157793.837|1139|

These are exact independent-column comparator outputs, not calibrated hardware predictions. Ancillary prep retry, actual magic-state distillation cost and final recovery remain additional. At high p the previous leading logical-error expansion is also not a controlled approximation; this table compares retry costs, not finite-p logical reliability.

## 5. Entropy of attempts and diagnostic records

With independent identical fresh attempts of acceptance a, the completion count K is geometric: P(K=k)=a(1−a)^(k−1). Its mean 1/a and exact Shannon entropy are

    H(K)=h(a)/a = −ln a − ((1−a)/a) ln(1−a).

This is the entropy of retaining only the completion count; it is not the full physical history. An independent repeated process with all attempt-level classical diagnostic labels R retained and one success label terminating it has total history entropy H(R)/a by the renewal identity (or by summing the log likelihood over the expected number of attempts). To quantify a concrete reproducible coarser diagnostic, keep first failing inner block index and its full m-word syndrome vector if any inner block fails; otherwise keep the outer syndrome if nonzero; otherwise success. This record is a deterministic compression of the syndrome data, not an instruction to discard other records freely. Its distribution is computed from the same exact transfer: probability for first inner failure at block i with syndrome s≠0 is a_inner^i times the one-inner syndrome probability s; if all inner checks pass, the unnormalized outer syndrome distribution provides the remaining failures. All probabilities sum to one.

For the full joint verifier:

| p | completion-count entropy, nats | retained diagnostic history entropy, nats |
|---:|---:|---:|
|.00001|.034319|.067845|
|.0001|.221176|.566254|
|.001|1.183759|5.785417|
|.003|2.553272|29.964933|
|.01|6.510254|1667.708429|

At p=.01, reporting merely the completed accepted operation omits on average about 247 rejected/accepted attempts and a large potential diagnostic history. If the chosen classical log is reset cyclically as a degenerate memory in a heat bath with no useful side information, the appropriate minimal asymptotic isothermal erase work is k_B T times its entropy in nats, in addition to the gate/preparation energy costs. If the log is retained forever, memory capacity rather than cyclic erasure work is consumed; if it is uncomputed coherently or correlated information is available, a different conditional entropy account is needed. Raw quantum syndrome measurement records and discarded resource states may contain more entropy than this chosen diagnostic. Do not identify this number with an unconditional energy cost of all quantum error correction.

The small-p retry leading rejection coefficient alpha from the prior count is recovered. For a=1−alpha p+O(p²), H(K)=alpha p[1−ln(alpha p)]+O(p² |ln p|). Thus the record cost can have a p log p term even when the accepted gate's logical failure starts at p^5. Leading logical reliability and thermodynamic record cost are different design objectives.

## 6. Falsifiers and remaining autonomy requirements

* Six-path experiment: hold neighboring labels fixed, vary g, measure the prior herald acceptance p and conditioned law q. Bare attempts should show geometric completion time, while a calibrated exact p-dependent two-Grover circuit should have deterministic success distribution q after five preparation/inverse queries. Omitting the flag or using an uncalibrated fixed phase schedule cannot in general give the same deterministic normalized law.
* Processor experiment: under a deliberately randomized independent Pauli fault source at calibrated location p, measure the actual distribution of verifier acceptances and retries. At p=.001 the full joint competitor predicts a=.5758020, six attempts sufficient for 99% completion; at p=.003 it predicts a=.1909953 and 22 attempts. Non-geometric tails or different acceptance under the stated gate sequence would falsify this independent-column/attempt comparator and indicate correlated noise, unmodeled preparation, or an incorrect operational implementation. These observables permit testing the model without relying on a rare leading logical-failure event.
* Energy/records: a finite closed reversible feedback/controller cannot indefinitely reset independent law labels into one absorbing faithful state while restoring every ancillary degree of freedom and exporting neither information nor energy. Unitary orthogonality and the battery permutation give direct checks. For a classical Gibbs feedstock and cyclic degenerate record erasure at T, ideal net work extraction must be negative k_B T ln Z or lower. A reproducible violation under those precise resource assumptions would falsify the model/standard thermodynamic benchmark. Merely releasing local defect energy is not such a violation.

The remaining TOE requirement is to derive the primitive controlled copying/flag rotation, stable-neighbor oracle, energy-carrying clock and refreshable record reservoir from one local closed interaction. Here we have supplied explicit reversible controllers and rigorous resource accounting instead of treating conditional copying, repair completion, and physical elapsed exchanges as identical. No autonomous infinite-world dynamics, universal gravitational mechanism, or validated physical TOE is claimed.

Replay: `OPENBLAS_NUM_THREADS=1 python repair.py > repair.json` (NumPy). Battery and finite-clock permutations are exact integer assertions; amplitude and finite probability transfer checks are numerical with full enumeration of the stated controls. The source does not import previous packet code or baseline result files: it independently reconstructs the prior instrument, actual verifier schedules, and concatenated acceptance transfer.
