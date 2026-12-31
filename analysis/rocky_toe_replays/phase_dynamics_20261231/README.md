# Nine from a phase clock, a flavor no-go theorem and two ways past it

Reference state c7bbdcd6f. See [Pass 13174](../../PASS13174_HEIGHTS.md), [the actual 81-ray audit](../interacting_slices_20261231/README.md) and [the old clock](../entropy_constraint_20261231/clock.py). Run `python verify.py` in this directory with NumPy, SciPy and SymPy. It evaluates the stored fits, refits a control, checks the inequalities, reconstructs the exchange graph and writes [results.json](results.json). The results concern effective finite models at a benchmark scale.

## 1. A dynamical implementation of the counting factor

In the pentagram excursion clock, the six edges of K4 cost six ticks each and the four spokes cost eight each. With equal probability per binary branch the individual probabilities are 1/8 and 1/16. Introduce one ternary phase per family modulo overall shifts, giving F = (Z/3)^2. Assign opposite K4 edges to opposite shifts of one family and the spokes to idle. This is an extra coupling rule. Any matching of the three opposite pairs to the three families and either orientation give the same averaged kernel. Choosing a frame need not preserve every microscopic permutation.

In relative coordinates the steps are ±(1,0), ±(0,1), ±(1,1). Their Cayley graph is complete tripartite K3,3,3 with classes labelled by the sum of coordinates mod 3. Thus T = I/4 + A/8 has eigenvalues 1, 1/4 (six), -1/8 (two). From the zero frame the probability of any specific state outside its class after n excursions is

    p_n = (1 - (-1/8)^n)/9.

Exactly those six states give the six distinct mixed XYZ permutations in the trine chart. Equal-family XYZ always survives. Consequently the effective multiplier goes 8, 64/7, 8.98246, ... to 9. At fixed phase the selection rule in 13174 still applies. Changing the long-event probability to p gives the same limit for 0 <= p < 1, with transient eigenvalue (3p-1)/2. This separates equilibrium multiplicity from clock speed.

For a coherent implementation, couple the matter vertex to a diagonal compatibility projector on F. Project the input and output clock onto the normalized uniform ground state of I-T. The first-order elastic matrix element is 1 or 1/9. The elastic rate ratio would be 81. Summing over all final clock states gives a rate ratio of 9 instead. Treating that inclusive rate as amplitude squared gives only 3. This distinction matters even if the Markov kernel is identical. The extra register, its resetting or ground-state preparation, and the indicator interaction are postulates. A pure gauge label is insufficient.

## 2. No common nonnegative real multiplier works for the bare quarks

Write Y_r(a,b,c) with diagonal r(a,b,c) and upper triangle (c,b,a) in positions 12,13,23, symmetric below. Allow unrelated complex triples for u and d. Normalize each triple to norm one. Order singular values s1 <= s2 <= s3 and set x=s1/s3, y=s2/s3. Define P=sum |ab|² over pairs and R=Re sum a² conjugate(bc) cyclically. Then R<=P by the pairwise arithmetic-geometric mean inequality and P<=1/3.

The sum B of squared absolute two-by-two minors equals the second elementary symmetric polynomial in the squared singular values. Expanding cofactors gives

    B = (1+2r²)(1-2P) + (r^4+2)P - (2r²+4r)R
      >= 1+2r² + r(r+2)(r²-2r-2)P.

The minimum occurs on an axis for r >= 1+sqrt(3), or at a=b=c for smaller nonnegative r. Meanwhile

    B/(r²+2)² = (x²+y²+x²y²)/(1+x²+y²)² <= (2y²+y^4)/(1+2y²)².

The first expression increases with x up to y, and the last increases with y up to one. The minimizing examples have x=y. Therefore the sharp bound is

    y >= 1/r                     for r >= 1+sqrt(3)
    y >= |r-1|/(r+2)             for 0 <= r <= 1+sqrt(3).

At nine the lower bound 0.11111 exceeds c/t=0.003685, s/b=0.018725 and mu/tau=0.058873. No complex alignment saves this texture. Repeated filtering to make r arbitrarily large fails for a second reason.

