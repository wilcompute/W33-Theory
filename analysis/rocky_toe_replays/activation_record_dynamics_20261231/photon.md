# Quadratic stochastic compact lifts, cycle covariance and a tree-rounding obstruction

Reviewed master 02adb49c ( Life v0.90, two-hop memory and conservative edge response) and 0cc6e2b4 (Life v0.89, actual Wilson string pairing). Continuation of previous actual pure Wilson magnetic frustration bound and O(h) mean pairing (dec31e), and previous cycle-margin and sparse-defect counterexample. Work on finite periodic cubic spatial lattice, N=L³, with photon units U=h,K=1/h at fixed weak h. Use the actual Wilson ground measure throughout the analytic expectation bounds, including the prior all-plaquette frustration inequality and local flux moments. No Gaussian approximation or deletion of magnetic defects. The new results control second moments of integer **edge-current lift noise**, not squared monopole-pair lengths or the actual compact photon spectral gap. Standard context: [Alon–Karp–Peleg–West, low-stretch graph-theoretic game](https://doi.org/10.1137/S0097539792224474), [dependent rounding](https://www.cs.umd.edu/~srin/PDF/2005/depround-dec05.pdf). The tree obstruction is proved below directly for periodic cubes and coexact projection.

## 1. An exact compact lift ensemble with a prescribed smooth mean

Let b be actual principal plaquette angles, P the projector onto ker C^T (dual longitudinal+harmonic), and x=−[P sin b+(b−sin b)]/(2π) the corrected real dual flow from previous pass. It has integer divergence −q and the exact directional totals necessary for a compact lift; its expected l1 norm under Wilson ground is O(h N). It also has E||x||²=O(h²N): previous Cov(P sin b)≤sqrt(3C2) h² P, while E||b−sin b||²≤const N h³ by the third local energy moment and |b−sin b|≤|b|³/6. No volume-growing coefficients enter either bound.

Apply the prior **unbiased fractional cycle rounding** to x. The rounded n has integer divergence, each n_e is floor or ceil x_e, and E_round[n|A]=x. Set d=x−n. Conditional marginal variances are exact:
 E_round ||d||² = sum_e {x_e}(1−{x_e}) ≤||x||_1,
 E_round ||d||_1 ≤2||x||_1.
The latter is immediate from sign-preserving rounding and E||n||_1=||x||_1 (also each coordinate's absolute error expectation is twice its rounding variance). Since d is a real circulation with directional totals integer multiples of L, let w_i=(sum d_i)/L be those required integer winding corrections.

There is a natural **unbiased quadratic winding restoration**: for each direction i distribute the |w_i| unit straight winding lines over the L² parallel columns, using floor(|w_i|/L²) on every column and one extra on a uniformly chosen subset of the remaining cardinality. Give them sign w_i. This integer flow r has divergence zero, required winding difference, and
 E[r | n,A]=P_harm d,
 E||r−P_harm d||² | n,A ≤ L sum_i |w_i| = sum_i |sum_{x} d_(x,i)| ≤||d||_1.
This remains valid even if many windings are needed; it avoids stacking all lines into one column. Thus n_*=n+r is an integer exact-lift correction, and
 E[n_* | A]=x,
 E||n_*−x||² | A ≤ E||d||² + E||d||_1 ≤3 ||x||_1.
Proof: n_*−x=−(I−P_harm)d+(r−P_harm d), and second summand has zero conditional mean, so the mixed term vanishes. The conditional variance trace bound is exact for the specified rounding; no independence of different edge errors is assumed.

Define the corresponding exact magnetic lift B*=b+2π n_*. It has zero dual divergence and harmonic sum, and wraps to the actual compact observed plaquette field. Its conditional mean and noise satisfy
  E[B* | A]=(I−P)sin b,
  E||B*−(I−P)sin b||² | A ≤12π² ||x||_1.
After averaging the actual Wilson ground,
  E||B*−(I−P)sin b||²/N = O(h),
  E||n_*||²/N = O(h)+O(h²).
This ensemble realizes a smooth compact **transverse sine mean with exact integral lifts in every trial**. Since Cov((I−P)sin b)≤O(h)I by the prior all-direction frustration bound, the total lift covariance is the sum of that controlled mean covariance and a positive conditional noise covariance of trace O(h N). The noise control is an average over all modes; it does not exclude concentration in the few long-wavelength directions. It also controls quadratic edge congestion, including full harmonic restoration, but it does not bound sum of squares of paired path lengths. No claim of exponential pairing or an actual physical gauge-fixing procedure is made.

## 2. Exact martingale cycle moments locate the missing Fourier information

At each unbiased fractional-cycle rounding step, with signed simple unit cycle c and positive step sizes a,b to the two nearest integralization boundaries, choose +a c with probability b/(a+b) and −b c otherwise. The increment has conditional mean zero and conditional covariance ab c c^T. Orthogonality of martingale increments gives the exact covariance identity before harmonic restoration:
 Cov(n | A) = E_round sum_steps ab c c^T.
Its trace equals sum_e {x_e}(1−{x_e}), consistent with section 1.

For a unit transverse Fourier vector f on the dual edges with nonzero reciprocal momentum k, ||f||_infty≤N^−1/2. With ell=|c|, |f·c|²≤ell²/N. If c is nonwinding, its directional total is zero; subtracting the origin phase yields |f·c|²≤|k|² ell^4/N. Consequently the mode noise is exactly the mean of the squared cycle overlaps and satisfies
  E |<f,n−x>|² ≤ N^−1 E sum ab ell²,
and for nonwinding cycles the contribution is further bounded by |k|²/N E sum ab ell^4. These give explicit second/fourth **weighted cycle length** requirements for uniform or vanishing soft noise. A sum over paired Dirac strings from one configuration is not a substitute for this rounding-cycle distribution.

There is also a useful bound on the harmonic correction for a nonzero plane wave. Let w_i be the total winding discrepancy. Since the mean-zero rounding increments have winding integers k_i(c) of magnitude ≤ell/L, E sum_i w_i² ≤ L^-2 E sum ab ell² (using norm bound on the directional winding vector). For direction i, randomized uniform subset of columns with residual cardinality r_i has fixed sum, covariance diagonal and equal negative off-diagonal entries; its operator norm ≤2 r_i/L² for L²≥2. A plane wave's summed value along one column either vanishes (if k_i≠0) or has magnitude L/√N, whose squared column-vector norm is L. Therefore the extra restored projected mode variance is ≤2 sum_i E|w_i|/L. If E sum ab ell² ≤M N uniformly, then this correction is O(sqrt(M/L)) by Cauchy and tends to zero, while the base mode variance is ≤M. The currently proved O(h N) trace corresponds only to first weighted cycle length, not the required second moment. This precise criterion suggests which multiscale rounding schedules and pairing statistics must be tested, rather than asserting spectral poles from density alone.

Even a uniformly small lift covariance would not by itself be a lower bound on the actual electric susceptibility: the periodic phase gradient needs control of the **changes** in the lift rule with compact A, or an alternative dynamical bound. The present ensemble is a stochastic lift, not a differentiable canonical phase.

## 3. Why fixed spanning-tree independent chord rounding fails in the actual ground

A tempting simple construction is to choose one spanning tree T of the dual graph independently of A, round each non-tree edge independently to floor/ceil with correct mean, and adjust the tree edges to preserve the integer divergence. For fractional raw flow x0=−b/(2π), the corrected error is
 n−x0=sum_(e notin T) ε_e c_e,
where ε_e are the independent mean-zero chord errors, and c_e is the unit fundamental cycle consisting of the chord and its unique tree path. Tree-edge integrality follows from integer divergence and integer chord values. Thus its coexact covariance trace is exactly
 sum_(e notin T) Var(ε_e|A) ||P_W c_e||²,
where P_W on dual graph removes both longitudinal and harmonic. The fundamental cycles are already divergence free. The earlier actual Wilson one-link conditional Haar floor δ>0 on each of the four links in a plaquette implies its principal angle law dominates δ^4 times uniform Haar. Hence for raw x0_e∈[-1/2,1/2], averaged rounding variance has a volume-uniform strictly positive lower bound
 E_A Var(ε_e|A)=E |x0_e|(1−|x0_e|)≥δ^4/6.
This holds for each edge regardless of which independent tree is chosen. It does not assume independent plaquettes.

A tree geometry argument now gives a diverging projected trace lower bound on any fixed spanning tree. Write d_T(e) for the tree distance between endpoints of graph edge e. For every translated r×r square perimeter in a coordinate plane (r dyadic, 8≤r≤L/4), at least one of its edges has d_T(e)≥r/4. To prove, divide the perimeter into three arcs of nearly equal length with endpoint vertices a,b,c. Their median m in the tree belongs to each of the three unique tree geodesics. The continuous tree image of each corresponding perimeter arc contains its geodesic, so some edge of each arc has a tree path through m. Choose a perimeter endpoint of each such edge. At least two chosen endpoints have circular perimeter distance≥r (otherwise all three would lie in an arc shorter than r, which cannot meet all three original arcs). Their cubic graph distance is at least half that perimeter distance for r≤L/4. Their tree paths to m each have length at most the associated edge stretch, so one stretch≥r/4. Each given lattice edge belongs to at most 2r translated square perimeters in the chosen coordinate-plane family, of which there are N. Therefore at least N/(2r) edges have stretch≥r/4. Dyadic integration of the tail over [r/8,r/4] gives
 sum_edges min(d_T(e),L/16) ≥ (N/16) * (# dyadic scales).
For r≥8 the witnessing edges are chords, since tree edges have stretch one. This is a direct logarithmic lower bound, even though tree paths may leave the square's plane.

The harmonic projection cannot remove the logarithmic fundamental-cycle norm. A simple fundamental cycle has length ell=d_T(e)+1≤N, and its harmonic projection squared norm is ||directional sums||²/N. If ell≤N/2, this is at most ell²/N≤ell/2, hence ||P_W c_e||²≥ell/2. For a nonstraight simple cycle, in each one of the L² coordinate-direction lines at most L−1 edges can be traversed with the same chosen sign; otherwise the entire cycle is that straight line. Thus max_i |directional sum_i|≤N−L² on nonstraight cycles, and ||P_harm c_e||² ≤(N−L²)ell/N. For ell>N/2 this gives ||P_W c_e||²≥ell/L≥L²/2. Straight winding cycles length L also obey ||P_W c_e||²=L−L²/N≥L/2. In all cases ||P_W c_e||²≥(1/2)min(d_T(e),L).

Consequently the actual vacuum average coexact covariance trace of this independent raw-chord construction is at least
 (δ^4/6) (N/32) * (# dyadic scales) = Ω_h(N log L).
If one then restores required integer winding via the unbiased uniform column rule of section 1, its conditional mean is purely harmonic, so the new coexact error has the old conditional coexact mean and additional positive covariance. It cannot remove this trace lower bound. Hence the mean square coexact error **per volume diverges logarithmically in a naive independent spanning-tree lift at fixed finite Wilson coupling**, while dependent cycle rounding from section 1 gives O(h). This is an actual-measure obstruction to that rounding architecture, not an obstruction to all tree-based adaptive/correlated roundings, optimized compact phases or physical photons. Tree chosen from magnetic configuration or correlated chord choices invalidate the independence premise. The lower bound is on covariance trace, not specifically a low-k direction.

## 4. Computational controls

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. The script implements exact unbiased fractional cycle rounding and harmonic column restoration; verifies all trials have exact integer divergence and requested harmonic sums, and checks empirical ensemble means against the transverse sine conditional target. Martingale predicted trace and Fourier-mode variance are compared to sampled values. These random compact angle inputs are reproducible configurations, not sampled large-volume ground states; the actual-ground analytic estimates use the prior rigorously established Wilson covariance/flux/conditional-floor bounds. Random spanning trees are independently constructed and every square translate and dyadic scale tested, together with the exact projected fundamental-cycle norm inequality. For the L=3, scale=1 case (a constructed compact field), 350 samples give integer noise trace 12.9531 vs upper 42.7424, base martingale trace prediction 10.0265 vs observed 9.9950, Fourier mode prediction .191729 vs observed .194609. For random trees L=4,8,16,32,64, projected chord-trace factors per vertex are 19.1094,44.7300,97.3147,189.9735,311.4910. These are random (not optimized) trees and do not measure the rigorous logarithmic minimum. At L=64, all translated xy squares at r=8 and 16 passed the witness lemma; smallest witnessed stretches were 33 and 125. The mathematical statements are independent of finite-size Monte Carlo accuracy. No fixed-coupling infrared photon or confinement result is claimed.
