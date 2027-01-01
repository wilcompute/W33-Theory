# Exchange-time stress, its polar tree volume and a globally selected regular tetrahedron

Continuation of the actual compact magnetic area-order calculation in the previous `commoncone` packet, and of the earlier tetrahedral gravitational tree determinant in Life. The primitive fixed-graph virtual-history coefficient is

    Z_G(w)=∫_(t_root=0) exp[−Σ_e w_e |t_i−t_j|] ∏_(i≠root)dt_i.

Here every positive w_e sets an elementary electric energy cost. The graph is connected, d=n−1. Partition times into order chambers: Z_G=Σ_π∏_(r=1,..,n−1)1/w(∂S_r), exactly the virtual exchange coefficient, not an assumed clock statistical model. No gravitational constant or gauge-to-gravity normalization is inserted.

## 1. Universal exchange stress and DeWitt-signature theorem

Write X_e=|t_i−t_j| and average using normalized exp(−Σ wX). Direct differentiation gives

    −∂_e log Z=μ_e=E[X_e],
    ∂_e∂_f log Z=C_ef=Cov(X_e,X_f).

By scaling all t, Z(λw)=λ^(−d)Z(w), so

    w·μ=d,   C w=μ,   wᵀ C w=d.

In fact ΣwX has exactly Gamma(d,1) law: the moment generating transform is Z((1−s)w)/Z(w)=(1−s)^(−d). This conservation of the total mean exchange cost is exact but does not select a gravitational dynamics.

For a connected simple graph C is positive definite: a zero-variance linear combination Σ a_e X_e is constant almost everywhere, hence everywhere by continuity and at t=0 equals zero. Assign binary heights to any cut S (shift the root to zero), obtaining Σ_(e∈∂S)a_e=0. Taking singleton cuts i,j and their union shows 2a_ij=0. For parallel edges the only additional null directions are changes redistributing weights among identical edges; use aggregated edge weights.

For F=Z^(−α), α>0:

    (D²F)/F = α² μμᵀ−α C.

Decompose v=λw+v0 with μ·v0=0. The mixed term vanishes, radial curvature equals αd(αd−1)λ² and tangent curvature is −α v0ᵀCv0. Consequently `D²F` has precisely one positive and all other negative directions for αd>1, one zero and all other negative for αd=1, and is negative definite for αd<1. This reproduces the Lorentzian signature of a determinant Hessian under very general conditions; it does NOT fix its components or uniquely derive ADM. This separates a broad signature mechanism from tensor-level gravitational covariance.

## 2. Exact weighted spanning-tree meaning of stress, including missing covariance

The previous unweighted Schwinger scale mixture extends to every w>0. Set m=|E|, g=m−n+1, and draw iid Exp(1) variables u_e. Define

    T̃(w,u)=Σ_(spanning trees T) ∏_(e∈T) w_e² ∏_(e∉T) u_e.
    Z_G(w)=2^d π^(−g/2) E[T̃(w,u)^(−1/2)].

