# The two-fermion octahedral flux vacuum, native physical spin, and autonomous joint mass-flux allocation

## Context and principal result

Follow-up to the prior signed FCC count packet (joint_mass_and_geometry_20270101/mass), the parallel full-rank A5 exchange six-return report b1f9172, the new Gaussian Pascal hierarchy, and Life 0.214. The parallel weak-kinetic refinement 22a3edd certifies autonomous extended local rank-three substrate selection and shows finite-temperature entropy obstacles; its matter/geometry lower bound is complementary, not used to establish the present internal vacuum.

We found an entirely different energy principle for selecting the internal structures. On the actual six tetrahedral edges, varying every complex hopping phase freely, a TWO-fermion negative-band energy saturates a universal trace bound exactly when the six edge addresses become the six rays of three mutually unbiased qubit bases. This supplies a projective binary tetrahedral spinor transport, repairing the previous centered matching doublet's non-covariance. At the same time, the previous signed mass graph DOES select the desired non-Pascal interference phase under appropriate fermion filling, without programming that phase. A combined graph with fixed TOTAL eight fermions selects BOTH desired phase structures automatically at the same unit primitive hopping convention.

The result is exact in the specified finite comparator, not a derivation of the physical Standard Model, observed masses, chirality or gravitational coupling. The count graph, marked edge, prior count/Fano constraints, separate octahedron and combined graph, and total particle count are still supplied.

## 1. Exact continuous-phase vacuum theorem from six actual tetrahedral edges

For the tetrahedral coordinates X=(+++,+--,-+-,--+), each edge e=(i,j) has midpoint direction n_e=(X_i+X_j)/2, one of +/- coordinate unit vectors. Two tetrahedral edges are adjacent precisely when they are not opposite and not equal. Their adjacency graph is the octahedron K(2,2,2).

Put one complex hopping mode per edge and allow an arbitrary U(1) phase on every adjacent link. Every absolute hopping amplitude is one. Write A for the Hermitian adjacency, H=-A for one-particle energy. Independently of any phases,

    Tr A=0,     Tr A²=24.

Fill exactly two fermions. With sorted adjacency eigenvalues lambda_1>=...>=lambda_6, maximizing S=lambda_1+lambda_2 minimizes the two-particle energy -S. By Cauchy-Schwarz on the two upper and four remaining eigenvalues,

    24 >= S²/2 + S²/4,
    S <= 4 sqrt(2).

Equality requires and is equivalent to spectrum (2 sqrt(2),2 sqrt(2),-sqrt(2),-sqrt(2),-sqrt(2),-sqrt(2)). It is attained by the following explicit adjacency:

    |n_e> = +1 spinor ray of n_e dot sigma,
    V_e = <n_e|/sqrt(3),
    P=VV^dagger,
    A_*=sqrt(2)(3P-I).

Indeed each antipodal pair is an orthonormal basis and V^dagger V=I. On non-opposite edges, |<n_e|n_f>|=1/sqrt(2), so A_* has exactly unit magnitude on the twelve actual octahedron links, zero diagonal and zero opposite links.

The global minimum over **all continuous phase choices** is therefore -4 sqrt(2), lower than the ordinary flat-phase two-fermion energy -4. This is not a phase scan or an imposed target projector.

### The equality classification

Any saturating adjacency has A=sqrt(2)(3P-I) for a rank-two projector P. Its diagonal enforces P_ee=1/3. Factoring P=VV^dagger gives six normalized two-component vectors sqrt(3)V_e^dagger. Opposite edge nonadjacency makes each opposite pair orthogonal. Unit edge magnitude forces squared overlaps 1/2 among different pairs. Consequently every global minimum gives exactly three qubit mutually unbiased bases. In Bloch coordinates the three ordered positive-axis directions are orthonormal. They can be mapped to the actual tetrahedral midpoint directions by a common unitary if orientation-preserving, or a unitary followed by conjugation if orientation-reversing. Hence for fixed labeled antipodal pairs there are precisely two phase configurations up to vertex rephasings (opposite orientations). Both are equal-energy minimizers.

The energy determines the projector up to gauge and orientation; it does not select one handedness.

For any nonsaturating A, let P be the top-two spectral projector and delta=4 sqrt(2)-S. Then the exact global stability identity is

    || A-sqrt(2)(3P-I) ||_F² = 6 sqrt(2) delta.

This follows directly by expanding the norm and using Tr(AP)=S. Thus energy closeness controls the deviation from the rank-two spinor-frame Gram relation, not just a spectral count.