The up hierarchy forces either r >= 271.387 or |r-1| <= 0.01110 (rounded up). In the first case split Y into its diagonal plus an error of operator norm at most sqrt(2). In the second split it into Y_1 plus an error of norm at most |r-1|. All Y_1 Y_1† are circulant with a common Fourier basis. In either case the reference heavy left axis comes from a common orthonormal basis. Write E for the error norm bound. The second reference singular value is at most s2+E by Weyl. Project both left and right singular equations off their reference heavy directions and bound the larger leakage by

    sin(theta) <= E / (s3(1-y)-E),   s3 >= sqrt((r²+2)/(1+2y²)).

If the two heavy axes differ, |Vtb| is at most the sum of the leakages. If they coincide, sqrt(1-|Vtb|²) is at most that sum by the triangle inequality for rank-one projectors. The sums are below 0.01060 and 0.01310 respectively, while the CKM benchmark gives |Vtb|=0.999118 and the complementary sine about 0.04199. Both branches fail. This is a central-value exclusion for a common real nonnegative r in one shared weak basis. Running from an unspecified high scale is outside this theorem.


### A shared complex phase cannot evade the bound

Let z=r exp(i theta), r>=0. Put W=sum a² conjugate(bc) cyclically. The cross term in B becomes -2 Re[(z²+2 conjugate(z)) conjugate(W)]. Since |W|<=P the previous lower bound survives and is strengthened by 2DP with D=r²+2r-|z²+2 conjugate(z)|. The large-r argument is unchanged. Near one, minimizing the affine bound over P gives either the axis bound (impossible for the up hierarchy here) or the equal-magnitude lower bound plus 2D/3. Thus

    |1-exp(3i theta)|² <= 3(r²+2r) B / (2r³).

This follows by rationalizing D. Set e=3y_u/(1-y_u). Bound B above by ((1+e)²+2)²(2y_u²+y_u^4) and use 1-e <= r <= 1+e to obtain a chord bound C. For the nearest cube root w, |z/w-1| <= e + (2/3)asin(C/2). A simultaneous congruence by diag(1,1,w) sends z to z/w after absorbing the off-diagonal phases into h. Its left change of basis is common to both sectors. Repeating the leakage argument with this increased error gives a sum below 0.02674. Thus even one arbitrary common complex multiplier cannot fit the benchmark.

## 3. Localize the external states

