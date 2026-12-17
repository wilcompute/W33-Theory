# Thermal selection of the exceptional cubic and a sign census

17 December 2026. Base bc019e46e. Run [cubic oscillator](toe_20261217_cubic_oscillator.py) and [thermal roots](toe_20261217_thermal_roots.py) with Python, NumPy, SciPy and SymPy. [Integer tests](toe_20261217_cubic_oscillator.json) and [root census and isomorphism](toe_20261217_thermal_roots.json) are committed. The input is the signed derivative at site 27 of the December 16 memory quartic. The [previous calculation](TOE_20261217_LOCAL_FLAVOR_AND_FAULTS.md) identifies it with the exceptional determinant. Classical context includes the 120 Steiner pairs and 40 triads in docs/index.html and the [cubic surface literature](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/autocubic.pdf). No priority claim is intended.

## Main result

Hold the support of 45 triples and all coefficient magnitudes fixed. Write C for multiplication by the cubic on the 27-mode bosonic Bargmann space, with coefficients s_t exp(i θ_t) relative to the reference signs s_t. Monomials have squared norm equal to the product of occupancy factorials. Choose H=C†C. This positive Hamiltonian preserves particle number. At reference phases both Heisenberg actions of the earlier report commute with H by second quantization. The diagonal torus preserving each term gives six independent conserved linear combinations of occupation numbers at every phase.

**In the three-particle sector, at every inverse temperature β>0, the partition function is maximized exactly at the reference phases modulo rephasing the 27 modes.** The same orbit uniquely maximizes the continuous symmetry dimension. Fixing support, magnitudes, Hamiltonian and particle number is essential. This says nothing by itself about a dynamical field choosing those phases in spacetime.

Exact reference spectra from integer polynomial annihilation and projector traces follow. Multiplicities are in parentheses.

| Number | Spectrum |
|---:|---|
|0|45 (1)|
|1|50 (27)|
|2|55 (351), 60 (27)|
|3|60 (3003), 66 (650), 120 (1)|

The two-particle spectrum is independent of phases. The five pairs through each site form one derivative vector of norm squared five. Distinct derivatives have disjoint support. Normal ordering gives 55 I plus their frame operator. The test repeats all 45 single flips.

## Proof via the tangent map

Let c=C applied to the vacuum and M have the 729 columns x_j ∂_i c. M is the infinitesimal GL(27) orbit map. Normal ordering on the three-particle space gives

    H = 60 I + M M† + |c><c|.

The full contraction is 45, double contractions contribute five times particle number, single contractions give M M† by inserting a one-particle identity, and the uncontracted term is the rank-one operator. The trace direction maps to 3c. Each diagonal column pairs with c with value 5, all others pair to zero. Hence M M† c=15c and Hc=120c since ||c||²=45.

The diagonal block of M†M is the ordinary incidence Gram AᵀA for the 45 by 27 line-site matrix A. It is independent of phases. Off diagonal the shared monomials give exactly 270 isolated entries of value 6 and 72 blocks of size six with diagonal 5 and off-diagonal entries of modulus one. The verifier constructs these blocks from support and checks the individual overlaps. With the signs absorbed, each six-block is a magnetic Laplacian of a complete graph, with energy sum over edges of |v_i−u_ij v_j|², u_ij the negative off-diagonal entry. The nullity is one iff every triangular phase product is one, otherwise zero. At the reference all blocks are flat.

Form the 120 grids from pairs of distinct partitions of nine sites into three lines. Orient each grid as one partition minus the other and put those rows in R. Every triangle in the 72 blocks uses precisely the six coefficients of such a grid, three conjugated. Each grid occurs twelve times among the 1,440 triangles. The reference product of its six signs is −1. These facts are checked by incidence enumeration. Thus the change in the third moment, using six oriented walks per triangle, is

    Δ tr H³ = 72 Σ_g (1 − cos((R θ)_g)).