Proof: write each exp(−w_e|x|) as (2π)^−1/2∫s^(−1/2)exp(−s/2−w_e²x²/(2s))ds; integrate pinned Gaussian heights and use reduced Laplacian determinant T(w²/s) by Kirchhoff. Substitute s=2u and combine all ∏s factors. The Laplace/normal identity is classical (Andrews & Mallows 1974, https://doi.org/10.1111/j.2517-6161.1974.tb00989.x).

Tilt the u distribution by T̃^−1/2 and denote it ν. At fixed u let p_e(u) be the conditional spanning-tree inclusion probability, with tree weights given by the monomials of T̃. Differentiate in logarithmic edge weights a_e=log w_e:

    −∂_(a_e) log Z = w_e μ_e = E_ν[p_e].
    ∂_(a_e)∂_(a_f) log Z = −2 E_ν[Cov_T(1_e,1_f)]+Cov_ν(p_e,p_f).

Since every participating tree has d edges, total stress Σw_e μ_e=d also follows from this tree interpretation. This is an exact probabilistic identification between the microscopic exchange cost and weighted spanning-tree participation. Crucially, a second, *conductance-fluctuation* covariance is required in the geometry response. It is not enough to differentiate one fixed tree polynomial and declare it equal to the full waiting-time susceptibility.

The code checks the identities by exact rational order sums for three nontrivial tetra edge-weight sets and independently computes the tilted tree means and full Hessian with 2^19 scrambled Sobol conductance samples each. Largest numerical stress error 4.47e−5, Hessian error 5.87e−5; these are cross-checks rather than certified QMC uncertainty. All exact budget and Euler identities are tested.

## 3. Stronger geometric bridge: polar graphical zonotopes and a Mahler bound

Let b_e be the reduced oriented incidence column (drop one vertex row), and build the d-dimensional weighted graphical zonotope

    K_G(w)=Σ_e [−w_e b_e,w_e b_e].

Its support function is h_K(t)=Σw_e|b_e·t|. The polar K°={t:h_K(t)≤1}. Radial layer integration gives

    Z_G(w)=d! Vol(K°).

Each full-dimensional incidence minor has absolute determinant one iff the selected edges form a spanning tree; otherwise zero. The usual zonotope volume formula therefore gives

    Vol(K)=2^d T_G(w),   T_G(w)=Σ_T ∏_(e∈T) w_e.

Combining yields an exact identity

    Z_G(w) T_G(w) = (d!/2^d) Vol(K) Vol(K°).

This is *not* a mere numerical correspondence to tree determinant. The virtual magnetic tunnelling coefficient is a polar volume, and its product with the geometric tree determinant is an affine-invariant Mahler volume product. Known zonoid Mahler (Reisner 1986 https://doi.org/10.1007/BF01164009; Gordon, Meyer & Reisner 1988 https://doi.org/10.1090/S0002-9939-1988-0958082-9) plus Blaschke–Santaló gives sharp class bounds

    2^d ≤ Z_G(w) T_G(w) ≤ d! κ_d² / 2^d,

where κ_d is the unit Euclidean ball volume. The lower equality case is a parallelotope (for a graph with positive weights, precisely when the underlying simple graph is a tree; parallel duplicate segments combine). The upper general bound is an ellipsoid, unattained by a finite polytope for d≥2. This constrains the relative magnetic and geometric count for every connected weighted finite graph. It does not identify units of physical electric/magnetic stiffness, `G`, or `Λ`.

For L2 square plane with parallel adjacency edges, d=3, T=32 and Z=5/16, giving product10. For tetra K4 T=16 and Z=2/3, product32/3. Both lie between 8 and 4π²/3. Prior permutohedron work in the repository already derived graphical-zonotope volumes (see previous dual geometry packet); new here is the *polar* volume interpretation of actual compact gauge virtual exchange histories and the weighted stress/metric consequences.

## 4. Exact global regular-tetrahedron maximum (not a local scan)

For the complete four-vertex graph at arbitrary six positive weights, the class upper bound can be sharpened:

    Z_K4(w) T_K4(w) ≤ 32/3,

with equality **if and only if all six weights are equal**.

Explicit finite integer proof: denote four weighted vertex degrees d_i and the three distinct 2+2 cuts c_j. In a virtual permutation history π, the three denominator factors are d_first, c_middle, d_last. Let D=∏_i d_i ∏_j c_j. Then N=D Z is a degree-four polynomial, constructed by adding each product of the four omitted factors over all 24 permutations. T is the degree-three sum over all 16 trees. The desired inequality is P=32D−3TN≥0.

The verifier constructs the 588-term homogeneous integer polynomial P. Order the six edges by nondecreasing weight. All 720 orders split into exactly 30 orbits under the S4 vertex permutations. In each representative chamber write ascending weights x0, x0+x1, ..., x0+...+x5, with x0>0 and x_i≥0. Fully expand P in these variables by exact integer polynomial convolution; every coefficient is nonnegative in every one of the 30 chambers. Six chambers have735 positive terms, 24 have760 positive terms; total22,650. For each chamber and j=1,...,5 the coefficient of x0^5 x_j² is strictly positive (minimum3840) giving 150 strict witnesses. Thus any unequal weights force P>0. All equal weights give P=0, verified directly. Thirty independent rational spot checks verify the unexpanded rational expression against the exact permutation definition.

This is a rigorous global combinatorial regularity selection result linking the tree and exchange-time structures, not only a Hessian argument or numerical fit. If a physical mechanism supplied an energy favoring the larger combined phase-space factor ZT (e.g. free energy −log(ZT)), this model would select the regular weights globally. The sign or choice of that combined functional has not been derived from the native interaction; the theorem alone is not autonomous geometry selection.

## 5. Why the actual tetrahedral time histories do not equal ADM

At unit tetra weights, exact rational differentiation of all 24 histories gives

    Z=2/3, μ_e=1/2,
    spec(D² log Z) = (1/2, (5/27)^3, (1/12)^2).

For the extensive degree-three F=1/Z and the tree determinant:

    spec[(D²F)/F] = (1, (−5/27)^3, (−1/12)^2),
    spec[(D²T)/T] = (1, (−1/4)^3, (−1/8)^2).

The radial curvature agrees but the two traceless sectors differ. The Hessian of log(ZT) is (0,(−7/108)^3,(−1/24)^2). It gives local regular-weight stability for the supplied free energy −log(ZT), consistent with the global theorem above.

Map the actual edge weights to A=Σ_e w_e d_e d_eᵀ using d_e differences of vertices (±1,±1,±1) with product+1. At unit weights A=16I and det A is proportional to T. Let X=δA/16, X_diag,0 its traceless diagonal part and X_off its off-diagonal part. Exact six-variable symbolic substitutions give

    D²T/T=(tr X)^2−tr(X²),
    D²F/F=(2/3)(tr X)^2−(2/3)||X_diag,0||_F²−(20/27)||X_off||_F².

Thus the metric-normalized shear multipliers are 2/3 and 20/27, with anisotropy ratio 10/9. ADM requires both one. Any smooth scalar function of Z has tangent Hessian proportional to the same C at regular weights, because dZ vanishes in traceless directions; hence no scalar reparametrization can change this ratio. A random frame average over rotations makes quadratic shear isotropic, but the multiplier becomes [(2·2/3)+(3·20/27)]/5=32/45, not one. Even a power F^p after isotropic averaging could only align the radial-to-shear ratio at p=109/135, sacrificing the natural determinant homogeneity degree3. A complete covariance repair must modify the exchange history law or supply independent metric structure.

## 6. The all-simplex obstruction survives arbitrarily many labels

At unit weights on K_n, each order denominator is r(n−r); thus Z=n/(n−1)! and T=n^(n−2). The edge covariance has three orbit entries c0 (same), c1 (incident), c2 (disjoint). On the two traceless edge irreps, standard dimension n−1 and remaining dimension n(n−3)/2:

    λ_s=c0+(n−4)c1−(n−3)c2,
    λ_o=c0−2c1+c2.

The determinant Hessian eigenvalues on these spaces are −1/n and −2/n² (Cayley forest counts or line-graph eigenvalues). Therefore nλ_s and n²λ_o/2 are normalized metric shear ratios of the degree-d reciprocal waiting volume vs the tree determinant.

Every history has equal weight. Given its order, the n−1 successive delays are independent exponentials of rates r(n−r). The exact mixed pair moments follow by averaging over only two, three, or four distinct endpoint ranks. The verifier calculates them in exact Fraction arithmetic for n=3,...,12, and by finite-population inclusion/exclusion rank sums for n up to2048. The two methods agree to 1e−10 over overlapping n. At n=2048 the ratios are .710195529095 and .579892030020, not one.

There is also a rigorous asymptotic evaluation. Multiplying the conditional mean distance between ranks a,b by n gives |h_a−h_b| where h_i=H_(i−1)−H_(n−i); the empirical harmonic-logit scores converge in L² to logit(U), U uniform(0,1), by harmonic-sum comparison and integrable log tails. The conditional variance averaged over an edge is 4H_(n−1)/[n²(n−1)], negligible after scaling by n². Sampling finitely many distinct ranks converges to independent uniforms. For independent logistic X,Y, E[|X−Y| | X=logit(U)]=−log[U(1−U)], variance 4−π²/3. Also Var(|X−Y|)=2π²/3−4. Disjoint-edge covariance tends to zero. Hence

    n λ_s → 4−π²/3 = .7101318663,
    n² λ_o/2 → 2π²/3−6 = .5797362674.

The ratio tends to 1.22492227284, showing that simply increasing simplex size does not eliminate the covariance obstruction. This asymptotic uses increasing complete graphs, not a fixed-dimensional spacetime continuum limit.

## 7. Gaussianization is not automatically a repair

For independent replicas of the actual pinned L1 time field, the ordinary central limit theorem yields a Gaussian with covariance Σ(w)=E[t tᵀ], not an independently supplied Laplacian inverse. At equal tetra weights the pinned covariance has diagonal49/108 and off-diagonal49/216. Exact order-conditioned second moments and their metric derivatives yield the Hessian of F_CLT=det(Σ)^−1/2 divided by F_CLT:

    (1, (−4588/21609)^3, (−3737/38416)^2).

Thus Gaussianizing replicas reduces but does not eliminate anisotropy: metric shear coefficients 18352/21609 and 3737/4802, distinct. Independent replication is not a proof of a determinant exchange law.

By contrast, if one genuinely changes the waiting action to Σ w_e (t_i−t_j)^2/2, its pinned Gaussian integral is Z2=(2π)^(d/2)T(w)^−1/2 and (Z2)^−2 is exactly proportional to T. The determinant Hessian then follows. This gives a concrete target (a local quadratic Gaussian waiting law with the correct metric weights), while ruling out the naive CLT route as sufficient justification.

## 8. Separate gauge stiffness under metric deformation

For the actual L2 periodic square plane with directional link costs x,y (two parallel edges in each direction), exact 24-history sum gives

    Z_plane(x,y)=(x²+3xy+y²)/[2xy(x+y)^3].

Under fixed-sum anisotropy x=1+t,y=1−t,

    Z_plane=5/16+t²/4+t⁴/4+O(t⁵),  (d²/dt²)log Z_plane|0=8/5.

Leading magnetic helicity for the cubic L2 model is 4 Z_plane K^4. This explicit metric response is separate from the tetra determinant. In any L×L plane the weighted coefficient has degree −(L²−1) in the electric costs, whereas the tetra volume determinant has degree+3. If all microscopic electric costs and magnetic hopping energies scale together, the helicity scales as one energy, but the coupling ratio and response to actual proper-time or spatial strain remain unspecified; there is no independent derivation of their relative normalization.

## Replay and limits

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python tree.py`

Uses SymPy, NumPy, SciPy. All rational equalities, global order-chamber certificates and integer polynomial positivity tests are exact. Sobol stress checks, large-n finite-population sums and float asymptotic comparisons are numerical. The new graph-product maximum concerns a particular choice of combined phase-space functional and the actual mathematical exchange-time coefficient; no experimentally confirmed ADM dynamics, photon continuum, Newton constant or standard-model gauge coupling has been derived. The exact relation via polar volume and its deformation/stress identity identify a sharper joint constraint than equal spectrum or matching cardinality.
