# Exact integer-flux blocking and an infrared no-bootstrap theorem

This extends the preceding conditional-block Villain lower bound by integrating out the fine degrees of freedom exactly as an integer lattice fiber, rather than treating a larger block as though it remained a newly bare Villain model. It concerns pure compact Villain in four Euclidean dimensions, not yet a native exchange real-time model.

## A chain-respecting coarse variable with an exact section

On a fine periodic L^d cubic lattice, take b|L. Map every vertex x to coordinatewise floor(x/b) on the coarse lattice, modulo L/b. The induced cellular map sends an oriented fine k-cell to one coarse cell if all its k directions cross a block boundary (each lower corner in that direction is b-1 modulo b), otherwise to zero. This commutes with the integer boundary operator because in a collapsed direction the two boundary faces either coincide and cancel or themselves collapse. The section B subdivides each coarse cell into the b^k standard fine cells in its geometric coordinate span; A B=1 and the section is also a chain map. Thus for pure Villain integer fluxes Gamma_f=ker(boundary_2) intersect Z^plaquettes, the coarse map A sends Gamma_f onto the corresponding closed integer coarse-surface lattice Gamma_c, not merely into it.

Let P_f project onto span Gamma_f, Sigma=A P_f A*, and write M=Gamma_f intersect ker A, a lattice of fluctuations inside the fiber. Given a coarse integer flux y, the continuous minimum-norm fine field is n0=P_f A* Sigma^+ y, orthogonal to the real kernel of A in span Gamma_f. An integer primitive for that fiber is B y. Exact summation of the fine Gaussian gives

    Pr(A n=y) proportional to exp[-y^T Sigma^+ y/(2 beta)] Θ_M(T y),
    T=B-P_f A* Sigma^+,
    Θ_M(v)=sum_(r in M) exp[-||r+v||²/(2 beta)].

This is a literal exact Villain integer-flux renormalization step, not a Gaussian closure: the shifted theta factor retains all interacting integer constraints. Iteration cannot discard it or replace it by a new independent bare coupling without a theorem. In particular Θ_M(Ty)/Θ_M(0)<=1 by shifted theta domination.

## Four dimensions are marginal for this integer flux blocking

For a coarse momentum K, fine aliases are k=(K+2 pi l)/b, l in {0,...,b-1}^d. For a plaquette orientation I, the map in normalized Fourier conventions is diagonal with entry

    W_I(k)=b^(-d/2) exp[i(b−1) sum_(a in I) k_a] product_(a notin I) sum_(r=0..b−1) exp(i k_a r).

Therefore the continuous covariance proxy is exactly

    Sigma(K)=sum_alias W(k) P_f(k) W(k)^*.

For K→0 along any nonzero direction, the low alias multiplier tends to b^(d/2−2) I. Every other alias term vanishes: a row W_I can survive at K=0 only when every nonzero alias coordinate lies in I; for such a nonzero momentum, the plaquette basis vector of I lies in the exact image of the one-form derivative and hence P_f annihilates it. The matrices are smooth at every nonzero alias. Thus

    Sigma(K) - b^(d−4) P_c(K) -> 0.

