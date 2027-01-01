# Tetrahedral tree/cotree qubit: precise protection by loss-record erasure

Starting point: [tree_record_collision](../tree_record_collision_20261231/README.md) and the affine three-fermion memory in [Life L1554 onward](../../../papers/life/sections/08zzzz_za_affine_loss_and_shells.tex). Unlike the latter nine-mode four-dimensional memory, the new six-mode two-dimensional code corrects a loss only if the detector retains a **balanced** mode flag. The distinction between measuring a loss mode and blindly discarding it is essential. Established background: [Knill–Laflamme](https://arxiv.org/abs/quant-ph/9604034), [Lyons determinantal probability measures](https://rdlyons.pages.iu.edu/pdf/bases.pdf), [Borland–Dennis three fermions in six modes](https://doi.org/10.1088/0022-3700/5/1/009). No priority claim on general theory.

## 1. Exact tetrahedral duality at arbitrary positive weights

Take ordered edges 01,02,03,12,13,23 and D with columns a_i-a_j from tetrahedral vertices a=(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1). At uniform z, DD^T=16I. Let B= sqrt(Z)D^T, P=B(B^TB)^(-1)B^T and Q=I-P. With the opposite-edge index involution o=(5,4,3,2,1,0), define signed permutation S_{ij}=s_i delta_{j,o_i} with s=(1,-1,1,1,-1,1). Exact integer multiplication gives S^2=I and S D^TD S=16I-D^TD. Thus S exchanges cut and cycle subspaces. Since the orthogonal complement to sqrt(Z) im(D^T) is Z^(-1/2) times the uniform cycle space, for arbitrary z>0,

    S P(z) S = Q(z'_i=1/z_{o_i}).

The weighted tree Slater and complementary cotree Slater are orthogonal, each a normalized exterior product of three orthonormal basis vectors of its rank-three subspace. At general z the tree amplitudes have support on sixteen spanning trees and cotree amplitudes on their complements; S maps the tree state to the cotree state at reciprocal opposite weights, up to a global phase. At uniform weights S is an involutive mode exchange within the same code. A two-body number-conserving parent in the fixed three-particle sector is H=N_P(3-N_P), where N_P=dGamma(P). It has energy 0 on the two logical Slaters, 2 on all eighteen other determinants in the natural basis. This parent and its coefficients are supplied; no claim of microscopic locality beyond a six-mode cell.

## 2. Quantum-erased loss versus unknown coherent particle loss

Define |0_L>=det U (rank-three cut modes), |1_L>=det V (rank-three cycle modes), U^†V=0. For the particle-loss channel with Kraus c_e/sqrt(3) in the physical edge basis, each c_e |0_L> is a two-particle vector in wedge² im P and c_e |1_L> in wedge² im Q; these subspaces are orthogonal. Norms squared for unnormalized c_e are p_e=P_ee and 1-p_e, respectively. Uniform weights give p_e=1/2. Hence for each measured edge mode e, the two outputs have equal norm and are orthogonal: one can apply a known flag dependent isometry to recover the entire qubit exactly. This is not the same as erasing an orbital with an unrestricted environment state; it assumes the environment is measured in the designated loss basis and the classical outcome is available.

In fact if the coherent loss carries away its mode label and no measurement record is supplied, the reduced environment states are P^T/3 and Q^T/3, perfectly distinguishable. Products of annihilators have zero cross-branch matrix elements but different diagonal branch kernels; unflagged Knill–Laflamme fails maximally. The reduced survivor channel loses all offdiagonal logical coherence (the partial trace of the two Slater cross term vanishes). Classical bit survival is exact because the survivor sectors are orthogonal; optimal entanglement fidelity for unknown-mode loss is exactly 1/2. Recording in a balanced basis erases which-logical-branch information in the outgoing particle while preserving its classical loss outcome, permitting deterministic recovery. This is a direct finite-cell illustration that record formation can either preserve or destroy quantum information depending on which observable is measured.

## 3. Geometry-sensitive damage and exact adaptive repair

For general z the physical edge loss acts as a flag-dependent filter. Polar reversal (isometry) gives the optimal deterministic entanglement fidelity

    F_e = sum_e (sqrt(p_e)+sqrt(1-p_e))^2 / 12
        = 1/2 + sum_e sqrt(p_e(1-p_e))/6.

For each flag the two singular values of the filter are fixed; the sum of squared Kraus traces after recovery is bounded by the square of their sum by Cauchy–Schwarz, attained by the polar isometry. No postselection. At z=(1,2,3,4,5,6) it is .980171; at z=(1,1,1,1,1,16) it is .947671.

But **every** weighted geometry admits a perfect balanced detector. Choose orthonormal bases U,V of P,Q and use the six orthonormal loss detector modes W=(U+V,U-V)/sqrt(2). Since W^† P W and W^† Q W have diagonal 1/2, the flagged recovery works exactly at arbitrary positive z. This is an adaptive change of measured loss record, not repair of an unobserved generic environment after the fact. Loss detection needs phase-resolved access to its outgoing single-particle mode and a suitable state-dependent encoding calibration.

## 4. The tree covariance predicts loss damage

From the determinantal tree law, p_e=partial_(log z_e) log T. Its differential is the tree-occupancy covariance F. At uniform weights F diagonals 1/4, incident edge offdiagonal -1/16 and opposite edge offdiagonal zero. Thus for z_e=exp(epsilon u_e),

    1-F_e = epsilon^2 ||F u||² / 6 + O(epsilon³).

Uniform activity scaling is invisible (F 1=0), just as in the tree-state Fisher obstruction. For u=(1,-1,2,-2,3,-3) the coefficient is exactly 11/32=.34375. Direct physical recovery evaluates .343700 at epsilon=.0001. This ties an operational memory degradation to the same weighted-tree response as the geometric construction, but does not identify this nonnegative susceptibility with the indefinite gravitational kinetic energy. Only shape perturbations leak information through a physical edge loss detector.

## 5. Coherent switch retaining the mode-flagged code condition

At z=1, evolve one-body W(t)=exp(-it S)=cos(t)I-i sin(t)S. At t=pi/2, its three-body exterior action exchanges both logical Slaters up to phases, giving logical X up to calibrated diagonal phases. For all intermediate t, P(t)=W P W† has diagonal 1/2: the diagonal of the imaginary commutator of the real symmetric P and S vanishes and S P S=Q. Therefore the single edge-mode flag correctability condition survives continuously on the transported code, not merely at endpoints. Actual verification across 33 points checks all six loss flags and their 2x2 logical Gram matrices. The supplied S pulse couples opposite edges, so strict incident-only locality is not demonstrated. Readout must know which transported code is active and the result is not an error-transparent gate against an arbitrary unknown loss time or unflagged coherent loss, nor a fault-tolerance threshold.

The verifier reconstructs complete signed annihilation operators from 20 three-particle determinants to 15 two-particle determinants, weighted Slaters, exact integer S identities, physical and adaptive detector/recovery conditions in 33 weight cases, and the 33 pulse times. Run treecode.py (NumPy only). 13,332 component checks plus spectral/rank assertions; largest residual below 3e-15. This is a genuine geometry-dependent control of quantum record information under stated measurement assumptions, not a derivation of gravity or a universal photon ontology.
