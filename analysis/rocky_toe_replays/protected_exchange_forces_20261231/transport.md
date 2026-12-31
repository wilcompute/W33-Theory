# Continuous native charged exchange, and the odd-CAR transition rank theorem

## Result and relation to the prior packet

The earlier native whole-site gauge swap exchanged the affine logical direction as well as its charge syndrome, but the stationary code parent had to be removed or compensated during a splitter pulse. Here I instead construct stationary-parent Hamiltonians. The key discovery is a distinction between *one charge sign in isolation* and *independent control of both signs*.

Use nine local fermionic modes indexed by the affine plane F3². Let C be the unnormalized 84×4 matrix of the three oriented lines in each of four directions. Thus C†C=3I. Let D_h=(c_i C)_i, D_p=(c_i† C)_i. They obey D_h†D_h=I_36, D_p†D_p=2I_36. This uses the same affine code and physical charge convention (neutral occupation 3, hole occupation 2, interstitial occupation 4) as exchange.py in the previous packet. The exact code identity C†c_i†c_j C=δ_ij I_4 follows from the affine-plane line incidence: two distinct direction lines intersect at one point, a one-particle change cannot connect such triples, and every point occurs once in each parallel class.

The calculation is motivated by the established error-transparent Hamiltonian approach of [Vy, Wang and Jacobs, NJP 15 053002](https://doi.org/10.1088/1367-2630/15/5/053002), and complements our preceding exact switched gauge transfer. It concerns a finite native code, not generic claims of new fermionic hopping.

## 1. Exact locality lower bound and constructive projected repair

An odd local annihilator A induces two raw transition maps

    H_i=C† c_i† A C,
    P_i=C† A c_i† C.

H_i describes neutral→hole, P_i describes interstitial→neutral. Their physical normalized versions are H_i/√3 and P_i/√6. Each sign separately needs a 36×4 (or 4×36) transition, so there are 144 independent entries.

I enumerated all normal-ordered odd monomials with net annihilation one, using antisymmetric CAR signs. The exact integer rank certificates are:

| maximum CAR degree | monomials including lower degree | hole alone | interstitial alone | both jointly |
|---|---:|---:|---:|---:|
| 1 | 9 | 9 | 9 | 9 |
| 3 | 333 | 144 | 144 | 153 |
| 5 | 3357 | — | — | 288 |

Full rank modulo either 257 or 509 proves the corresponding full rank over Q, not merely numerical invertibility. Both primes agree for every tested rank; the degree-3 upper bound is exact as follows.

At degree one, only label-preserving transitions occur. To exchange the entire payload across a bond for two different initial logical directions, both endpoints must change direction while one loses a particle and the other gains one. Any monomial of at most four total CAR factors has degree one on at least one endpoint, and hence vanishes between the target and source. Thus no first-order projected one- or two-body number-conserving local link Hamiltonian realizes full payload exchange. Degree three at each endpoint is sufficient for each sign independently. Their product is a number-conserving three-body interaction (six fermionic factors); the oriented gauge-link shift compensates the net unit transfer.

## 2. Why both charge signs are not independently controlled at cubic order

The anticommutator gives

    H_i+P_i=C†{c_i†,A}C.

For A of degree at most three, the right side is a scalar matrix for every i, since the odd CAR anticommutator reduces to constant and one-body number-preserving terms. Consequently the non-scalar components of H_i and P_i are opposites. There are 9×15=135 independent constraints on the 288-dimensional joint transition space, allowing at most 153 dimensions. The modular rank reaches precisely 153: no other constraints exist. The verifier checks 47,952 exact integer scalar identities for the entire cubic monomial set.

This is a direct relation between error correction and the microscopic charge-conjugate control algebra. In normalized coordinates, non-scalar transitions in opposite-sign sectors must have opposite amplitudes in the ratio √2. The equality is therefore *not* arbitrary particle-antiparticle control. A particular effective bond might evade a desired charge-asymmetry using interference, but independent arbitrary local maps cannot do so at degree three.

Quintic terms remove the obstruction: both signs' joint map has rank 288, so arbitrary sign-selective local matrix units, including one sign with the other identically zero, exist. Tensor products of such odd operators on neighboring cells yield gauge-covariant five-body number-conserving bond terms. They give arbitrary projected hopping and neutral-pair creation/annihilation maps at the same time, without requiring a separate carrier. They do not constitute a proof that every desired joint bond map needs five-body terms; the minimal mixed cubic/quintic synthesis is a future optimization.

The coefficients can be obtained by rational linear algebra on integer matrices, with overall algebraic normalization factors for physical matrix units. The verifier uses floating least squares only to exhibit concrete normalized controls after exact rank certification. Three sample controls have coefficient l1 norms 2.954675, 2.954675 and 2.737665 and maximum compressed residual 2.45e-15. Each odd monomial has operator norm at most one, so these give finite explicit microscopic norm bounds.

## 3. Stationary parent with genuine physical CAR dynamics

Let P_x project onto the complete local native neutral/hole/interstitial manifold, and use H0=ΔΣ_x(I-P_x). This parent is positive and retains a gap Δ above its zero-energy manifold. Add a finite sum V of the actual odd-operator products above, with gauge link shifts, and Hermitian conjugates. No switching away of H0 is necessary.

For any finite graph and bounded V with v=||V||<Δ/2, Weyl's variational inequalities give a low spectral band in [-v,v] of exactly the original zero-manifold dimension and a high band starting at Δ-v. Its Feshbach effective Hamiltonian differs from PVP by a self-energy bounded by v²/(Δ-2v) at all energies in [-v,v]. If R is the low-band spectral projector, any ψ∈ran R obeys ||H0ψ||≤2v||ψ||, therefore ||(I-P)R||≤2v/Δ. Equal finite ranks imply the same bound for ||(I-R)P||. The all-time leakage amplitude ||(I-P)e^{-it(H0+V)}P|| is at most 4v/Δ by decomposing the initial vector into R and I-R. A fully constrained Hamiltonian with PVP exactly included also preserves the native manifold at all times, though the explicit projectors increase interaction order.

I tested the less engineered finite-parent equation using the actual two-cell Fock Hilbert spaces of 18 modes, all occupation partitions of the indicated fixed total N, and real CAR signs, retaining all leakage sectors rather than projecting the dynamics. The gauge is Gauss-resolved on this open link, E determined by occupation; each hop changes the link by one unit. The sample sign-selective controls implement a whole logical direction-changing hole hop and a separate neutral→opposite-charge pair creation with nontrivial direction selection. Both ideal projected comparator transfers have probability one at time π/2.

| N / dynamics | full fixed-N dimension | parent penalty Δ | target transition probability | off-native probability |
|---|---:|---:|---:|---:|
| 5 hole hop | 8568 | 10 | .9998558271 | .0001441713 |
| 5 | 8568 | 40 | .9999914281 | .0000085718 |
| 5 | 8568 | 160 | .9999994652 | .0000005348 |
| 6 pair creation | 18564 | 10 | .9996396043 | .0003573763 |
| 6 | 18564 | 40 | .9999781182 | .0000216937 |
| 6 | 18564 | 160 | .9999986346 | .0000013537 |

The physical model does not discard the higher-occupation sectors. These are finite-time results for the targeted states, not a uniform quantum error correction threshold. The norm estimates apply all times on a fixed finite graph; the extensive norm v does not establish a uniform thermodynamic limit.

## 4. Three-dimensional extension and limits

The matrix-unit synthesis is local and can be placed on oriented edges in three dimensions, with the same signed quantum link shift on every edge. For a fixed neutral background and syndrome, choose the whole-payload hopping matrix from a linear combination of the synthesized matrix units that exchanges the entire neutral background label with the charged one and simultaneously applies any 4×4 spinor matrix to the moving direction. This realizes the projected nearest-neighbor Wilson Hamiltonian at momentum k,

    H(k)=Σ_j α_j sin k_j + β[m+r Σ_j(1-cos k_j)],

using link matrices (α_j/(2i)-r β/2) and their adjoints plus onsite β(m+3r). For m near zero and r nonzero, its free small-k cone and lifted corner modes follow by anticommuting Dirac matrices. The same construction can be supplied for either charge sign, with pair terms changing two neutral sites into a hole and interstitial while compensating flux. It does not prove a physically unique Wilson law, equality of couplings, or chiral interacting continuum QED. Pair creation enlarges the sector and cannot be analyzed using the single-particle Bloch dispersion alone.

The main limitation for continuous quantum protection remains that the local charged sectors do not correct another arbitrary physical loss; this cannot be fixed by a gap alone. Outer encoding or retained environmental reservoirs are needed, as shown in the previous exchange_outer work. The stationary parent suppresses leakage; it does not by itself guarantee loss-transparent gates. The physical controls are supplied, not selected by an autonomous exchange principle. A uniform gap and finite common cone in an interacting thermodynamic lattice remain open, as does derivation of the parent and couplings.

## Replay

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python transport.py`. The frozen JSON includes exact modular ranks, the scalar anticommutator certificate, synthesis residuals, and sparse full Fock evolution. The script uses NumPy and SciPy only.