This gives the geometric marginal dimension directly for the flux chain map, not by inserting a continuum coupling. Dimension three reduces the low-momentum continuous covariance by b^-1; dimension five increases it by b; dimension four leaves it unchanged. It does not assert the interacting renormalized compact coupling has no flow: that flow sits in the theta factor. This agrees with the classical dimensional distinction also visible in [Driver's lattice scaling definition](https://doi.org/10.1007/BF01212424), which concerns a restricted current-sector theorem and not a full-field pole.

## New exact physical covariance transfer / no-bootstrap theorem

Let K_f(k) be the actual fine compact flux covariance. Shifted theta/Poisson gives 0<=K_f(k)<=beta P_f(k) at every k. The exact actual coarse covariance is

    K_c(K)=sum_alias W(k) K_f(k) W(k)^*.

At each high alias W(k_alias)P_f(k_alias)=0 at K=0, and is O_b(|K|) there by finite differentiability. The high alias terms are therefore positive and their sum is <= O_b(beta |K|²) I. Consequently in dimension four

    K_c(K)=W(K/b) K_f(K/b) W(K/b)^* + O_b(beta |K|²),
    W(K/b)->I.

In particular for a fixed block factor b, if the actual original transverse kernel has a positive directionwise infrared limit then so does the exact coarse kernel, with the same limiting eigenvalues; if it vanishes in the infrared the coarse one also vanishes. This is a no-bootstrap statement about **kinematic coarse graining**, not a no-go for interacting scale-renormalization. A finite chain of exact blockage transformations cannot turn the previously derived local derivative floor by itself into a guaranteed constant infrared floor. A proof sending b to infinity with K must uniformly control the alias remainder and the nonlinear theta correction; the fixed-b limit does not allow that exchange.

## Exact obstruction to using an arbitrary interpolated coarse stiffness

For integer y, choosing another integer linear section B'=B+U with U Gamma_c in M leaves Θ_M(Ty) unchanged by periodicity. But real-valued interpolation at noninteger y depends on U, and its Taylor stiffness need not mean anything physical. The Hessian of minus log Θ_M(Ty) at real y=0 is positive and equal to the pullback of the kernel dual Gaussian covariance times 4 pi² (Poisson), so it can change arbitrarily under U even though the complete integer coarse distribution is identical.

Explicit comparator: fine lattice Z² with covariance weight exp[-(x²+z²)/(2 beta)], A(x,z)=x. All B_s(y)=(y,s y), s integer, are exact sections. For integer y the theta factor is identically its zero value, making the coarse marginal exactly a 1D discrete Gaussian, independent of s. At beta=.2 the exact variance is .141319883 for s=0,1,10,100, but continuous Taylor precision of this chosen extension changes 5,6.4670,151.7003,14675.0292. Therefore assigning a new physical beta by such a Taylor expansion is not justified unless the extension is fixed by an actual observable. This supplies a separate reason the naive repeated-bare-Villain extrapolation of the previous finite-block estimate is invalid.

## Verification and primary context

photon.py directly verifies chain-map identities for all fine plaquettes in two blocks per direction at b=2,3,4 and AB=1 for explicit sections. It computes the full alias matrices and covariance projection checks at b=2,3,4,8 and four shrinking momenta. At b=8 and K=(.001,.0007,-.0003,.0002), covariance eigenvalues on the three coexact modes equal 1.00000279, 1.00000284, 1.00000284. Separate dimension checks at d=3,4,5 for b=2,3 reproduce b^(d−4). It verifies the section example over integer y and three beta choices. All tests passed; photon.json contains the results. Scoped repository searches for coarse+chain+Villain and section+Hessian+Villain found no matching commits; theta+decimation matched unrelated canonical SUGRA work.

Primary gauge RG comparators: [Bałaban 1985, lattice gauge averaging](https://doi.org/10.1007/BF01211042), [Bałaban 1985, background fields at fixed averages](https://doi.org/10.1007/BF01229381), and [Bałaban 1988, cluster expansions](https://doi.org/10.1007/BF01239022). These are substantially more developed RG frameworks; the derivation here makes an exact coarse closed-integer flux transfer and its section pitfalls explicit. [Guth](https://doi.org/10.1103/PhysRevD.21.2291) and [Fröhlich–Spencer](https://doi.org/10.1007/BF01213610) already prove weak-coupling nonconfinement behavior for Villain; [Garban–Sepulveda](https://arxiv.org/abs/2107.04021), especially discussion remark (5), distinguish their Wilson-loop estimates from possible future effective-temperature/homogenization work. No native compact photon pole or uniform fixed-beta pointwise infrared lower has been inferred.
