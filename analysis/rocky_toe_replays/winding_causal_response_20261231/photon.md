# Acoustic Maxwell block bridges and boundary-uniform discrete sheet scores

Current master 3df53051 (Life v0.99), following the actual compact positive current bridge variance in dec31j/photon.md. We compute an explicit constant-infrared *noncompact Gaussian comparator* local bridge certificate, derive a distribution-free bounded observable target to transfer it, and develop exact finite-difference score identities and boundary-uniform variance lower bounds for actual Wilson time-sliced electric bridges. The central transfer from compact to Gaussian at weak fixed coupling remains unresolved. Related primary references: [Guth, nonconfining four-dimensional U(1)](https://doi.org/10.1103/PhysRevD.21.2291), [Fröhlich–Spencer massless phase](https://doi.org/10.1007/BF01213610), [Baricz, bounds for modified-Bessel Turánians](https://arxiv.org/abs/1202.4853), [Kogut–Susskind Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395). We do not assume isotropic Euclidean weak-coupling estimates carry uniformly to the anisotropic Wilson Hamiltonian.

## 1. Exact acoustic occupation variance of a Gaussian Maxwell bridge

For a noncompact harmonic Maxwell mode, electric basis imaginary-time Hamiltonian is a harmonic oscillator with kinetic coefficient K λ, potential U E²/2, λ a transverse curl eigenvalue. Ground-state transformed electric process is stationary real OU with rate ω=√(UKλ), variance ω/(2U), and covariance ω exp(−ω|t−s|)/(2U). Conditional on its endpoints E(0), E(T), its integrated occupation I=∫_0^T E(s)ds has **endpoint-independent variance**

 U Var(I|endpoints)/T = g(ωT) = 1−(2/(ωT)) tanh(ωT/2).

Proof: unconditional variance is (T/U)[1−(1−e^(−x))/x], x=ωT. The covariance of I with each endpoint is (1−e^(−x))/(2U); the 2x2 endpoint covariance has diagonal ω/(2U) and off-diagonal ω e^(−x)/(2U). Subtract the endpoint regression variance, exactly (1−e^(−x))²/[Uω(1+e^(−x))]. The result is g, monotone increasing, g(x)=x²/12+O(x⁴), tending to 1 at large x. At acoustic duration T~1/ω it is strictly positive. Thus the time-endpoint conditioning used in compact bridge certificates does not destroy harmonic acoustic response.

## 2. A spatially local acoustic-scale certificate bounded below explicitly

Partition even L periodic lattice vertices into eight disjoint open cubes with M=L/2 vertices per direction and R=M−1 internal edges in each direction; use only wholly internal links and plaquettes in each block. For the Gaussian **electric-path** representation, kinetic diffusion matrix before ground transform comes from plaquette Brownian shifts, K C^T C. Condition exterior plaquette Brownian drivers and endpoints as in the integer jump block proof. Inside each block, independent internal Brownian shifts act through C_B^T, with quadratic electric potential U||E_B||²/2 and externally fixed additive path increments. Because the free increments are Gaussian and the killing potential is quadratic, these external increments and endpoints change only the bridge mean, not its covariance. This is the Gaussian comparator analogue of the previous positive compact conditional bridge factorization, not a claim about conditioning Gaussian exterior electric measurements while leaving their Brownian drivers unknown. On im C_B^T the conditional bridge decomposes into independent harmonic modes.

The open-cube cubical Hodge spectrum follows from tensor-product incidence. In one dimension on M vertices, D maps vertex cosines v_m(x)∝cos[πm(x+1/2)/M] to signed edge sines e_m(x)∝sin[πm(x+1)/M], with singular values d_m=2sin(πm/(2M)), m=1,...,M−1. On a 3D product, a multi-index with r>0 nonzero entries has r allowed oriented-link factors, one gradient direction, and r−1 coexact directions. Thus all coexact directions have r>=2 and squared curl eigenvalue at least

 λ_B,min=8 sin²(π/(2M))=2 λ_global,   λ_global=4 sin²(π/L).

Take the fundamental global real unit transverse mode f_y(x,y,z)=√(2/L³) cos(2πx/L), other components zero. In each box a coexact test mode of multi-index (1,1,0) is
  g_B=(e_1(x)v_1(y)−v_1(x)e_1(y))/√2 times constant normalized z factor,
with each term placed in its corresponding link polarization. Its overlap squared with f on the box is exactly
  |<f_B,g_B>|² = M cos²(π/L) cot²(π/L)/L³.
The x-vertex cosine overlap is √(M/2) cos(π/L), the y-edge sine sum is √(2/M) cot(π/L), and the z-normalization sum √M; translating the box in x changes only overall sign. Summing eight disjoint boxes proves projection weight at least

 Σ_B ||P_coexact,B f_B||² >= w_L = 4 cos²(π/L) cot²(π/L)/L² -> 4/π².

At T=τ/(√UK √λ_global) every internal acoustic mode satisfies ω_B T>=√2 τ. By previous endpoint bridge formula and monotonicity,

 Gaussian conditional block certificate S_f >= w_L g(√2 τ).

This is a strictly positive infrared limit, e.g. τ=3 gives approximately .22. It demonstrates explicitly how growing *spatially confined* spacetime bridges retain constant acoustic occupation variance despite zero total oriented variation and fixed exterior. It avoids an argument from a full periodic free oscillator alone.

## 3. A bounded two-replica criterion for transferring the benchmark

Given actual compact boundary data, sample two independent copies I_B and I'_B of its scalar integrated occupation. For any real q,
 Var(I_B|boundary)>= [1−E cos(q(I_B−I'_B)|boundary)]/q²
 = [1−|E exp(iq I_B|boundary)|²]/q².
This follows from 1−cos x<=x²/2 and E(I_B−I'_B)²=2Var I_B. The statistic is bounded in [0,2] before scaling, needs no centering, and is directly usable in the previous local bridge lower bound. For Gaussian variance σ_B², taking q=1/σ_B gives ratio exactly (1−e^(−1)) σ_B². The desired constant compact infrared certificate can therefore be obtained by proving only the projected two-replica characteristic expectation is bounded away from one at these acoustic scales (or within a fixed margin of the Gaussian prediction), rather than a complete convergence theorem for all integer bridge configurations or unbounded path moments. The Gaussian witness is nonzero; showing the actual fixed-coupling comparison is still necessary.

## 4. Exact finite-difference covariance bound on constrained integer bridges

For a compact time-sliced Wilson electric bridge, spatial plaquette updates have Fourier-character weights I_m(εK), and electric temporal current weights exp(−ε U n_e²/2). This follows by expanding one Trotter factor exp(εK cos B)=Σ_m I_m(εK)exp(i m B), with real positive Bessel coefficients; each time-slice current obeys n_(t+1)−n_t=C^T m_t. Endpoints and crossing updates are fixed by boundary conditioning as before. The free integer variables form an affine lattice x in Λ_0+Γ with separable potential V(x)=Σ_i V_i(x_i). Here Γ consists of allowed neutral sheets preserving all conditioned variables. This is exact for the time-sliced transfer product; Hamiltonian continuous time requires ε→0.

For any shift c∈Γ, define R_c(x)=p(x−c)/p(x), p∝exp(−V) on the affine lattice. Exact substitution gives E R_c=1 and for a linear observable Y=u·x, Cov(Y,R_c)=u·c. More strongly,

 E R_c R_d = E exp[D_c D_d V(x)],
 D_cD_d V=V(x)+V(x+c+d)−V(x+c)−V(x+d).

This follows by shifting summation variable by c+d; it is valid regardless of the affine constraint and endpoints. **If the supports of c,d in the separable action variables are disjoint, the mixed difference is zero identically, so their score covariance is zero exactly even if the physical bridge has arbitrarily strong correlations.**

Take centered antisymmetric score φ_c=(R_c−R_(−c))/2. For a finite family of permitted sheets c_i its Gram G has entries given exactly by quarter of the four mixed-difference exponential expectations with alternating signs. Since Cov(Y,φ_c)=u·c, Cauchy/Schur complement gives the discrete finite-difference response

 Var(Y)>= v^T G^+ v,  v_i=u·c_i,

where G^+ is pseudoinverse (v lies in its range). The score is a concrete bridge estimator, no unknown amplitudes. It optimizes interference of observed sheet responses and uses locality of action-variable overlaps instead of locality of the fluctuating configurations.

For a constrained discrete Gaussian V=x^T A x/2+linear, this Gram simplifies exactly to G_ij=sinh(c_i^T A c_j), independent of affine center/boundary. For Wilson Bessel separable factors we have an explicit configuration-independent bound. If 0<=V_i(n+1)−2V_i(n)+V_i(n−1)<=a_i, integer telescoping gives |D_cD_d V|<=b_cd=Σ_i a_i|c_i d_i|. Consequently |G_ij|<=sinh(b_ij) by pairing the four expectations in [exp(−b),exp(b)], and disjoint factors still exactly orthogonal. Thus a computable boundary-uniform lower certificate is

 Var(Y)>= ||v||² / max_i Σ_j sinh(b_ij).

For electric factor a_i=ε U; for magnetic update factor V(m)=−log I_m(z), z=εK, Turán inequality implies convexity. Put r_n=I_(n+1)/I_n. For n>=1, recurrence 1/r_(n−1)=2n/z+r_n, and decreasing r_n gives
 I_n²/(I_(n−1) I_(n+1))=r_(n−1)/r_n=(2(n+1)/z+r_(n+1))/(2n/z+r_n)<=1+1/n<=2.
Symmetry handles negative n, while n=0 has curvature 2 log(I_0/I_1). Hence a_m=max(log 2,2log(I_0(z)/I_1(z))) valid for every magnetic integer and every boundary. This bound is conservative especially at large z.

This is a rigorous time-sliced compact bridge lower criterion, but not a uniform Hamiltonian-limit result. As ε→0, a_m at zero diverges like 2 log(2/(εK)); taking sinh of sheet overlaps may strongly degrade the bound. Large sheets can also have large score costs. Neither direct isotropic Gaussian dominance nor naive single-sheet finite difference justifies transfer of the Gaussian spatial-acoustic result. Optimized mixtures of time shifts, connected sheet overlap spectra, or direct projected-characteristic control must overcome these costs.

## 5. Verifier

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. Exact open-cube overlap verified for seven even sizes through L=1024 and three acoustic time scales, with numerical OU bridge quadrature. Constrained integer bridge finite-difference controls enumerate four inner-time current coordinates (one square circulation, electric term 2Uε n²), three Wilson Bessel weight/end-point cases and one discrete Gaussian comparison. Verify score means/covariance, zero Gram for disjoint supports in height-and-difference variables, mixed-difference Gram equality, Gaussian sinh identity, and both exact and boundary-uniform lower bounds. Numerical cutoff tails are checked in output; analytic identities require unbounded lattice as stated. Bessel curvature tested on six couplings and valid orders through 100, avoiding floating underflow. Synthetic Gaussian and short time-sliced Wilson controls are not large-volume actual Hamiltonian infrared simulations.

Main remaining challenge: prove the bounded two-replica acoustic-scale scalar comparison for actual weak-coupling Wilson integer bridges, or a multiscale sheet score with uniformly favorable Gram spectrum in the continuous-time limit. This pass supplies an explicit nonzero Gaussian target and boundary-uniform compact variance estimates, not a verified compact massless phase or physical photon.
