# Canonical, gauge-covariant finite block mirror filtering: the doublers return in the folded zone

## Question and provenance

The previous causal_exchange_and_quantum_records_20261231/arithmetic.md derives an exact E6-cubic Spin10 onsite quartic gap 9J, odd spectral gap 29J/2 and equal 1/2 Lehmann residues. Strong pinning of all modes relocates the mirror; pinning a chiral half at every site leaves seven regulator modes. Repo searches for "mirror Green function", "Wilson mirror", and "Hubbard-I" identify earlier results in analysis/2026-11-28_native_frame_filtered_mirror_coset_higgs_embedding_E8_twists.md, analysis/2026-11-28_relativistic_fcc_entropy_mirror_link_twists.md, analysis/2026-12-09_toe_geometry_regulator/mirror_dyson_results.json, and analysis/rocky_toe_replays/winding_causal_response_20261231/chiral.md. Those already discuss derivative filtering and the atomic Green zero. The question here is whether one can repair the noncanonical overlapping smearing by using a truly canonical finite-support wavelet, so an exact local interacting quartic still makes sense, while leaving the original seven regulator corners undressed.

Primary literature: [Wen, SO(10) lattice chiral gauge proposal](https://arxiv.org/abs/1305.1045); [Araki et al., symmetric mass generation for domain-wall fermions](https://arxiv.org/abs/2608.29963), whose reported numerical comparator is a lower-dimensional Fidkowski-Kitaev chain, not the present Wilson slab; [Gurarie, single-particle Green functions and interacting topological insulators](https://arxiv.org/abs/1011.2273); [Wagner et al., Mott insulators with boundary zeros](https://arxiv.org/abs/2301.05588). These establish motivation for zeros rather than just poles. Our result is an explicit finite-range wavelet obstruction for this architecture; not a universal SMG impossibility theorem.

## 1. A genuinely canonical spatially extended quartic

Tile the three-dimensional cubic wall with disjoint two-by-two-by-two blocks. Transport the eight mirror orbitals b_x to their block anchor along chosen internal Wilson paths, and define their normalized lowpass L_B = sum_x U(anchor,x)b_x/sqrt(8). With background unitary links the anticommutator of these orbitals is the identity exactly: the blocks are disjoint and each Wilson transporter is unitary. Complete each block by the seven tensor-product Haar signs. This produces eight orthogonal canonical orbital families, each transforming at the common anchor under gauge transformations. For quantum link rotors the angle-coordinate parallel transporters commute with the matter and act unitarily; this is an exact gauge-covariant local definition, though electric energy couples the transformed coordinates.

Apply the actual E6-derived Spin10 pairing quartic of the preceding pass to L_B alone. This is still quartic, now involving finite spatial support (2^3 sites), and the isolated block has the same onsite gap, while the seven highpass orbital families are not pinned. Locality and block orthogonality avoid the CAR and long-range inverse-Gram issues of overlapping smooth filters. Exact primitive one-site translations are broken to period two. For the test below set the gauge field flat and trivial.

In the folded momentum zone [-pi/2,pi/2)^3, the eight physical momenta are p_r=k+pi*r. The normalized lowpass coefficient is f_r=prod_j (1+exp(i p_rj))/2, whose squared modulus w_r=prod_j (1+cos p_rj)/2 satisfies sum_r w_r=1. At k=0 only r=0 survives. Thus none of the original seven unwanted corners is directly pinned! This suggests an apparent solution, but it is false for the following two controlled tests.

## 2. Atom-derived Green pole and exact positivity-preserving comparator

The exact isolated E6 quartic atom's normal propagator is

    G_atom(z) = (1/2)/(z-Delta) + (1/2)/(z+Delta)
              = z/(z^2-Delta^2),   Delta=29J/2.

Its zero is genuine, with the odd spectral gap Delta. The atomic self-energy is Delta^2/z. Embed this as a Hubbard-I comparator, which is not a proof that the full interacting lattice self-energy equals its atom value.

Take the Wilson slab normal block A(p)=M I-S where S is upper shift, M=sum_j(1-cos p_j) (m=-1). Let h=sin(p) dot sigma and H(p)=[[h,A],[A^dagger,-h]], with spin identity in A. At p=0, M=0, so the physical and mirror modes are exactly decoupled on opposite walls. The folded free H=direct sum_r H(p_r). Let B be the isometry inserting the lowpass spinor into b_0 of these slabs with coefficients f_r. The physical comparator is the upper-left block of resolvent of

    H_ext = [[H, Delta B],[Delta B^dagger,0]].

This exact dilation yields positive spectral weights and has Schur self-energy Delta^2 BB^dagger/z. No claim is made that the auxiliary modes are independent physical degrees of freedom; the measured spectral weights refer only to the original Wilson slab. At k=0, the atomic pole removes the mirror pair and the physical pair remains exactly unchanged, residue 1.

## 3. The seven unwanted poles are relocated in momentum and in position

Consider a nonzero reduced-zone corner k_j=0 or pi/2 with t in {1,2,3} active pi/2 components. Every r with nonzero w_r must have r_j=0 for inactive j. In active directions they have equal weight 2^-t, M=t, sin^2 p=t and independent sin signs. All blocks H(p_r) are invertible there, and exact spin inversion gives

    Z(k)=B^dagger H^-1 B
        = -sum_r w_r [ (|sin p_r|^2 I+A_r^dagger A_r)^-1 ]_00
                         sin(p_r) dot sigma.

At each such corner the sign sum vanishes: Z=0. Consequently H_ext has an exact two-dimensional kernel, with vectors (-Delta H^-1 B v,v). These are not dark: their slab residue per spin is Delta^2 Rnorm/(1+Delta^2 Rnorm), where Rnorm I2=B^dagger H^-2 B. This equals Delta^2 R/(1+Delta^2 R), R=[(t I+A^dagger A)^-1]_00>0. Thus putting the zero into one wavelet channel did not eliminate the compensating poles.

The slopes can be certified analytically. Write Q=t I+(M I-S)^dagger(M I-S) and R(M)=(Q^-1)_00, evaluated at M=t. Its derivative there is

    R_M = -e0^T Q^-1 (2t I-S-S^T) Q^-1 e0 < 0.

The strict sign holds for every finite L since t>=1 and the largest eigenvalue of S+S^T is strictly below 2. For the vector coefficients of Z the Jacobian at the corner is exactly diagonal: R-R_M in every active direction, -R in every inactive direction. In the active derivative, the Haar weight derivative contributes +R, and M derivative contributes -R_M; transverse terms average to zero. The energy-dependent Schur inverse is z(I+Delta^2 B^dagger H^-2 B)+Delta^2 Z+O(z^2). Thus the slopes of the two-dimensional Weyl pole are minus those of the Z Jacobian times the positive, spin-scalar normalization. Their chiralities are (-1)^t. The seven unwanted signed charges sum to -1, compensating the preserved physical +1. This argument is exact for all finite L and Delta>0; it does not rule out additional nodes elsewhere.

The exact infinite-penalty projection also leaves these nodes: at nonzero corners H^-1 B is orthogonal to B because Z=0. Its image lies in the kernel of P H P on the orthogonal complement P=I-BB^dagger. At the origin the physical far wall remains orthogonal. The strong-pinning projection is distinct from the finite-pole comparator but agrees at these nodes.

## 4. Numerical verification and physical limits

For L=3,6,10 and all eight reduced-zone corners we diagonalized the entire folded extended matrix and the projected bare slab, checking exact nullity two at each corner (24 configurations). Exact rational finite-L inverse and derivative of Q confirm the Jacobians at all 21 nonzero corners, independently checked with centered finite differences. The physical residue formula also matches the diagonalized eigenvector weights. At J=1, L=10:

| number of active directions | multiplicity | residue per spin | physical slab weight in nearest two layers | chirality |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | +1 |
| 1 | 3 | 0.992363 | 0.978714 | -1 |
| 2 | 3 | 0.975085 | 0.990296 | +1 |
| 3 | 1 | 0.949140 | 0.996422 | -1 |

The wavelet shifts the nodes, not just their spectral visibility. There is also an instructive lower bound for each fixed nonzero corner and every L: Q has norm at most t+(t+1)^2, so R>=1/[t+(t+1)^2]. For Delta=14.5J with J=1 in units of Wilson hopping, even the t=3 corner has residue >=210.25/(210.25+19)>0.917. The poles therefore cannot disappear by simply taking the slab thickness to infinity. The physical spectral zero of the isolated atom does not discriminate successful gapping from this failure.

The remaining route is to derive the actual nonlocal/dynamical self-energy and connected four-point vertex, or a different lattice topology, rather than just embedding the atomic spectral pole, even with an exactly canonical gauge-covariant block. Period-two translation is a supplied geometry. We have not solved the interacting chiral gauge theory, computed its anomaly inflow, established absence of Green-function poles in the actual many-body slab, or derived physical particle masses. Gauge-covariant filtering uses supplied internal paths. The exact block atomic gap does not certify a gap in the complementary Wilson system.

Replay: OPENBLAS_NUM_THREADS=1 python mirror.py > replay.json (NumPy, SciPy, SymPy). Compare floating values with tolerance; rational quantities are exact strings. The physical slab matrices are per flavor and the identical Spin10 flavor multiplet is implicit.
