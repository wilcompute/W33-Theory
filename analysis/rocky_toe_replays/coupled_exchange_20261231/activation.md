# Coupled autonomous triangle revivals: exact interacting cone and no-lock theorem

Baseline: the preceding activation_record_dynamics_20261231 and dynamical activation packet (/activation.md): the original unit-strength activation triangle realizes exact deterministic vacuum-return data entanglement at T=pi. Parallel clock-star and nearest-neighbor birth work in Life v0.93 also tests the distinction between autonomous clocks and physical coupling scales. Here we investigate many interacting triangles, keeping the same physical 18-level cell encoding, additive conserved charge, time-independent Hamiltonian and blank/active bank. No new origin of energy scales or spacetime is claimed.

## 1. All commuting data interactions on two triangles at two-cell order

Let A and B denote triangles, each with three physical encoded cells. The local Hamiltonian is H_X=h sum births + J sum active-blank hops, with J nonzero and no phase penalty. In each individual triangle the even-phase bank has four configurations: vacuum and the three two-active patterns. The elementary equal-phase flip is identity on data; an unequal flip swaps two data labels.

For any operator K independent of the phase bits, [K,H_X]=0 iff K commutes with all three data transpositions on X. Sufficiency follows from these elementary operators. Necessity follows by selecting an off-diagonal matrix element between two distinct two-active phase patterns: exactly one hop contributes, and its nonzero coefficient is J times its data transposition. Independent left/right phase changes isolate the same conditions if [K,H_A+H_B]=0.

Consequently the entire phase-independent cross two-cell interaction commutant can be classified. Write a general cross interaction in any traceless Hermitian single-qutrit operator basis L^a as

    K_cross = sum_(i in A,j in B,a,b) c_ij^(ab) L_i^a L_j^b.

The decomposition is unique if onsite/identity terms are removed (trace-orthogonal tensor support). Invariance under independent permutations of A and B forces each coefficient array c^(ab) to be constant on all nine site pairs. Therefore

    K_cross = sum_(a,b) c^(ab) T_A^a T_B^b,
    T_X^a = sum_(i in X) L_i^a.

This is exactly dimension 8^2=64 over real coefficients, before imposing any charge constraint. In particular, if the cross geometry forbids even one of the nine site pairs, **no** nonzero phase-independent, exactly commuting, cross two-cell interaction exists. The other onsite terms are collective one-triangle fields. The result is for this class, not every phase-conditioned bridge or every possible clock encoding. Collective coupling is not merely one constructive choice: it is precisely the whole exact two-cell cross commutant.

## 2. Exact many-triangle conserving spin chain with synchronous bank returns

Choose exactly two occurrences of qutrit color 2 and one color from {0,1} in each triangle. This invariant six-dimensional data subspace factors as position of the one non-2 color (three dimensions) times its color (a spin-1/2 qubit). Permutations affect the position only; the collective SU2 generators T^a=sum_i sigma_i^a/2, where the single-qutrit Pauli acts as zero on color 2, affect the color only. In the 24-dimensional even-phase subspace (4 phase patterns x 3 positions x 2 colors), the native triangle Hamiltonian acts as a 12-dimensional phase-position operator tensor identity on color. This is an exact physical isometry, not approximate projection.

Using the collective cross couplings derived above, take the static Hamiltonian

    H_total = sum_X H_X + K sum_X (T_X^x T_(X+1)^x+T_X^y T_(X+1)^y+d T_X^z T_(X+1)^z).

Here K,d are supplied real parameters. Each bond is the sum of nine ordinary cross-cell two-data operators, preserving total physical charge because the X,Y combination transfers a color-1 excitation oppositely at its endpoints and Z is diagonal. The previous physical cell spectrum is c+2 for either phase; the local position/color code has total data number 4+c (plus 6 cell offsets). Direct integer-matrix commutators verify charge conservation, including physical encoded pair operators in the dimension-18 cell. It is important that a bare single X would not conserve this charge; it is not used.

The independent triangle phase-position operators commute with the exact color XXZ chain. With common R=sqrt(J²+3h²) and T=2pi/R, every isolated bank returns its phase to blank for any data input as already proved. Independent commuting color evolution does not modify this condition; for any number of triangles and arbitrary possibly entangled color input the joint propagator factors exactly at all times. If we initialize position symmetrically, every bank stays in the simple 2-dimensional symmetric phase Krylov block and the triangle revival contributes a scalar exp(-iJT) only. Otherwise the standard position sector has the preceding distinct phase and is also returned to blank. The color chain can continuously interact during all autonomous local exchanges, without a timed sequence of activation gates.

For d=0, supplied XY interactions produce the exact Jordan-Wigner fermion hopping K/2. At half filling the dispersion e(q)=K cos q has two linear left/right Fermi branches at ±pi/2 with common speed |K| in unit spacing/time units. For d=1 and K>0, the interaction is genuinely Heisenberg antiferromagnetic (Jordan-Wigner density-density term). The standard exact Bethe spin-wave lower threshold is e(q)=(pi K/2)|sin q| (des Cloizeaux and Pearson 1962), giving an emergent interacting linear cone at q=0,pi in the thermodynamic chain. This literature result is not a newly derived 3+1-dimensional relativistic field theory; the project-specific result is its exact embedding, compatible with all finite autonomous bank cycles and additive charge. We separately verify finite-chain antiferromagnet ground and first excitation spectra at sizes 2 through 10. In the ferromagnetic same-magnitude exchange K<0, the polarized one-magnon energy is |K|(1-cos q), quadratic. Thus the geometry+clock revival alone does not force a dynamical exponent.