No other terms vary since the diagonal and edge magnitudes are fixed and the c eigenvalue shift is constant. The oscillator test checks the identity separately using the full 3654-dimensional Gram matrix at random phases, one flip and all positive signs.

RA=0, rank A=21, and R has 24 nonzero Smith factors all equal to one. Its torus kernel is connected, of dimension 21, hence equals the site rephasing image. Also RᵀR has positive eigenvalue 30 repeated 24 times. The Hessian of the third moment is therefore exactly 2160 times the transverse projector. The first two traces are phase independent.

Remove the eigenvector c and subtract 60 I. The remaining 3653 eigenvalues x are nonnegative, with sum 3900 and sum of squares 23400. At reference they are 3003 zeros and 650 sixes. For β>0 interpolate exp(−βx) by the quadratic matching its value at zero and value and derivative at six. The interpolation remainder is −β³ exp(−βξ) x(x−6)²/6. Summing proves the partition claim with strict inequality unless every x is zero or six. Equality is exactly zero third-moment excess. Equivalently the shifted partition deficit is bounded below by β³ exp(−10β) Δ tr H³/6 since the magnetic blocks have spectrum in [0,10] and the remaining nontrace eigenvalues are fixed zeros and sixes. Cauchy-Schwarz also forces rank at least 650 on this complement with equality only in the same case. Including c, stabilizer dimension is at most 729−651=78.

## All binary phases

The grid syndrome is a binary [120,24,16] linear code. All 2^24 syndrome weights are enumerated by splitting the generating basis in half. The 45 minimum words are precisely individual coefficient flips modulo gauge. The minimum nonzero third-moment excess is 2304. The reference trace is 837248400.

For the Lie algebra census, use 21 pivot signs to fix gauge. Each of the 72 root blocks requires ten independent binary equations for flatness. Enumerate the 2^14 solutions per block and union them as bitmasks, assigning the complement to the diagonal torus alone. This avoids diagonalizing millions of matrices. The diagonal Lie algebra is ker A. Restrict the weights e_j−e_i to it by orthogonal projection. The exact projected Gram is checked over the rationals. Each six-block has one common weight. A flat block contributes one root space. Opposite blocks are paired by transposition with conjugation, which preserves the flat kernel by reversing the shared-line phase ratios (equivalently use the compact stabilizer argument below).

For clarity, the stabilizer is closed under Hermitian adjoint. The one-body contraction of c is 5I, so for any infinitesimal X, the squared norms of Xc and X†c differ by the expectation of their commutator, proportional to tr[X,X†]=0. The diagonal six-torus is maximal since no off-diagonal weight vanishes. Thus the surviving equal-length roots form a simply laced root system. Nonorthogonality components and their sizes identify the ADE types. Central dimension is six minus semisimple rank.

| Semisimple type | Gauge classes |
|---|---:|
| none |16251092|
| A1 |479088|
| A1² |35640|
| A2 |4560|
| A1³ |4320|
| A1⁴ |1080|
| A1² A2 |1080|
| A1² A3 |270|
| D4 |45|
| A2³ |40|
| E6 |1|

A single flip gives D4 plus two commuting diagonal generators. Flipping the six coefficients of any grid produces A2³. The 120 grids collapse three-to-one into 40 such classes. For each class the three supports partition the 27 sites. This exhausts that stratum.

**A pair experiment recovers the dual geometry.** Compose two distinct A2³ defects by XOR. Of 780 pairs, 540 retain A1⁴ and 240 retain only the torus. Join pairs of the latter type. The adjacency satisfies N²=8I−2N+4J with J all ones. To distinguish same-parameter geometries, count common neighbors of independent triples. This graph has 1080 triples with zero and 2160 with two. The symplectic point graph has 2880 with one and 360 with four. The verifier builds all isotropic lines over F3, solves an explicit isomorphism to their intersection graph and checks every pair. The JSON maps gauge masks to four projective points per line. Here the geometry follows from symmetry loss under composing defects.
