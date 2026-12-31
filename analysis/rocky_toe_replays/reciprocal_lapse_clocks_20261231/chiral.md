# Topological mirror versus gapless Wilson bulk: a uniform strong-coupling relocation test

The preceding packet proved stability of the physical Wen layer against weak pair hopping and tunneling to **gapped local dimers**. The real target has a gapless Wilson wall. This pass couples the actual full Wilson hopping to the physical topological layer, without replacing the bath by a gapped dimer or a quadratic auxiliary. The resulting volume-uniform pressure theorem is a new obstruction to using strong topological mirror freezing to obtain the desired chiral continuum, and a microscopic local effective-coupling calculation identifies what the strong constraint limit misses.

## 1. The coupled Hamiltonian and a uniform operator estimate

Take the full four-spatial-dimensional Wilson slab in the earlier Native mirror packets, with three periodic tangent directions, thickness L>=2, V tangent cells, and five charged spinful complex flavors q=(-9,-5,-1,7,8). Only the B_last chirality is given the physical ten-mode onsite pure-quartic atom H_Q, with ground energy -2, neutral even spin-singlet doublet P, and exact gap d0=3-sqrt(3). On every tangent xy plane include the engineered projected Wen term -K sum F_square, with the previous physical Pauli projections, K>0. The stacked planes are translation invariant but anisotropic. Let H_rest be the free Wilson slab with B_last removed and H_link include *all* original Wilson hopping involving B_last, including tangential kinetic terms. Write

 H = H_rest(mu) + g sum H_Q - mu sum Q_mirror - K sum F_square + H_link.

The chemical potential mu couples to total charge, including the actual free bath. No dynamical gauge projection or external magnetic flux is supplied here. Every individual hopping term H_S touching one or two mirror cells obeys P_S H_S P_S=0 by the fixed parity of P and the off-diagonal one-fermion hopping stencil, even in an arbitrary exterior state. The onsite atom inequality is g(H_Q+2)-mu Q>=G(I-P) with G=g d0-30|mu|. Projected F terms commute with all P's; no commutation between H_link and F is assumed. Using the local Cauchy estimate from the prior sextic strong-coupling packet

 H_S >= -epsilon_S I -(J_S^2/epsilon_S+J_S) sum_(x in S)(I-P_x),

where J_S bounds its operator norm, the full Wilson stencil has sum J_S<=75V and maximum incident weight 90. Choose epsilon_S=J_S/(G/180-1) for G>=360. This gives the full **operator** lower bound

 H+2gV >= H_rest(mu) - K sum F_square - 27000 V/G + (G/2) sum_x (I-P_x).

The constants do not depend on tangent volume or slab thickness. This differs from a global-norm perturbative Schur estimate, whose small parameter shrinks with volume.

## 2. A topological-hole trace inequality

It is not legitimate to replace the projected layer by a unique product vacuum. Each atom flag sector specifies a set D of holes (cells outside P). In that sector all plaquette terms touching D vanish; surviving terms act on the doublets at other cells. On each hole the available dimension is 1022, compared with 2 for a true doublet. Introduce a fictitious maximally mixed two-dimensional spin on each hole, to compare the resulting diluted Wen Hamiltonian to the full logical spin Wen Hamiltonian W=-K sum F. Every missing plaquette has a traceless Pauli factor on at least one maximally mixed hole. Its expectation is zero in the extended product of hole maximally mixed states and diluted-model Gibbs state, regardless of correlations of the other spins. The Gibbs variational principle therefore gives

 2^|D| Z_diluted(D) <= Z_W.

This holds without a low-temperature or topological sector assumption, for any subset of missing plaquettes of this form. Thus the partition function entering the full operator lower bound is bounded by

 sum_D 1022^|D| exp[-G |D|/(2T)] Z_diluted(D)
 <= Z_W [1+511 exp(-G/(2T))]^V.

The crucial distinction is that the *whole* surviving topological spectrum remains in Z_W, rather than replacing the topological layer by a scalar. Numerical verification uses the exact binary stabilizer relations for the Wen tori: Z_W=2^N cosh(beta K)^m times the sum over identity relations of tanh(beta K)^weight. All 512, 4096, and 65536 hole configurations on 3×3, 3×4 and 4×4 tori are checked at four temperatures (280576 instances). At beta K=5 on 4×4 the maximum nonempty extended-hole partition ratio is 8.2491063e-9.

## 3. Full coupled pressure theorem and its charged infrared consequence

Define p_g=T log Tr exp(-H/T)/V-2g (subtract the positive pressure offset from onsite energy -2g). Define p_W as the pressure density of the honest stacked spin Wen layers and p_rest as the free truncated Wilson pressure. By monotonicity of eigenvalues and the operator lower bound, followed by the hole trace inequality,

 0 <= p_g - p_rest - p_W
   <= 27000/G + T log(1+511 exp[-G/(2T)]).

The lower inequality is independently justified by the Gibbs variational principle on the exact free bath Gibbs state tensor the full logical Wen Gibbs state, with every physical atom in P. The expectation of H_link vanishes, H_Q=-2 on P, and the topological Gibbs state is unchanged. No factorization of the actual interacting ground, suppression of gapless bath states, or stability theorem for a gapless bath was assumed.