Most importantly, two independent such propagating sectors with exactly the same native triangle clock can have arbitrary positive ratio |K1|/|K2| of their XY Fermi cone speeds, or the corresponding antiferromagnetic velocities. Exact global clock synchronization does not fix a common physical cone across matter types. Equal couplings or a shared physical symmetry could impose a common cone in a particular model, but the phase revival condition alone cannot. This reinforces the existing record-based common-cone no-go without relying solely on classical propagators.

## 3. Clock uniformity is not self-locking

With different nonzero h_X,J_X and R_X=sqrt(J_X²+3h_X²), an individual bank returns all phase data precisely when R_X t is an integer multiple of 2pi: the standard-sector vacuum amplitude (J_X²+3h_X² cos(R_X t))/R_X² can have unit magnitude only when cos=1, since both numerator coefficients are strictly positive. Hence a set of commuting collective bridges cannot lock irrationally related R_X into a common nonzero exact revival. This is unchanged by arbitrarily strong K. On all-symmetric marker positions the individual phase survival probabilities are 1-(3h_X²/R_X²)sin²(R_X t), independent of the color chain. Their product gives the exact joint blank-return probability even for arbitrary entangled color input. Small fixed detuning therefore accumulates with cluster count, rather than being repaired by interactions in this commutant.

## 4. One native activation bridge: exact no-revival for any positive time

Do the original local birth and hop rules themselves synchronize triangles? Consider two unit-strength identical triangles joined by one bridge of equal strength lambda for both births and hops, no activation penalty. For data all equal, every edge operator reduces to weighted X_phase(i)X_phase(j), and all commute. At the isolated common revival T=pi, the six triangle edges act as scalar -I each; the bridge alone gives all-blank survival cos²(pi lambda). More generally the bridge is the only edge flipping the parity of the left triangle, so even if internal phases interfere, a full all-blank revival for this data input requires sin(lambda t)=0.

In the particularly important completely homogeneous case lambda=1, this restricts any exact data-independent revival to t=m pi. It is **not sufficient**, and one can rule out every positive exact global revival rigorously. Use the single-marker data sector with 6 possible marker positions and all 32 even phase patterns, giving a real symmetric integer adjacency H of size 192. Each row sums to 7, so ||H||≤7. Let P be blank phase projection, dimension 6. Directly P H P=0 and P H² P=7P (every edge birth distinct and identity on data).

Exact integer characteristic polynomial p has the integer roots and multiplicities

    -3:11, -1:11, +1:7, +3:7, +5:1, +7:1.

These are all possible rational roots because eigenvalues of an integer matrix are algebraic integers and bounded by 7. Remove these factors to obtain monic integer polynomial p0 of degree 154. For each integer d=1,...,14, the exact gcd certificate over the prime field F_65537 gives

    gcd(p(x),p0(x+d))=1.

Since both polynomials are monic, this proves the gcd is one over the rationals as well. A rational difference of two eigenvalues must be an integer (an algebraic integer); thus no noninteger eigenvalue has a distinct eigenvalue separated from it by an integer. At t=m pi every noninteger spectral projector has an isolated eigenphase. If the time propagator preserves blank subspace for all data, unitarity implies it commutes with P, hence P commutes with all these isolated spectral projectors. No eigenvector belongs wholly to blank: H maps blank injectively into active (P H² P=7P, P H P=0). Therefore blank could have support only on integer eigenvalues under the assumed revival. But the exact matrix product

    product_(r in {-3,-1,1,3,5,7}) (H-r I) P

has largest absolute entry 786, not zero. This contradicts integer-spectrum support. Thus two triangles joined by one homogeneous native activation bridge admit **no positive exact universal blank-bank revival**. Approximate recurrence in finite dimensions remains possible. The proof is restricted to this explicit all-unit bridge graph and does not rule out other interaction architectures or special data subsets. At t=pi the marker-at-connector return probability is only 0.227564, and marker-at-outer-vertex probability 0.461284, despite perfect return in the identical-data sector. This is a concrete interference-induced failure, not just frequency mismatch.

## 5. Verification, literature and interpretation

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python activation.py with NumPy, SciPy, SymPy. Tests: 28 exact commutation/code identities; full data operator physical charge commutators on 18-level cell pairs; 512 sparse bridge coefficient masks; 3 exact full coupled phase-spin reduced-space revivals at different local coupling settings (maximum numerical residual 1.39e-15); six direct-bridge strengths, exact integer 192-dimensional spectral-shift gcd and vacuum-support certificate; heterogeneous clock survival; free chain through 128 sites and finite interacting Heisenberg spectra through 10 sites, ferromagnetic dispersion through 64. Exact proofs do not depend on numerical diagonalizations. Primary literature: des Cloizeaux and Pearson, Spin-Wave Spectrum of the Antiferromagnetic Linear Chain, Phys. Rev. 128 2131 (1962), https://doi.org/10.1103/PhysRev.128.2131; Haldane, Demonstration of the Luttinger-liquid character of Bethe-ansatz-soluble models of 1-D quantum fluids, Phys. Lett. A 81 153-155 (1981). The exact chain spectra are established prior physics; our constructive contribution is the commuting autonomous-bank embedding, interaction classification and no-revival result for the native bridge.

The message is mixed but sharp: consistent interacting dynamics with locally autonomous repeated histories and a 1+1-dimensional interacting gapless linear cone are mathematically compatible. Yet exact synchronization is neither selected by commuting interactions nor generically preserved by the native hop itself. The nine-edge collective coupling resource, common bank frequencies, prepared code and Hamiltonian durations are supplied. No experimentally selected TOE, autonomous synchronization mechanism, 3D Lorentz cone, or circuit-level protection follows.