A normalized uniform superposition over nine records has amplitude 1/3 on one specified record. Taking L independent records and coupling at one specified endpoint gives 3^(-L) exactly. Equivalently a chain zero mode satisfying v_j=3 v_(j+1) has this endpoint ratio. Absolute chain normalization would have to be included for finite chains. This motivates the profile D(p,q)=diag(3^-p,3^-q,1). Use effective endpoint amplitudes and Yeff=D_left Y_9 D_right. The left factor is shared across both quark species. Clockwork flavor is established prior art, see [Abreu de Souza and von Gersdorff](https://arxiv.org/abs/1911.08476). Related discrete flavor textures appear in [Ma](https://arxiv.org/abs/hep-ph/0607056).

| fit | Q | up right | down right |
|---|---|---|---|
| best2 | 3,2 | 8,3 | 4,0 |
| best3 | 3,1 | 7,4 | 3,0 |

These integer choices were searched. Each sector uses h=(exp(x0+i x2),exp(x1+i x3),1) times a scale fixed by its heaviest mass. The files store the profile and concatenated x vectors. The eight shape variables are fitted to four mass ratios, three mixing sines and a phase using least squares of log ratios and wrapped angular error. Both fits reproduce all central targets. Local Jacobian condition numbers are about 94 and 322 in these coordinates. Refitting best2 at r=10 also succeeds. Neither the integer depths nor nine can be inferred uniquely from these measurements. The equal-height vacuum problem in 13174 persists.

Inputs are full SM running masses at MZ in GeV, u,c,t=(.00123,.620,168.26), d,s,b=(.00267,.05316,2.839), e,mu,tau=(.00048307,.101766,1.72856) from [Huang and Zhou Tables II-III](https://doi.org/10.1103/PhysRevD.103.016010). The [PDG 2025 CKM review Eq. 12.26](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf) supplies lambda=.22501, A=.826, rhobar=.1591, etabar=.3523. The code inverts the exact barred convention. No pole-mass comparison, joint covariance fit, or high-scale threshold evolution is implied.

## 4. Lepton stress test

Use [NuFIT 6.0, IC19 without SK atmospheric, normal ordering](https://www.nu-fit.org/sites/default/files/v60.tbl-parameters.pdf), sin² angles 12,23,13 = .307,.561,.02195, Dirac phase 177 degrees and mass-squared differences 7.49e-5 and 2.534e-3 eV². Mixing is extracted from left singular vectors, using M=U diag(m) U^T for the Majorana convention. The same texture for leptons is an additional hypothesis. The XYZ phase counting for quarks alone does not establish the lepton vertex.

Two direct symmetric fits (lep2, lep3) give sums .232 and .221 eV. These examples are in tension with the [DESI DR2+CMB LCDM benchmark](https://doi.org/10.1103/w9pk-xsk7) of .0642 eV at 95 percent under its three-degenerate-state approximation. This comparison is indicative only. No global exclusion of direct neutrino textures follows.

For a seesaw take charged Y_9 D(7,3), unsuppressed left doublets, and neutral Y_9 diag(3^-5,3^-2.5,1) Y_9^T times an overall scale. The heavy geometric spacing was selected after exploratory fitting with a lightest-mass target near .003 eV. The final fit removes that target and fixes the second charged phase to zero. Seven continuous shape variables match seven dimensionless constraints. Tau and atmospheric splitting set the two scales. The other JSON example (geom) frees the phase. The input order is two log-magnitudes and two phases for each species followed by the two log inverse heavy ratios.

| solution | m1 | m2 | m3 | sum | effective double-beta mass |
|---|---:|---:|---:|---:|---:|
| pinned phase, meV |2.978|9.152|50.427|62.557|5.469|
| free phase, meV |2.568|9.027|50.404|62.000|5.410|

These are conditional outputs with substantial selection freedom. The data were used in choosing the model. These numbers are not blind predictions or a measurement of the absolute scale.

## 5. Three independent geometry checks

**Historical couplings.** Reconstruct the previous 1,638-site cubic minor. Within each tile at one birth layer keep internal edges with stiffness k. Give each tile total unit inertia divided uniformly among its sites. Retire all exterior edges, spokes and non-nearest tile couplings. Split a unit spring equally among the contacts of each neighboring pair. Constant fields in each bag then have exactly the free cubic grid quadratic form. Connectivity gives a positive internal gap in each fixed finite bag, so as k grows the low spectrum converges by the min-max principle. For k=1000 all 27 eigenvalues are within .00390 of the Cartesian sums of 0,1,3. In the rigid limit the first positive eigenvalue is 2-2 cos(pi/n) for side n. This constructs a working acoustic network using existing contacts. Choosing tiles, masses and the stiffness law is external. There is no uniform finite-stiffness limit proved here.

**Gravity.** If the only record effect on each reversible step i to j is a phase exp(i(S_j-S_i)), the path product telescopes and the transfer operator is conjugated by a diagonal unitary. Conversely any unit-modulus edge rule with unit product around every cycle on a connected graph has that form, by integrating from a base vertex. dynamics.py checks seven steps and a nontrivial loop counterexample. In a continuum canonical description such a boundary action translates momentum by its functional derivative up to sign. If S is alpha times gravitational Chern-Simons normalized to give densitized Cotton, applying it to ADM gives the exact square beta=alpha² found [previously](../interacting_slices_20261231/README.md). A bulk potential changes the model independently. Reversibility alone permits loop phases, and neither the ADM starting point nor this choice of S follows from the exchange graph.

**Clock and readout.** In the older excursion ensemble the prefix measure obeys 6 exp(-6 mu)+4 exp(-8 mu)=1. Its unique solution is log(2)/2, long probability 1/4, mean tick per added cell 6.5/10.5. It predicts mean deficit .029993 in the earlier convention, away from flat. The earlier flat-subtracted conditional G/(a tau) is .047127. Measuring the long fraction p would instead give mu=log(2(1-p)/(3p))/2 for a normalized per-excursion exponential tilt. Microscopic time counting alone does not select the measure or physical units.

In the uniform 81-ray trine ensemble the square-root measurement at degree d has success (tr sqrt(G entrywise raised to d)/81)^2 because the diagonal of the square root is constant. This follows by polar decomposition of the column matrix of equiprobable states. At degree five success is already .93720 despite rank 78. At six it is .98365. Reciprocal states at degree six also give an error-free measurement with inconclusive outcomes and success lambda_min=.59326, since the reciprocal frame operator has norm 1/lambda_min. This is a multi-copy readout test, separate from the mass fit.
