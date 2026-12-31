# A vacuum-preparation obstruction and direct electric-strip photon witness on fixed Gauss qutrits

## Scope and previous research

The previous pure finite-link spin comparison showed a fully finite-link Maxwell limit when the representation increases, and the collective bundle construction replaced the representation by growing numbers of fixed qutrits but revealed a locality/energy bandwidth obstruction. This investigation attacks the *vacuum* rather than further approximating the electric Hamiltonian. Repo searches for "single mode approximation photon", "electric variance cusp", and "spin1 guided" identified the earlier coherent recovery photon investigation, hodge-clock and chord-information photon reports, the finite-qutrit guided variance study, and the latest collective matching report. The new result is a static necessary condition excluding finite-depth/exponentially correlated Gauss vacua, and a particularly inexpensive electric-strip observable that distinguishes three spectral scenarios. Established background for RK dynamics: [Henley, 2004](https://arxiv.org/abs/cond-mat/0311345). Related stronger spectral restrictions in some frustration-free systems: [Masaoka et al., 2024](https://arxiv.org/abs/2406.06414). No priority is claimed for the Maxwell Fourier kernel or general Fourier analyticity of short-range correlations.

## 1. Gauss + short-range vacuum cannot supply the electric cusp

Consider a cubic lattice of finite electric links with commuting electric operators E_l and exact zero-charge Gauss constraint G E |Omega>=0. The vacuum is assumed translation invariant, or one can average its connected covariance over a choice of spatial origin to extract the translation-invariant structure tensor. Define

    S_ab(k)=sum_r exp(-i k.r)<delta E_a(r) delta E_b(0)>.

It is positive semidefinite at each physical momentum. Exact Gauss implies

    D(k) S(k)=0,   D_a(k)=1-exp(-i k_a).

If the connected correlations are finite range or uniformly exponentially decaying in the thermodynamic limit, S(k) is analytic near k=0. Taking k successively along each of the coordinate axes forces every row of S(0) to vanish. Its first directional derivative vanishes as well: for each complex test vector v, the analytic scalar v^dagger S(k)v is real, nonnegative for either sign of k, and zero at k=0; its first derivative must be zero. Polarization gives the matrix statement

    S(k)=O(|k|^2).

This conflicts with the equal-time Maxwell electric tensor proportional to |k| P_T(k). A finite-depth local circuit of uniformly bounded interaction range applied to a product input has an exactly finite connected correlation range (for local bounded observables), by disjoint backwards light cones. An exact Gauss-neutral state made by such a circuit therefore cannot carry the Maxwell electric vacuum residue in the thermodynamic limit. The same conclusion applies to uniformly exponentially clustering Gauss states. This is an obstruction to **the vacuum construction**, not a claim that every finite-spin gauge model is gapped; a critical long-range-entangled ground state can evade it.

Finite periodic caveat: a nonzero harmonic winding sector or classical mixture of global fluxes is not covered by the zero-mode argument unless its connected harmonic-flux contribution is separately removed. For fixed-range finite-volume covariances, the discrete Fourier Gauss identity implies a Laurent-polynomial identity when the torus exceeds twice the covariance range plus the divergence stencil. The diagonal elements are even and real (the E commute); the vanished constant and evenness already bound each by O(k^2) on the physical momentum mesh. Positive semidefiniteness then bounds cross terms. For a sequence with uniformly bounded second absolute covariance moments, the finite-grid estimate is uniform. No unjustified continuous positivity of an arbitrary finite-grid interpolation is needed.

## 2. Quantitative scale requirement for local preparation

For a transverse component with S(0)=0, write its real connected correlator C(r). Then exactly

    |S(k)| <= (|k|^2/2) sum_r |r|^2 |C(r)|.

If at the minimum nonzero momentum k=2pi/L the desired photon residue is at least a|k| with a>0 independent of L, the covariance second moment must obey

    sum_r |r|^2 |C(r)| >= a L/pi.

For a fixed spin-1 electric observable ||E||<=1, a finite circuit correlation radius d gives an upper bound no larger than 3 d^2 (2d+1)^3 using the max norm for r and |C(r)|<=1. Thus d must grow at least as a constant times L^(1/5) for this single-momentum necessary condition. This crude lower bound is not sharp. A more useful extended-observable test below proves that resolving the growth of strip variance over a macroscopic interval cannot be done with an exactly bounded correlation range. Neither condition restricts the depth of local time evolution once the correct long-range vacuum is prepared.

## 3. Electric strip witness: exact harmonic-number law

Take a periodic L^3 lattice. Define the normalized transverse electric plane operator

    A_x = (1/L) sum_(y,z) E_z(x,y,z),

and total over an x-strip of R planes, F_R=sum_(x=0)^(R-1) A_x. The normalization is sqrt(plane area), not plane area. Fix the zero electric winding sector; then the transverse k=0 component vanishes identically. Translation invariance gives the exact connected variance:

    V_L(R)=(1/L) sum_(k=2pi j/L, j!=0)
                  S_zz(k,0,0) sin^2(Rk/2)/sin^2(k/2).

This is an ordinary equal-time electric measurement, requiring no gauge fixing, no extraction of small real-time frequencies, and no approximation of the compact link algebra.

For the quadratic cubic Maxwell reference with U=K=1, the normalized transverse electric mode has

    S_zz(k,0,0)=|sin(k/2)|.

More generally write S=A 2|sin(k/2)|, A=sqrt(K/U)/2. The infinite-strip one-dimensional covariance is exactly

    C(r)=-4A/[pi(4r^2-1)],  r integer.

The r=0 expression is positive and the sum is zero. Using V(R)=R C(0)+2 sum_(r=1)^(R-1)(R-r)C(r), the difference telescopes:

    V(R)-V(R-1)=4A/[pi(2R-1)],
    V(R)=(4A/pi) sum_(j=1)^R 1/(2j-1)
         =(2A/pi) log R + O(1).

The exact harmonic-number expression uses the full lattice comparator, not just an asymptotic continuum integral.

For an unsuppressed classical Coulombic/RK transverse structure factor S(k)=B for k!=0, the same observable instead gives exactly B R(1-R/L); in the regime R<<L it grows linearly. This ideal comparison isolates the difference between constant classical static flux structure and the quantum Maxwell cusp.

For a zero-winding finite-range covariance with planar C_x(r)=0 beyond d and R,L-R>d, V_L(R) is **exactly constant**: the zero sum of C_x cancels the R term and leaves -2 sum_(r=1)^d r C_x(r). Thus a strip test measuring genuinely resolved growth at widths R0..R1 (both well away from the complement wrap) certifies that covariance range cannot lie below R0. A plateau need not be observed for exponential clustering, but the variance approaches a bounded constant under a uniformly summable first absolute planar moment. Logarithmic strip growth supplies direct evidence for a divergent moment. It does not by itself prove a photon; dynamical positivity and pole tests remain needed.

This is complementary to the previous Wilson spectral first-moment criterion: unsuppressed S at an RK state forces the dominant normalized electric spectral weight below any linear-frequency threshold. A finite-range state has instead *too little* electric residue to be Maxwell. The target is intermediate: S~|k|, strip ~log R, and a concentrated dynamical measure near omega~|k|.

## 4. A completely local spin-1 counterexample with a perfect wrong pole

I constructed an exactly gauge-invariant pure vacuum on fixed qutrit links of a cubic torus. For even L choose the vertex-disjoint-in-edge x-z unit plaquettes with x,z even and all y. Their supports are edge-disjoint. Each loop's oriented flux state is

    |v>=(|-1,-1,-1,-1>_oriented+|0,0,0,0>+|1,1,1,1>_oriented)/sqrt(3).

The remaining links are |0>. Every state in the individual loop superposition is exactly divergence free, and each loop's circulation is contractible; there is no winding flux. Independently applied local loop preparation gives a shallow circuit. On the full qutrit Hilbert space (including charge-violating states) the local parent is

    H=sum_loop (I-|v><v|) + sum_unused_links (I-|0><0|).

The four-link parent commutes with each vertex Gauss operator because its nontrivial off-diagonal components connect only zero-divergence configurations. All terms have bounded norm, bounded degree and finite range. Their supports are disjoint, so the pure ground is unique and the gap is one. Application of a connected electric linear combination to |Omega> creates only one orthogonal loop excitation per term; consequently every nonzero electric spectral probe has exactly one excitation frequency omega=1, with zero multiparticle weight. This is a genuine **sharp pole, but not a massless photon**.

The vacuum has two-cell periodicity in x,z. Average covariance over the four origin types (this translational averaging is not asserted to be a unique pure one-site translation-invariant ground). Each loop variable has variance 2/3; the Fourier amplitude of its two oppositely oriented z links is 1-exp(i k_x). There are L^3/4 loops, so exactly

    S_zz(k,0,0)=(1/6) 4 sin^2(k/2),
    V_L(R)=1/3  (1<=R<L, after origin averaging).

This explicit bounded-degree qutrit vacuum illustrates the theorem and the inadequacy of pole sharpness as a sole criterion.

The executable verifies all four Gauss commutators on the full 81-dimensional plaquette space, whose neutral subspace has dimension three. It verifies the unit-gap electric transition, computes every independent 3D loop orientation and edge-disjointness for L=2,4,6,8 (through 1536 links, 128 loops), and compares direct strip variances against the Fourier prediction for every width. The gauge checks cover all 4 edges of all loops. No full 3^1536 matrix diagonalization is claimed; product independence is exact. The main comparator suite contains 28 strip cases L=32 through 2048, and 51 independent Fourier coefficient integrations validate the harmonic covariance formula with residual below 1.3e-10.

Example L=2048 (A=.5, B=1):

| Strip width | Maxwell lattice | ideal RK | finite-range qutrit |
|--:|--:|--:|--:|
| 1 | .636620 | .999512 | .333333 |
| 256 | 2.381866 | 224.0 | .333333 |
| 512 | 2.577300 | 384.0 | .333333 |
| 1024 | 2.687617 | 512.0 | .333333 |

The finite torus Maxwell values differ from the infinite-strip harmonic expression at macroscopic widths, as expected. This numerical example is a controlled discriminator, not a simulation of an interacting compact Coulomb ground state with fixed spin.

Replay: python vacuumpole.py > vacuumpole.json. The fixed-spin, fixed-coupling massless photon remains open. The result identifies an independent necessary vacuum property, eliminates shallow local-loop preparations, and supplies an integrated equal-time observable with a simple analytic target for the native spin-1 simulations.