The limiting free bath has rectangular normal hopping T(k) from L A layers to L-1 B layers, with rows A_(j+1)-M(k) A_j. Its exact unpaired branch has spin Hamiltonian sum sigma_i sin k_i and normalized normal wavefunction proportional to M(k)^j, M=sum(1-cos k_i). All eight Brillouin corners are nodes. The other bands have uniform excitation gap >=1 by

 sum sin² k_i + (1-M)^2 = 1+2 sum_(i<j)(1-cos k_i)(1-cos k_j).

At r>=1 corner pi-components the relocation to A_last has weight (1-(2r)^-2)/(1-(2r)^-2L), while chirality (-1)^r. At L=32 the triple-corner right weight approaches 35/36; the eight chiralities sum to zero for each charged flavor. The topology of the Wen layer cannot change this limiting one-particle branch. This is a free strong-constraint limit statement, not a proof of spectral poles in the full finite-g interacting model.

To quantify the *actual conserved-charge* response, finite difference chi_fd=[p(T,mu)+p(T,-mu)-2p(T,0)]/mu² removes p_W exactly, since neutral Wen doublets have no chemical-potential dependence. The error is bounded by twice the maximal pressure bound divided by mu². In the tangent thermodynamic limit with fixed slab thickness, mu=eta T, eta fixed, and joint g T^4 -> infinity, the bound forces

 chi_fd/T² -> 8 [sum q_f²/6 + eta² sum q_f^4/(12 pi²)].

This uses the massless Weyl Fermi integral and exponential suppression of massive bands. Sum q= sum q³=0 but sum q²=220, sum q⁴=13684. At eta=.05 the limit is 295.64413179493624, not the single-cone value 36.95551647436703. Thus even adding exact topological degeneracy and a strong local neutral Kramers projection to the actual gapless Wilson wall does not remove the charged compensated species in this controlled limit. Charge anomaly cancellation of the target multiplet does not imply the desired number of charged species. The estimates leave fixed-g low-temperature behavior and nonperturbative intermediate-coupling phases open.

## 4. A nontrivial local logical-bath coupling rather than a scalar self-energy

What is absent from the limit above? Consider a single elementary hopping c†a+a†c to an exterior spin mode with zero bare energy; all surrounding Wen stabilizers initially +1. One atomic fermion transfer disables the four plaquettes touching its site. Let A=R_+† diag[(g e_+ +4K)^-1] R_+ and B=R_-† diag[(g e_- +4K)^-1] R_-, where R_± are the full local charged-atom transition matrices from the neutral doublet and e_± the exact excitation energies. For hopping amplitude h, the second-order operator before reprojecting the surrounding topological spin configuration is

 -h² [A n_a + B(1-n_a)]
 = -h² (A+B)/2 + h² (B-A)(n_a-1/2).

Canonical antiunitary PH exchanges A and B, so A+B is scalar on the Kramers doublet, and B-A traceless. Spin SU(2) makes the result identical for both spin channels; offdiagonal spin amplitudes vanish between singlets. Different flavor cross terms cannot return to neutral Q since the five charges are pairwise distinct. **The traceless B-A need not vanish.** At g=10,K=1 the largest coefficient is for q=-1, with norm .00105858151527 and Pauli coordinates (.000946788935,0,.000473482352) in the computed orthonormal basis. All five charges give nonzero couplings in all 9 tested g,K combinations. Ordinary local Green cancellation after averaging over the doublet therefore hides a dynamical logical density coupling. When further compressed to the Wen ground band a single-site traceless logical Pauli vanishes exactly, but it can excite topological syndromes if the spin sector is retained. This suggests a concrete interaction-mediated route to investigate at intermediate coupling: neutral topological virtual excitations exchange with a gapless charged bath, rather than a static scalar mirror self energy.

This formula is the static zero-energy exterior-mode comparator with four fixed initial plaquette eigenvalues, not an exact finite-g effective Hamiltonian for the full dispersing Wilson bath. Bath kinetic propagation enters resolvents in that problem, and additional processes from mirror tangential hopping exist. It supplies actual local microscopic matrix elements and a controlled strong-constraint building block; it does not assert that the induced interactions gap the seven relocated cones or preserve topological order against a gapless bath.

## 5. Verification and references

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Standalone CAR ten-mode atom, 45 SW channels at nine g,K combinations, explicit neutrality/PH trace cancellations, charge-resolved exact local eigenframes, 280576 hole partition calculations, 32 Wilson corner localization checks. All assertions pass. The previous stable gapped Wen-dimer packet and full sextic-wall pressure bound are extended here to a gapless Wilson bulk plus a physical topological mirror rather than reasserted. Primary references: Wen plaquette https://doi.org/10.1103/PhysRevLett.90.016803; local gap stability scope https://arxiv.org/abs/1109.1588; Wilson strong-coupling context https://doi.org/10.1103/PhysRevD.61.114511; interacting SMG constraints https://arxiv.org/abs/2505.20436, https://arxiv.org/abs/2603.15985; recent domain-wall SMG Majorana-chain numerical work https://arxiv.org/abs/2608.29963 (different dimension and model). A reciprocal dynamical gauge theory, intermediate-coupling anomaly transfer, robust topological order in contact with a gapless bath, and complete chiral continuum remain unresolved.