The eight outward oriented triangular face products of A_* have phase +pi/4, or -pi/4 under conjugation, giving discrete Chern number +1 or -1 from their sum. A four-link oriented equatorial circuit has holonomy -1. Both are exact spinor overlap identities. The proper tetrahedral rotation action on this same selected subspace is checked below.

The unit absolute link assumption matters. If link magnitudes instead adapt as sqrt(2)|<n_e|n_f>| to three arbitrary antipodal spin axes, the same projector spectrum and vacuum energy hold for any relative orientation of those axes, not only orthogonal ones. The weighted graph then no longer selects isotropy. Twenty-five numerical controls corroborate this exact tight-frame observation.

## 2. The physical binary tetrahedral spinor arises on existing edge addresses

The 24 Hurwitz unit quaternions form the binary tetrahedral group 2T. Their two-dimensional matrices u_g act on physical Bloch vectors through the actual proper tetrahedral rotations O_g. Since u_g sends |n_e> to the ray |n_(ge)>, let z(g,e)=<n_(ge)|u_g|n_e> and construct the six-dimensional monomial matrix M_g with M_g[ge,e]=z(g,e). Then

    M_g V=V u_g,
    M_g A_*=A_* M_g,
    M_g M_h=M_(gh),
    M_(central -1)=-I6.

The same six existing edge addresses thus carry a physical spinor, as opposed to the previous ordinary matching doublet on which the Klein V4 acted trivially. All 576 quaternion multiplication and matrix composition identities and 24 physical vector-adjoint covariance comparisons pass. The maximum matrix residual is 2.23e-16.

The six-dimensional monomial representation is exactly the direct sum 2+2'+2'' of three projective spinor doublets. On the matching axes the cyclic quotient 2T/Q8=C3 acts by a cyclic permutation. Multiplying V rowwise by the three powers of the corresponding cube-root matching phases produces three mutually orthogonal doublet embeddings, with characters twisted by this C3 quotient. The unit-hop adjacency selects the untwisted geometric V doublet below the four other states by a gap 3 sqrt(2). This triplication is one of possible spinorial symmetry types; it is not three observed particle families.

In the existing signed mass graph, the 96 raw states include the count/matched-edge chart of dimension 9 times 6. The spectator fSWAP never changes the marked edge, and its signed count raising matrix acts identically on each of the six edge-address fibers. Thus the monomial phase action depending only on edge commutes with the raw signed collision alongside its proper label permutation. The 18-dimensional subspace count times V reduces the actual signed operator and retains every previous signed singular gap, including .000744908, .084021315, .405202322, with a genuine spatial spinor doublet degeneracy. The old FCC collision translation words, after compensation and coherent sums as in the preceding packet, can use this physical Pauli frame instead of the noncovariant matching doublet. There is no new propagating raw record factor.

The two fermions occupying the selected edge doublet form a filled Slater determinant; the single-particle doublet is its low edge-energy manifold, not an independently demonstrated available physical particle in that filled vacuum. Reusing this spinor manifold in a propagating matter sector still requires a physical embedding/occupation mechanism. The phase vacuum theorem and the covariant propagation algebra do not by themselves implement such dynamics.

## 3. The signed mass flux itself selects under fermion filling

The previous signed 3x3 count graph N has four independent binary plaquette holonomies. Its chiral flag Hamiltonian has off-diagonal D=I+3 sqrt(2) N. We keep the native unit matching and Fano-incidence magnitudes. Allow all 16 binary holonomy patterns and choose the fermion filling through energy, not through a supplied occupation-dependent sign.

At half-filling nine fermions occupy all negative levels; then the flat flux wins, exactly as in the previous negative result. But for two OR six fermions the favored phase is precisely the single off-diagonal pi flux (either transpose orientation). The relevant energies are the negative sums of the largest corresponding singular values.

For clarity, the top-two sum in the favored signed case is 15.18654971085; flat is 15.14028064001. The closest other pattern, two off-diagonal pi fluxes, lies 0.001341382874 above its energy. The stronger six-fermion phase comparison has a strict energy margin 0.0301421552684 against every other phase pattern.

All 16 integer characteristic polynomials of D^T D are computed exactly by diagonal similarity removing sqrt(2); nine roots for every class are isolated with rational intervals at precision 1e-24, square roots bounded by integer square roots at resolution 1e-20. All fillings zero through nine are certified. Equal minimizing orientations have identical characteristic polynomials. The Z2 restriction on count link phases is supplied (fermionic sign gauge); an arbitrary U(1) count flux may change the minimizers and is not covered. The prior fSWAP collision implements precisely the selected sign up to gauge, so the previously programmed phase is now an energy minimum in this filling model.

