# Sharp noisy temporal hybrid memory benchmark
## A new operational falsifier for a bounded one-photon process

Prior W33 investigations characterized causal stabilizer combs and derived the exact selected-cut cost `C floor(q/3^e) >= 3^c` for simultaneously conveying pure temporal Bell factors and perfectly copied classical trits (see `analysis/rocky_toe_replays` and Life's "exact physical hybrid memory" section). The prior approximate bound for the Bell factor alone was q/D. Here we solve the **joint approximate test** without assuming stabilizer structure or a particular channel. We then implement a concrete two-memory comparator with the project's existing fixed order-three exchange and protected three-share qutrit record.

Established background: [Bisio, D'Ariano, Perinotti & Sedlák, Memory cost of quantum protocols](https://arxiv.org/abs/1112.3853) (classical assistance and global optimization) and [Terhal & Horodecki, Schmidt number for density matrices](https://arxiv.org/abs/quant-ph/9911117) (Schmidt-number witnesses). The bound below concerns an explicitly chosen temporal cut and event score, not the minimum global memory cost of arbitrary combs.

## 1. Event and resource assumptions

At early time independently sample a uniform classical label x in {1,...,K}. Give the process that label and half A of an independent maximally entangled D-dimensional pair R,A; R is an external retained reference unavailable to the process. Completely absorb/discard all old carriers and impose a causal break; the future read apparatus receives independent fresh blank inputs. The only process degrees of freedom crossing this declared cut are a coherent memory of dimension q and at most C distinguishable classical labels a. Fresh ancillas are free on either side; no uncounted cross-cut entanglement, reference, or side-channel messages. Shared classical randomness independent of the trial does not strengthen the bound because it is convex.

The future output is a classical guess y and D-dimensional B. Score the joint event y=x AND a projection of R,B onto the original D-dimensional Bell state. A missed output, detection failure or rejected trial is scored zero. The resulting **unconditional** joint score is F (not normalized by the number of accepted trials). Both endpoints can be trusted independent intervention stations; this is not a device-independent claim.

A general encoder with classical input x is a CP instrument E_{a|x}: Mat_D→Mat_q. A general decoder for memory label a is a CP instrument D_{y|a}: Mat_q→Mat_D. Denote their Kraus operators A_{a i|x} (q×D) and B_{y j|a} (D×q). The usual channel Bell overlap yields

    F = (1/(K D²)) Σ_{x,a,i,j} |Tr B_{x j|a} A_{a i|x}|².

This identity includes arbitrary quantum measurement, feedforward within each side, early or late local transient workspace, and correlated decoding; it does not assume a depolarizing channel.

## 2. Joint bound

Let r=min(q,D). Since AB and BA have rank at most r, cyclicity of trace and the singular-value Cauchy bound imply

    |Tr BA|² = |Tr AB|² <= r ||AB||_F².

For each fixed x,a, the trace-nonincreasing encoder instrument implies

    Σ_i A†A <= I_D,

and for fixed a the decoder is complete, Σ_{x,j} B†B = I_q (or <= if it can fail). Therefore

    Σ_{x,i,j} |Tr B_{x j|a} A_{a i|x}|²
      <= r Σ_{x,j} Tr B† (Σ_i A†A) B
      <= r Σ_{x,j} Tr B†B
      <= r q.

Summing over at most C branch labels gives the new classical/quantum **joint** bound C q r/(K D²). Independently each branch Choi vector has Schmidt rank <=r; its Bell overlap is <=r/D times its trace. Summing correct branches, whose total trace <=1, proves

    F <= min(1, q/D, C q min(q,D)/(K D²)).

For q=1 this reduces to a simultaneous classical-message-and-estimation bound; for C=1,K=1 it gives the square q²/D², strictly stronger than Schmidt counting q/D. The square can also be understood from cyclicity: the trace of the superoperator D∘E on dimension D equals the trace of E∘D on dimension q, and the latter is <=q² for a TP channel.

If conditioning on an observed success event of probability p_acc, then p_acc F_cond <= bound, not F_cond alone. A prior perfect event-conditioned result cannot be used without these lost trials. The assumptions are essential: if an uncounted pre-shared D-dimensional Bell pair links the endpoints, teleportation can carry the state using only D² classical values across the cut. That additional entangled carrier violates the hypothesis. Ordinary optical modes and matter environments must be included in q if they remain accessible to the decoder.

## 3. Exact achievability for prime-power memory dimensions

For D and q powers of the same prime, either q divides D or D divides q. No limitation on the integer K or C is necessary.

* q<=D: split each possible input label's D-dimensional Bell-input space into D/q orthogonal q-dimensional sectors. Allocate each available classical memory value a to a distinct (x,sector) until min(C,KD/q) are allocated. The corresponding encoder projects and isometrically compresses that sector; decoder embeds it and returns x. Each allocated branch contributes exactly q²/(KD²). Complete every encoder with deterministic discard Kraus operators from unassigned basis coordinates into an arbitrary branch. Any such leftover input either gives a wrong label or a traceless composed Kraus operator because its source basis vector lies outside the selected decoder sector. No additional Bell score arises. The sum is min(C,KD/q)q²/(KD²).
* q>=D: each classical value a carries q/D mutually orthogonal D-dimensional memory blocks. Allocate min(K,Cq/D) labels to distinct blocks; matched encode/decode is perfect and mismatched labels score zero. Unused encoder and decoder components are completed by replacement Kraus operators. Score=min(1,Cq/(KD)).

These equal the bound, hence it is the exact optimal noisy joint score for qutrit-power memory dimensions. This refines the earlier exact-perfect selected-cut resource theorem by giving a quantitative threshold for genuinely noisy nonstabilizer protocols. Nondivisible dimensions obey the converse, but we do **not** assert its tightness there.

The independent verifier explicitly constructs complete Kraus instruments and computes their trace expression in 288 dimension/resource settings, with exact-zero numerical discrepancy at printed precision. It additionally runs 216 random complex complete instrument pairs (including nondivisible dimensions), all below the bound. For D=9 (two qutrit Bell factors), K=3 and a single qutrit memory q=3:

| C | maximum unconditional joint score |
|---:|---:|
|1|1/27|
|2|2/27|
|3|1/9|
|5|5/27|
|9 or more|1/3|

A measured F>1/3 rules out **one qutrit** across this cut even with unbounded classical memory, not every higher-dimensional single optical particle. F>1/9 already rules out q=3,C=3. In general the witness can trade a measured score for a lower bound on q or C, but this one experiment alone cannot establish a nine-dimensional minimal memory from a score near .373.

## 4. Constructive no-postselection native-exchange experiment with protected records

Use the project's primitive

    U=P_sym + ω P_anti, ω=exp(2πi/3), U³=I.

There are two sequentially arriving independent qutrit inputs A1,A2, each half of a reference Bell qutrit. The two stationary memories M1,M2 are independently maximally mixed (blank mixed state), and the independent label x is retained in one classical trit. Capture each input by one U exchange with its allocated memory. Discard both old outgoing mobile carriers permanently. At the gap, each memory can be encoded into the earlier three-share qutrit secret-sharing code

    V|j> = Σ_a |a,a+j,a+2j>/sqrt(3),

all arithmetic mod 3. On known erasure of share s, the two surviving coordinates h,k give j=(y−x)/(k−h), initial offset a=x−hj, and erased share z=a+s j. Reversible two-share permutation decoding (j,z) and discarding z returns the identity channel exactly. This is verified on every logical matrix unit for all three erasures and on all nine pairs of memory-erasure locations.

At retrieval, each independent fresh B1,B2 is maximally mixed, and interacts twice with its corresponding recovered M via U (same as U†). Tracing the remaining memory gives the observed outputs. The transfer channel of a single partial swap with an independent maximally mixed blank is depolarizing with contraction |(1−ω)/2|²=3/4; both capture and retrieval therefore give η=9/16. The verifier forms actual Kraus operators from the 9×9 unitary and verifies the composite channel for all nine matrix units. Single-pair Bell fidelity and unconditional two-pair score (with perfect copied label) are

    F1=(1+8η)/9=11/18,
    F_joint=F1²=121/324=.3734567901.

No first-output color event or postselection is required. The 9 physical known-loss cases give this same score using ideal encode/recover. It exceeds 1/3 by 13/324=.04012345679, ruling out a single qutrit after the gap **under the declared resource assumptions** even if all classical data are free. The comparator deliberately uses two independent memories; it is not asserted that actual photons already exhibit this behavior. It also supplies the code operations, label memory and port assignment, not autonomously generated spatial routing.

For identical independent per-memory depolarizing contraction λ during the gap, the score is [(1+4.5 λ)/9]². Required λ> (2/9)(3√3−1)=.932478316. For independent whole-trial losses with failure score zero, full acceptance must exceed (1/3)/(121/324)=108/121≈.892562 to reject q=3 regardless of C. For arbitrary selective losses, evaluate directly the unconditional score rather than multiplying an assumed independent acceptance rate.

## 5. A local Weyl alternative to a final four-qutrit Bell analyzer

For a qutrit, with X cyclic shift and Z diagonal clock,

    P_Bell = (1/9) Σ_{a,b∈F3} X^a Z^b ⊗ (X^a Z^b)*.

Choose the Weyl direction uniformly and independently for each reference/output pair *after* the recorded gap. The parties measure their own local unitary eigenvalues (cube roots of unity); combine the outcomes by their product across both pairs and use its real part, multiplied by the indicator that y=x. Label failure or loss gives score zero. There are 81 pair-of-Weyl settings and the individual score lies in [-1/2,1]. Its expectation equals the joint Bell score, without assuming channel symmetry. The verifier constructs every Weyl-product spectral projector and checks the twirl identity. For the protected ideal comparator the combined phase outcome probabilities are (.5823045267,.2088477366,.2088477366), yielding exactly 121/324. This uses trusted reference/basis calibration, not arbitrary hardware-free Bell measurement, and cannot be called a device-independent test.

For independent Bernoulli joint-event trials, a one-sided Hoeffding p-value at the expected mean and worst null score 1/3 would be below .01 after at least 1431 full trials. The local signed estimator's wider range gives 3219 at the same predicted mean; these are conservative sample targets **at the predicted observed mean**, not guarantees of statistical power or a necessary count in an experiment. Collect and retain every trial rather than only Bell-projection successes. A martingale version is possible if the resource bound and independent setting apply conditionally to every trial; cross-trial retained state must then be included or independently reset.

## 6. Interpretation boundary

"All photons are one" is not a definite finite-memory assumption. A hypothetical one-photon account with arbitrary internal dimension, environment memory, preshared entanglement and ordinary QED-equivalent operational channels remains experimentally indistinguishable by this experiment alone. This is a falsifier for a **specific bounded persistent qutrit process** through a forced causal break, not a proof of that ontology or a prediction of nonstandard electromagnetic physics. Independently prepared delayed input carriers and a verified reference are necessary; the protected comparator explicitly uses ordinary quantum mechanics and provides the extra persistence. A physically distinct prediction requires a specified mechanism/bound for its optical degrees of freedom or an intervention-dependent deviation from ordinary QED.

Replay: `OPENBLAS_NUM_THREADS=1 python temporalwitness.py`. Deterministic JSON records all tested resource thresholds, actual Kraus comparisons, known-loss cases, calibrated gap dephasing and statistical thresholds.
