# Temporal process memory: four probes distinguish hidden equal-channel geometry without a reference frame

Intake master b11fa512db1b149e07c76b350735f5772be61e35. The preceding pass (dec29x records, relational resources) derived an explicit random-unitary realization of the spin-one common-strength positive boost channel (all weighted spherical 4-designs produce the same channel), deterministic exact recovery if an alternate coherent-record measurement is accessible, and free-return discrimination with the original record labels. Here even those labels are inaccessible. We ask whether temporal correlations can expose the microscopic geometry when every one-use carrier map is the same and there is no absolute orientation reference. We introduce a specified *latent-axis memory* and obtain a finite-probe discrimination theorem and a relational persistence law, neither requiring postselection. The construction is a new operational alternative, not an assertion about actual spacetime or a unique microscopic inference theorem.

Primary background: [Pollock et al., Operational Markov Condition for Quantum Processes (2018)](https://doi.org/10.1103/PhysRevLett.120.040405), [Pollock et al., Non-Markovian quantum processes: complete framework and efficient characterization (2018)](https://doi.org/10.1103/PhysRevA.97.012127), [Delsarte, Goethals and Seidel, spherical codes and designs](https://doi.org/10.1007/BF03187604). Established process tensor framework captures temporal correlations beyond the marginal channel. The particular hidden-frame, minimum-use bound, exact SWAP discrimination and persistence law below are project-specific.

## 1. New latent-record implementation of the same marginal quantum law

For the prior spin-one boost channel let c=cosh(eta), t=1/c, p_R=3c²/(4c²−1)=3/(4−t²), p_I=1−p_R. The channel equals the convex mixture of identity weight p_I and ordinary spin rotations R_n(theta) (cos theta=t) with total weight p_R, directions chosen from any spherical 4-design. This was established in the preceding records report and independently rechecked here on actual complex Choi matrices. Use the Cartesian spin-one representation:
  R_n(theta)=t I+(1−t)nn^T+sin(theta)[n×],
where [n×] is the real cross-product matrix. Neither absolute axis n nor the identity/rotation coin is supplied to the experimental tester.

Distinguish these microscopic temporal protocols:
- Fresh independent directions every use: the complete process is Markovian and identical for ten weighted directions, icosahedral 12 and dodecahedral 20. No carrier-only tester can distinguish them in this case.
- Frozen direction over a block of probe uses: for each new block draw direction n_i independently from the specified design, retain that latent record, and apply the rotation about it at every invocation with a fresh independent identity coin. All blocks share a common spatial frame G drawn Haar-uniform in SO(3) each experimental trial, inaccessible to tester. The effective physical axis is G n_i. All one-use channels remain exactly the previous covariant boost channel; the latent axis makes the multi-use process correlated. The memory rule and common frame are supplied physical assumptions. We do not assert that the original positive-boost instrument implements this memory by default.

The tester can prepare a fresh carrier-reference maximally entangled pair for each invocation, retaining the output and reference Choi probe. For a fixed axis n, a noise-free probe density after hidden coin averaging is
   rho_n = p_I |I>><<I|/3 + p_R |R_n>><<R_n|/3.
It has entries polynomial of degree at most four in n. A frozen block used k times has process Choi tensor rho_n^{tensor k} (the map in subsequent slots is conditioned on a classical axis not disturbed by probing); arbitrary causal operations/interventions are linear testers on the multi-slot Choi operator, so equality of that operator is a true operational indistinguishability statement. No nonlinear tomography postselection is needed.

## 2. Exact reference-free minimum-use result

More generally, if conditional Choi entries are polynomial in a frozen axis n of degree at most b, and both designs agree with spherical Haar moments through degree T, then a block queried k times with bk<=T averages to a constant operator independent of any common frame G. This follows directly by averaging the degree-bk polynomial rho_{Gn}^{tensor k} over the design, equal to the continuous spherical average; the latter is invariant under arbitrary G. If at most one block exceeds T/b, average all smaller blocks first and then average over Haar G; the direction of the remaining single block is Haar-uniform independently of its microscopic design. Therefore *all* such process Choi operators, for predetermined block allocations with fewer than 2(floor(T/b)+1) probes, coincide. This includes any causal tester acting on these slots, not only a chosen observable. This is not a lower bound for coherent black-box controlled choice of slots or for reference frames reused across trials; such resources are outside the supplied model. With known/calibrated axes rather than a fresh hidden frame, the lower bound need not hold.

For spin-one rotation Choi operators b=4 and designs T=4. Under the model above, three or fewer total calls cannot tell the two designs apart: either all queried slots use a single frozen axis (globally Haar), or all but at most one block have only one call. Four calls are necessary. We now show exactly four suffice, with two probes per each of two independent frozen blocks and no access to direction labels, even when identity coins remain unobserved.

## 3. A complete four-probe SWAP witness and exact strictly positive distinction

Prepare two maximally entangled carrier-reference Choi probes per frozen direction. Pair the first probe of block one with first probe of block two, and second with second. Measure SWAP on each matched pair of Choi registers (equivalently two carrier and two reference swaps), taking product W of their ±1 outcomes. This is a basis-independent observable. For two fixed axis directions n,m and x=n·m, the expected one-pair SWAP of rotation-only Choi states is the squared normalized trace overlap. The relative spinor quaternion has scalar q=(1+t)/2+(1−t)x/2, so spin-one trace is 4q²−1:
   Tr(R_n†R_m)/3 = A+B x+C x²,
   A=t(t+2)/3, B=2(1−t²)/3, C=(1−t)²/3.
This is also obtained by direct Cartesian rotation multiplication. Hence conditional SWAP expectation with unobserved identity coins is
   F(x)=p_I²+2p_I p_R[(1+2t)/3]²+p_R²(A+B x+C x²)².
Two independent probes in each frozen block yield expected product E W=E F(x)², where n,m independently chosen from a design under the same hidden frame. The common rotation cancels from x; all SWAP outcomes retained. No rare inverse-filter acceptance.

Both designs have identical moments E x^k through degree four. Compute the differences ten−icosa directly from pair counts:
  Δ_5=8/225, Δ_6=−32/1875, Δ_7=1624/28125, Δ_8=−4352/140625.
Proof: for the ten design, poles weight 1/12, rings weight 5/48; poles-poles contribute (1+(−1)^k)/72, and pole-ring ordered pairs contribute (5/36)(1+(−1)^k)5^(−k/2) at even k and zero odd. Each ring point sees one same-direction dot 1, two within-ring dot 1/5, one opposite within-ring dot −3/5, and four cross-ring dots, two each (−1±2sqrt(2))/5. Multiply the ring-row polynomial sum by 8(5/48)^2. For ico each row has dots ±1 once each and ±1/sqrt(5) five each, so E x^k=(1+(−1)^k)(1+5*5^(−k/2))/12 (odd zero). Binomial expansion cancels odd sqrt(2) terms exactly and gives the rational differences above. These are not count matching; they are moments of actual measured relative angles.

Only the fourth-power overlap term contributes to contrast, because all other terms have degree <=4 in x. Let c_j coefficients of (A+B x+C x²)^4 (not to be confused with cosh eta). Then Δ(W)=p_R^4 sum_{j=5}^8 c_j Δ_j. For 0<=t<1, B>=2C>0 and A>=0. In detail
  c8=C^4, c7=4 B C^3,
  c6=6 B² C²+4 A C³,
  c5=4 B³ C+12 A B C².
Thus c8<=c7/8, c6<=3 c5/4; compare terms separately. Since Δ5>(3/4)|Δ6| and Δ7>(1/8)|Δ8|, contrast strictly positive at *every* finite eta>0 and at the strong rotation limit t=0. It vanishes only in trivial eta=0. This establishes sufficiency of four calls in the precise model, thus the exact minimum operational probe count is four.

At strong limit t→0, rotation-only contrast 18112/1265625=.0143107160. Full unflagged (including identity kicks with p_R→3/4) contrast exactly 283/62500=.004528. At eta=1 actual difference .00023558313, eta=5 .00444258694. Simple independent-trial thresholding of ±1 product with known two theoretical means has one-sided Hoeffding error <=exp(−n Δ²/8), so at least the conservative sufficient 1,168,908 trials for each trial classification at 5% error in strong limit. This is a valid no-postselection witness, not a practical efficient discrimination claim. An optimal Helstrom collective tester may do better; not determined here.

## 4. Temporal persistence becomes a directly readable, calibration-cancelling observable

Allow each block's axis to refresh between probes to a new independently drawn direction, otherwise it stays frozen; let alpha, beta be the probabilities of retaining the first drawn axis until its respective second probe. A redraw can happen to choose the same value, but is independent conditional on frame. Assume block refresh processes independent and independent of hidden coin and probing. Since F(x) has degree at most four, conditional averaging over either independent 4-design yields the same constant mu=E F(x), for every fixed other direction. Consequently if either block redraws, conditional average product is mu². If both retain, product average is E F². Hence
   E W = mu² + alpha beta Var(F(x)).
This is exact, not a weak-measurement approximation; the variance positive at eta>0 for both tested geometries. Geometry and memory are independent resources: ten vs ico contrast at equal alpha,beta is alpha beta times the previous contrast; even frozen axes invisible in one-use carrier maps leave an actual multi-time signature.

For a simple memoryless latent refresh process with probability 1−r of drawing a fresh independent axis each microscopic tick, and two probe separations s1,s2, probabilities alpha=r^s1, beta=r^s2. The excess observable above freshly redrawn baseline is proportional to r^(s1+s2). Therefore ratios of excesses at two different spacings recover powers of r and cancel the unknown coupling strength and design (assuming same strength, geometry and full trial reset). This is a relational operational persistence-law probe. It measures a hidden temporal memory under a specific stochastic model, not an absolute time coordinate or a fundamental speed/gravity law. An arbitrary correlated or non-Markov latent law can generate different decay; no uniqueness of hidden history inferred.

## 5. Replay and limits

Actual standalone Python (NumPy) verifier executed:
- All exact rational moment differences, plus one hundred rational cos-angle points strict positivity and coefficient inequalities; analytic proof gives continuum validity.
- Three explicit designs, full Cartesian rotation matrices, Choi densities compared directly to original complex boost Choi matrices; 1,620 cross-design Choi-entry checks and 6,440 axis-pair SWAP trace tests, ten finite strengths from .05 to 100.
- Random globally rotated frames: 25,760 pair comparisons and Choi overlap consistency, no absolute orientation dependence.
- Explicit numerical contractions with both axes renewed, either one retained, or both retained (2,128,360 elementary weight terms in the uncontracted sums); 750 variable persistence/schedule checks. All residual tests pass at roundoff (<3e−14). At eta=.05 the geometry contrast itself near double precision, analytic rational inequality covers nonzero; no false claim numerically resolved beyond precision.
- Strong-limit exact rational contrast and conservative sample requirement stored. No physical hardware, no realistic noisy SWAP implementation, and no TOE solution. The central gain is a finite information-process discriminator with no selected geometry orientation or privileged record output, and a clean operational distinction among channel identity, process memory, and resource access.

Replay python records.py (NumPy). The same code body was actually executed via Python stdin.