As before the three selected light singular values have scale-free ratio 0.0427558646, not the observed charged-lepton value. In the weak-matching limit their exact ratio 1/48 survives. Nothing here fits physical mass data.

## 4. ONE conserved number sector simultaneously selects both phases

Combine the 18-flag-orbital signed graph and six-edge phased adjacency as a direct-sum one-particle Hamiltonian. Use unit edge hopping and native count magnitudes, conserve only total fermion number EIGHT (all 24 orbitals available). It is not necessary to independently specify count and octahedron fillings.

Let F_n be the maximum sum of the top n count singular values over all Z2 flux classes. For the edge graph, the trace bound gives E_m <= 2 sqrt(m(6-m)) for m=0,...,6, with E_1=E_5<=4 by maximum degree and trace zero. E_2=4 sqrt(2) is attained by the spinor phase.

Then for every allocation n count particles and 8-n edge particles, the negative ground energy is bounded below by -(F_n+E_(8-n)). The candidate n=6 attains its bound. Exact rational interval comparisons give:

| count | edge | upper bound on -energy |
|---:|---:|---:|
| 2 | 6 | 15.18654971 |
| 3 | 5 | 25.30665300 |
| 4 | 4 | 33.08293009 |
| 5 | 3 | 38.07341672 |
| 6 | 2 | **41.53287263 attained** |
| 7 | 1 | 40.75314756 |
| 8 | 0 | 36.80564172 |

Thus the exact global vacuum over the entire product of discrete count fluxes, continuous edge phases and all allowed allocations selects (6,2) and both desired flux minima. The strict allocation margin is >0.779725, and the count sign margin within the selected allocation is >0.030142. There is no relative fitted amplitude; the edge unit rate and original count unit Fano graph determine the selected filling together.

A separate four-total-fermion comparator also selects count2 + edge2 for an open interval of relative edge hopping approximately (3.693809,20.935385); at J=4 the exact optimum is -37.8139667088. This additional example shows that the mechanism is not specific to one total count but is not needed for the stronger equal-coupling eight-fermion result.

The graph direct sum is a supplied band architecture; microscopic derivation of these bands plus the total eight occupancy is still open. The prior count/Fano projection is retained. This is one shared conserved number sector with autonomous phase and allocation selection, not proof that the raw unprojected 96-state substrate chooses these bands spontaneously.

## 5. Reciprocal contact: independent band particle numbers need not remain conserved

Add a real hopping t between one count orbital (central occupation, first flag) and one edge orbital, which preserves TOTAL eight fermions but not their separate counts. The bridge is a rank-two one-particle Hermitian perturbation with eigenvalues +/- t. In every CAR number sector its second-quantized operator norm is t, not total particle number times t. Therefore the static ground energy at every fixed flux pair changes by at most t. If t < half the exact signed-flux margin, i.e. t<0.01507107763, the desired Z2 flux remains globally selected under continuous edge phase optimization. This is a rigorous perturbation bound. In fact the off-diagonal bridge has zero expectation in the unperturbed optimum Slater state, giving an improved bound t<0.03014215527 against any undesired static Z2 sign for this bridge alone.

For stronger contacts we numerically minimize all 16 sign classes over seven independent continuous edge phase coordinates, initialized at both MUB orientations plus two deterministic random phase seeds. 192 local optimizations are performed; no global unit-contact optimality is claimed. In all three tested contacts t=1/81, .1, 1 the best found sign remains the desired off-diagonal pi flux. The largest unit contact gives:

- Ground energy -41.6088501156.
- Expected count population 6.01229597 (not exactly six).
- Count population variance 0.01803194.
- Edge spectral defect delta=0.000297893664, Gram norm defect²=0.00252771156.

For a Slater projector P, the count variance Tr(P_C-P_C²), on the count-block restriction P_C, is exact and nonzero when the two blocks are quantum entangled. Thus the contact genuinely exchanges particles and preserves only the total number, unlike the disconnected control. Continuous edge phases deform slightly; the MUB structure becomes approximate rather than exactly pinned. Larger contacts and arbitrary multi-link mixing may destroy the selected phase.

## 6. Finite nonzero dynamics of BOTH flux registers

One can also quantize the two phase degrees rather than hold them static. Use 16 binary count plaquette sign configurations and seven compact cycle angles (the first Betti number of the octahedron), and the actual conditional 24-orbital CAR Hamiltonian at total eight. Add positive count-sign flip energy Gamma sum_(i=1..4)(I-X_i) and compact cycle kinetic -kappa sum_(j=1..7)partial_theta_j². These are supplied physical flux kinetic terms, not a derivation of full Gauss law.

