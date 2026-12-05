# Dynamical Spin(10) boundary spectrum and a shifted-zero counterexample

The [previous transverse test](https://github.com/wilcompute/W33-Theory/blob/970a3ea116fd0b1715fe4c8258bdb5e00d99fbb0/analysis/rocky_toe_replays/lapse_flux_and_reversible_exchange/mirror/README.md) used an atomic frozen self-energy in a Gaussian Wilson slab and found seven unwanted Weyl cones near the opposite Brillouin corners. This time a genuine finite-range interacting model gives the momentum-dependent Lehmann spectrum **exactly**. A separate insertion test shows that even moving the Green zero away from zero energy can fail to remove the unwanted boundary spectrum.

## Exact many-body model of a dynamical boundary layer

Let an onsite atom be the Spin(10) and spin-rotation invariant singlet projector model already constructed in the repository. Shift its ground energy to zero; nonzero onsite gap is D=9M/17, and the entire odd parity subspace has energy M. From the singlet |G>, the normalized odd states
    |+,a> = sqrt(2)c_a†|G>,    |-,a> = sqrt(2)c_a|G>
form two orthonormal 32-dimensional spaces. Their orthogonality follows from the exact occupancy covariance I/2 and zero anomalous covariance (number modulo four). The two families transform in conjugate Spin(10) representations, tensored with spin doublets or their conjugates.

Write X^{±,a}_x=|±,a>_x <G| for the parity-odd Hubbard transition on site x. Add onsite energies ±3η to the corresponding odd multiplets, and supply real nearest-neighbor hopping of those excitations, with Hamiltonian t_± times the contracted sum of X_x^{±,a}(X_y^{±,a})† and its conjugate on each unordered bond. Choose t_±=∓η/2. Fermionic order is fixed by the indicated product of graded odd operators; it gives ordinary real hopping in the one-excitation sector. Both terms preserve internal Spin(10), spin rotation, parity and the number-mod-four symmetry, and do not turn the atom into a canonical quadratic Hamiltonian. They distinguish particle addition and removal without selecting a direction in Spin(10). This is a supplied higher-body transition law, not canonical bilinear hopping.

The product singlet is exact. In the one-excitation sector the two dispersions are E_±(k)=M±δ(k), δ(k)=η∑(1−cos k_i). The sum over modes in a bond is a partial isometry between the subspaces (local singlet, one specified odd excitation) and its swap. Hence each hopping term is bounded below by minus its magnitude times the sum of the appropriate excitation projectors. Onsite reference energies and the bounded cubic degree give a uniform many-body gap lower bound min(D,M−6|η|), positive for 6|η|<M. Higher-excitation sectors cannot cause an undetected vanishing gap under this bound. At M=5, η=.01 the lower bound is 45/17≈2.6471. The bound applies to the layer alone and uses no Gaussian approximation.

The physical single-particle Green function has exactly two poles with equal residue 1/2:
    G(z,k) = 1/[2(z−E_+(k))] + 1/[2(z+E_-(−k))]
           = (z−δ(k))/[(z−δ(k))²−M²].
The states created initially by c or c† lie entirely in the closed one-excitation sector, which is why this Lehmann computation is exact despite genuine interactions. A dispersion common to E_+ and E_- would instead leave the zero exactly at z=0 for all k. Symmetry of the two excitation channels, not internal Spin(10) by itself, pins that on-shell zero. Here it is still at z=0 at Γ but is at .02, .04, or .06 at the seven other corners. For perspective on why tracking both poles and zeros matters, see [Gurarie](https://doi.org/10.1103/PhysRevB.83.085426). No invariant from that paper is assumed for this three-momentum construction.

## Controlled insertion into the previous Wilson diagnostic

Do not identify an isolated interacting boundary propagator inserted by hand with the exact propagator of a coupled interacting chiral slab. In this additional **Gaussian** control the above scalar propagator is represented by adding δ(k) to both A1 and its auxiliary C and hybridizing them with M. Eliminating C produces the rational self-energy δ(k)+M²/[z−δ(k)], and restoring the old physical rails tests if displacing its pole solves the issue. All internal flavor components use the same insertion.

At any nonzero Wilson corner δ>0, s=0, where s=+u|sin k| is the positive physical helicity energy; the physical A–B hopping matrix T is invertible for finite thickness since diagonal R(k)>0. Hence no eigenvalue is precisely zero at that corner. But at nearby k and s>0, the zero-energy B and C equations can be eliminated exactly, leaving
    [K − s(M²/δ−δ)|A1><A1|] A = 0,  K=s²I+TT†.
Thus a true pole at E=0 is equivalent to
    s(M²/δ−δ) (K^−1)_11 = 1.
The other helicity cannot solve it when 0<δ<M, since K is positive and the sign of the rank-one term reverses.

For k=k_corner+η r v, |v|=1, the left hand side at small positive η extends smoothly in (η,r,v) for r>0, with leading term u r M²(K_corner^−1)_11/f_corner where f=δ/η. It is linear, with nonzero radial derivative and root at positive r independent of v. The implicit-function theorem at that root, uniformly over the compact sphere, gives a smooth local Fermi pocket around each of the seven corners for sufficiently small η>0. This proof is finite slab depth, with fixed parameters R,J,M,u; no correlated infinite-thickness limit is needed. The original zero-energy point has not become a gap; it has become an off-center surface of physical poles.

For N=32, R=.25+.5∑(1−cos k_i), J=1,M=5,u=.2,η=.01, the replay finds exact-equation roots on five rays for each corner (35 rays), with positive radial slope and explicit normalized zero eigenvectors. The sampled radii are about .00225, .0325, and .1146 for corners with one, two, and three π coordinates. At these roots the physical near-wall B1 residues exceed .352; no auxiliary-only artifact or far-wall relabelling accounts for them. This numerical ray sample does not certify full surfaces at that particular eta, while the small-eta analytic argument guarantees the local surfaces asymptotically. No claim about the full spectrum near Γ is needed for the falsification.

**Decision rule:** an onsite zero or the disappearance of poles at high-symmetry momenta is not a mirror-removal criterion. Require a layer-resolved, momentum-resolved gap or mobility test over a full neighborhood and the rest of the Brillouin zone, for a dynamical coupling. The exact interacting layer is a benchmark, and the insertion is a negative control, not a physical chiral gauge theory or a solution to the mirror problem.

Replay: `OPENBLAS_NUM_THREADS=1 python replay.py` (NumPy/SciPy).
