# Exact bounded-memory determinant engine and flagged protection

Baseline: master be243d6480803b4b8caf553b1c1947736b364f62, frame_selection_20261229/prep.md establishes global exact anytime determinant extraction with mean d² for uniform rank-d input, but coherent memory grows without bound with elapsed ticks. Parallel compare at this pass found reservation cf6ca0e5772b5c79c5481ac652d53df1fce1c2ce (Pass 13140, no changed files). The new result trades a controllable small exact delay for a finite collision processor, rather than claiming to evade the earlier anytime-optimal lower bound. Primary background: [Bene Watts et al., Anti-symmetrization is cheap and useful](https://arxiv.org/abs/2610.06737), section 1.2 explicitly asks about streaming memory/sample tradeoffs; their low-memory growth-and-discard strategy is the M=1 comparator, not our invention. [Brahmachari et al., Unitary Schur Sampling of Qudits via Random SWAP Tests](https://arxiv.org/abs/2610.02103) and [Bacon, Chuang, Harrow, Efficient Quantum Circuits for Schur and Clebsch–Gordan Transforms](https://arxiv.org/abs/quant-ph/0407082) supply background, not a proof of any particular circuit-level fault threshold here.

## 1. A finite-memory self-contained collision rule

Input records are identical maximally mixed rank-d states rho=P_W/d, for an unknown d-dimensional plane W in C^D (D>d). Fix a positive integer cap M. Store a classical Young diagram lambda with at most d−1 rows, lambda_1≤M, and the coherent irrep V_lambda(C^D), whose conditional state is the normalized projector onto V_lambda(W). Start empty. Each input collision applies the covariant one-box CG decomposition, obtains child mu and writes the outcome. Pieri's rule gives exact branch probabilities

p(mu|lambda)=dim V_mu(C^d)/(d dim V_lambda(C^d)).

If mu has d rows, remove one full height-d column by the equivariant determinant-column isometry from the previous pass; the determinant output is exact and pure. If mu_1≤M and there are fewer than d rows, retain mu. Otherwise mu is exactly lambda plus a top-row box. Undo the CG embedding on that overflow branch and trace out the added leg, keeping lambda. Because the joint overflow state is supported on V_lambda(W) tensor W and is invariant under simultaneous U(W), its old-memory marginal is proportional to the identity on irreducible V_lambda(W); its new-leg marginal is P_W/d. This is a repeatable exact loop (the discarded leg can be correlated, and is not independently fresh).

The resulting memory is bounded by max dim V_lambda(C^D) over the finite rectangle, independent of elapsed collisions; the number of abstract pending shape states is binom(M+d−1,d−1). The step is one fixed time-homogeneous conditional quantum instrument, no externally selected sequence of diagrams. Implementation could use fixed CG/overflow/success gates controlled by internal shape flags and a supply of local input/output slots. These gates, fresh input and blank flags are supplied, not a fundamental autonomous unitary law. The dense verifier explicitly constructs CG content eigenspaces for D=3,4 and checks old and new marginals on 14 random unknown-plane overflow examples, maximum residual 4.68e−16.

## 2. Exact waiting law, speed and asymptotic failure rate

For a failure shape lambda let ell be the number of rows. All non-loop steps add one box; only the top overflow branch loops. Every valid shape is reachable along positive non-overflow transitions. For lambda_1=M, its loop probability from the Weyl dimension formula is

q_lambda = (1/d) product_{j=2}^d [ (M−lambda_j+j)/(M−lambda_j+j−1) ].

The maximum occurs uniquely at the rectangle lambda=(M^{d−1},0) since each factor increases with lambda_j. Thus the exact transient spectral radius and late-time failure root are

q_*= (d−1)(M+d)/[d(M+d−1)] = 1−M/[d(M+d−1)].

Ordering the transient states by total boxes makes the transition matrix triangular. Only one diagonal entry equals q_*, and all other eigenvalues have smaller absolute value; reachability yields a positive coefficient of q_*^n in survival from empty (equivalently lower bound by following any positive path into the maximizing loop then repeating it). The asymptotic exponent increases to the optimal rate as M grows: q_* approaches (d−1)/d. For finite M it is strictly worse; hence no contradiction with the previous growing-memory theorem.

For adding a new row ell+1, the Weyl ratio gives

p_newrow=(d−ell)/d * product_{i=1}^ell [(lambda_i+ell−i)/(lambda_i+ell+1−i)] ≥ (d−ell)/[d(ell+1)].

All lambda_i≥1, so the minimum is the unit-height first column. At any stage the conditional wait for another row is stochastically bounded above by a geometric random variable with this lower-bounded success hazard. Therefore E T_M≤ A_d=d(d+1) H_d−d², attained at M=1 (sum of independent geometric growth waits). Previous global optimum gives E T_M≥d². Cap and optimal protocols have identical success process through at least M samples, since no overflow is then possible. Consequently

0≤E T_M−d²≤ A_d Pr(T_opt>M),

where T_opt is negative binomial (d,1/d); the difference decays exponentially in M at fixed d. The bound uses only the expected remaining delay conditional on any unsucceeded shape after M steps; no monotonicity in M assumed. This gives an explicit sample-memory interpolation, not an optimality theorem for all fixed-memory protocols. A finite cap M=O_d(log(1/epsilon)) is sufficient for mean delay at most epsilon (absorbing polynomial prefactor in exponential). With fixed D,d, Weyl dimension gives coherent qubit cost O(Dd log M) = O_{D,d}(log log(1/epsilon)) plus shape, input and temporary work registers. Unlike uniform-spectrum result, repeated clipping of arbitrary nonuniform rho need not restore the old irrep state; that extension remains open.

Exact rational backwards recurrences compute means, second moments and finite-time success. Examples for d=3,D=9:

| M | peak stored irrep dimension | logical qutrits | mean input records | success by tick 22 | tail root |
|---:|---:|---:|---:|---:|---:|
|1|36|4|13|.87365914|8/9|
|2|540|6|10.25308642|.95555976|5/6|
|3|4950|8|9.51283559|.97536876|4/5|
|4|32670|10|9.23286399|.98274823|7/9|
|6|736164|13|9.05496587|.98804125|3/4|
|8|9815520|15|9.01402379|.98973646|11/15|
|12|616749120|19|9.00098289|.99060569|5/7|

Optimal uncapped success by 22=.9906774, mean 9, but at 22 its worst coherent memory dimension is 960269310 (from prior pass). M=3 is only six percent above optimal mean with eight logical qutrits and independently of runtime. M=12 is within .011 percent of optimal mean and has finite memory.

## 3. Exact record and overflow-entropy balance

Writing all child labels to a classical transcript yields local identity

H(p(.|lambda)) + Σ_mu p(mu|lambda) log2 dim V_mu(W)
= log2 dim V_lambda(W) + log2 d.

When an overflow is discarded, joint state entropy log2 dim V_mu(W) decomposes into memory entropy log2 dim V_lambda(W) and conditional outgoing entropy log2[dim V_mu(W)/dim V_lambda(W)]. At successful extraction, determinant has zero entropy and residual retains the child irrep dimension. Telescoping expected occupancy until absorption yields

H(transcript)+ E S(final residual)+ E Σ_overflow S(discarded leg | old memory)
= E T_M log2 d.

The entropy of an outgoing leg alone is log2 d, not the smaller conditional contribution; its mutual information with the old memory at that collision is log2 d−log2[dim(mu)/dim(lambda)]. This is an exact local-marginal bookkeeping identity, not a proof of global classicalized transcript plus garbage entropy equality (later measurements can dephase correlations with past discarded legs). A fully coherent Stinespring circuit plus unaltered environmental legs instead preserves total entropy. No erasure/heat assertion without bath and side-information access model.

For d=3,D=9,M=3: 15.0775 input entropy bits; 9.11437 transcript, 3.45229 clipped conditional entropy, 2.51083 residual bits. The bounded coherent head exchanges memory cost for actual outgoing correlated information. For M=1 transcript only 7.28421 bits but clipped conditional entropy 13.32030, residual zero, exactly 13 log2 3. A short classical transcript is not evidence of cheap reset.

## 4. Ideal protected engine and precise autonomous-stop obstruction

Every pending V_lambda can be embedded in b(lambda)=ceil(log_3 dim V_lambda(C^D)) logical qutrits. Encode each in recursive H27 [[3^r,1,2^r]]_3. In an explicitly narrow model, before each collision independently erase each physical stored share with probability p; detect erasure locations and attempt ideal recursive recovery. Ignore faults in CG, incoming record, loading, and outputs. The decoder probability of one block being uncorrectable under this recursion is e_0=p, e_{r+1}=3e_r²−2e_r³. If any memory block is uncorrectable, abort the run; otherwise the memory is perfectly restored. Each collision therefore has survival factor s_lambda=(1−e_r)^{b(lambda)}, independent of its quantum contents. The exact finite Markov recursion gives eventual correctly heralded extraction probability A_lambda and number of inputs actually consumed B_lambda:

A_lambda=s_lambda [Σ_success p + Σ_non-success p A_new],
B_lambda=s_lambda [1+Σ_non-success p B_new].

These solve recursively from decreasing sizes, including clip self-loops. If abort occurs before the collision no new input is consumed. Independent attempts restarted with fresh input give expected consumed records B_empty/A_empty. For p=.1,r=3 (27 physical qutrits per logical qutrit), e_r=1.5957329563e−5 and d=3,D=9,M=3 gives A=.99916726, expected consumed records with restart 9.51587692. At M=12 A=.99901636, restart consumption 9.00493197; finite-memory versus exposure trade-off. The largest pending memory for M=3 uses 8 blocks, i.e. 216 physical qutrits, excluding work, fresh record and flags. These are ideal memory-storage erasure certificates, not a fault-tolerant CG circuit, threshold or empirical noise forecast. Input entropy is consumed and abort requires a new preparation; no postselection can create perfect information out of nowhere.

Exact absorbing halt cannot be implemented by a closed finite-dimensional unitary with a fixed absorbing subspace S: if U S⊂S, dimensions and unitarity imply U S=S, hence U(S-perp)=S-perp. No amplitude can transfer into the halt subspace from outside. Time-homogeneous channels with discard, as constructed, bypass this obstruction via fresh records/environment. A reversible processor can use outward moving completed flags and indefinite tape; it cannot call its finite closed head a genuine absorbing unitary engine. This elementary obstruction clarifies the primitive needed for exchange-generated schedules: physical flow of degrees of freedom, not simply a finite Hamiltonian clock. It does not exclude reversible temporary arrival or coherent stop flags entangled with retained full histories.

## 5. Executed checks and next direction

Run python processor.py. Exact Fraction computation for 27 parameter rows, 693 transient hazard checks, unique tail eigenvalue for each cap, exact equality for optimal prefixes, survival no greater than globally optimal through tick 50, exact mean bound at every parameter set, 14 dense CG overflow checks, and floating entropy/ideal-protected Markov recursions. The actual code is standalone. This is a precise open-system information-processing construction, not a physical TOE derivation. Next high-value question: whether the cap and local branching can be realized by a translation-invariant repeated-interaction gate on a physical encoded head with flag recycling/export, rather than a manually compiled irreducible gate per classical flag; also derive exact nonuniform-spectrum clipping maps or prove a sharper lower bound at fixed memory and nonuniform input.