Let E_* be the exact disconnected static optimum, Delta_Z the count sign margin and Delta_A the allocation margin. At each flux configuration, the static matter energy obeys

    E(config) >= E_* + Delta_Z 1_badSign,
    E(config) >= E_* + min(Delta_A,delta_edge),

where delta_edge=4 sqrt(2)-S2(A), using the exact allocation comparison. These inequalities remain valid as operator lower bounds after tensoring with all matter states and subtracting the bridge norm t.

For an upper trial choose the optimal count configuration and the corresponding exact filled matter Slater determinant, localize each of seven edge angles within +/-epsilon of the optimum using normalized cos(pi theta/(2epsilon)), and keep the matter determinant constant in that gauge. The sign flip diagonal costs 4 Gamma. The angle kinetic cost is 7 kappa pi²/(4 epsilon²). Each free edge's potential-energy expectation rises by at most epsilon²/(3 sqrt(2)), since its optimal occupied projector has |P_ij|=1/(3 sqrt(2)) and cos deviation bound. The bridge expectation vanishes in the unperturbed product Slater. Optimize epsilon=(3 sqrt(2) kappa pi²/4)^(1/4), provided epsilon<pi. This gives exact energy excess relative to lower bound:

    E_ground - E_* + t <= t + 4 Gamma + C sqrt(kappa),
    C=7 pi / sqrt(3 sqrt(2)).

Thus every joint ground state has bad-sign probability <=(t+4 Gamma+C sqrt(kappa))/Delta_Z, and expected edge defect <=max(1,4 sqrt(2)/Delta_A) times that same energy budget. The Gram-defect stability identity converts the latter to explicit mean-square deviation. This is a variational bound on the **full matter and flux Hilbert space**, not a Born-Oppenheimer approximation or a claimed numerical exact rotor diagonalization. At fixed strictly positive small t,Gamma,kappa it gives simultaneous concentration. The frozen JSON records one conservative geometric-power choice t=3^-6, Gamma=3^-12, kappa=3^-20. These small parameters are sufficient controls, not derived coupling constants.

## 7. FCC inverse Laplacian normalization for the gravity program

The previous signed spectator collision derived six native FCC voltages d_e=X_i-X_j and the lattice basis rows (0,2,2),(2,0,2),(2,2,0). The basis determinant is 16 and sum_e d_e d_e^T=16 I, both checked exactly again.

For unnormalized nearest-link graph Laplacian L(k)=2 sum_e(1-cos(k dot d_e)), its small-k value is 16 |k|²+O(k⁴). On the physical voltage lattice the Fourier inversion measure is 16/(2pi)^3 d³k, since the primitive cell has volume 16. The two factors cancel:

    G_FCC(x) ~ (1/(4 pi |x|)).

This is the large-distance native inverse-Laplacian normalization with no extra direction-count factor. 64³,128³,192³ FFT controls use differences G(r)-G(2r) to remove the leading finite-volume offset. The continuum coefficient is obtained from the exact volume and covariance, not fitted to these samples. This directly applies if the parent exchange-clock derivation produces a reciprocal inverse-Laplacian energy-source term on this native lattice. It supplies a geometric normalization check, not the value/sign of an unsupplied gravitational coupling or a spin-two derivation.

## Primary references and project novelty limits

- Wootters & Fields, [Optimal state-determination by mutually unbiased measurements](https://doi.org/10.1016/0003-4916(89)90322-9): qubit MUB framework. The two-fermion graph variational equality selecting a MUB projector is the project-specific derivation here.
- [Measurement of the Pancharatnam phase for a light beam](https://opg.optica.org/ol/abstract.cfm?uri=ol-13-7-562): geometric spinor phase equal to half solid angle. The octahedron triangular/equatorial phases are checked directly.
- Lieb, [Flux Phase of the Half-Filled Band](https://doi.org/10.1103/PhysRevLett.73.2158): lattice-specific flux-energy selection. Our count6 and edge2 fillings are not half-filled, and the trace-bound proof is independent of that theorem.
- Uchiyama, [Green's Functions for Random Walks on Z^N](https://doi.org/10.1112/S0024611598000458): large-distance lattice Green asymptotics. The FCC determinant/metric cancellation is the native geometric calculation.
- The prior signed FCC and positive Gaussian Pascal papers provide the mass graph alternatives; the present work does not invalidate the positive Gaussian Pascal construction or newly predict observed masses.

## Replay

Python 3 with NumPy, SciPy, SymPy. Run `python -B verify.py`; it executes spin_lift.py, joint_vacuum.py, reciprocal.py and fcc_green.py, writing their JSON files. The copied spatial.py and flux.py are standalone source dependencies from the previous signed FCC packet. No network or project checkout is needed.
