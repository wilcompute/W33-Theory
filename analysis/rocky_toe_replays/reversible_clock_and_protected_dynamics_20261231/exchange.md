# Force-compiled protected affine excitations: propagation, a Dirac limit and interacting matter

## Context and scope

The Jan01j research packet established an exact density-contact comparator between affine fermionic memories, generated either directly by positive two-body density interactions or by closed harmonic force cycles with linear local density coupling. Independently site-tagged, charge-retaining transfer errors commute with every such force. For q=5 the direction comparator is entangling and non-Clifford. Here we combine this interaction with genuinely error-transparent local controls, derive a propagating excitation architecture, its exact one-particle dispersion and interacting benchmark. We deliberately distinguish the resulting logical transport of information from transport of microscopic electrical charge.

The stationary affine syndrome-lift construction for q=3 is in the repo's Jan01d matter.py; here we generalize to arbitrary prime q>=3 and verify q=3,5 using the actual full CAR bases. The previous Jan01i exchange_syndrome result rules out a low-body continuation for the earlier different partial-SWAP pulse; we avoid it rather than contradict it. Error-transparent gate precedent is [Vy, Wang and Jacobs](https://arxiv.org/abs/1210.8007). Discrete Dirac walks have established precedent in [Bialynicki-Birula](https://arxiv.org/abs/hep-th/9304070), [Arrighi et al.](https://arxiv.org/abs/1307.3524), and [Mallick and Chandrashekar](https://arxiv.org/abs/1509.08851). Interacting quantum-walk bound states are studied by [Ahlbrecht et al.](https://arxiv.org/abs/1105.1051). Our construction is an explicit protected affine implementation and interacting comparator, not a claim to invent these continuum theories.

## 1. Exact general local error-transparent control and body-order constraint

Take q selected direction states of AG(2,q), each a signed uniform sum of q distinct line determinants with q particles in q² physical modes. Let C be the q-dimensional code isometry. Removing one point from a line leaves a uniquely identifying (q−1)-point subset. Thus the loss isometries E_i=sqrt(q)c_i C have mutually orthogonal ranges, E_i†E_j=delta_ij I.

For an arbitrary logical Hermitian matrix h define H_(q−1)=Σ_i E_i h E_i† on the (q−1)-particle space. Every such operator can be represented by a normal-ordered (q−1)-body operator on Fock space. Its canonical lift to q particles obeys

    H_lift C = Σ_i c_i† H_(q−1) c_i C = q C h.

The first equality follows from the normal-ordered body formula: summing over the removed spectator on the k+1 particle sector counts each k-body matrix element once, with k=q−1. On the (q−1)-particle sector the same lifted operator is H_(q−1) itself. Multiplying the whole operator by 1/q therefore gives h on the parent but h/q on the daughter. Repair both with the same physical number-dependent coefficient

    H_ET = [q − (q−1)(N−q+1)] H_lift/q.

It acts as h on C and as h on all single-loss images, with no leakage and with the loss flavor syndrome unchanged. It has body order at most q. N counts only active fermions; the local total charge including the retained reservoir remains q. Since H_ET preserves active count, it preserves local total charge exactly. A positive h gives positive H_ET throughout the reachable active-count sectors N<=q. An arbitrary logical local unitary can be implemented by a Hermitian logarithm, shifted by a global scalar to make h positive if desired.

This q-body local control is supplied, not derived from the linear density oscillator. A genuine support obstruction explains why the local non-diagonal part cannot be trivially reduced to only two-body terms at q=5: determinants from two distinct affine directions meet in exactly one occupied point. Every at-most-(q−2)-body operator therefore has no direct off-diagonal logical matrix element between distinct directions (at least q−1 replacements are required). If a local control is to continuously preserve the code and directly mix directions, its body order must be at least q−1. We have a constructive ET upper bound q, not a proof that q is minimal.

Our verifier reconstructs the full q=3 and q=5 parent/daughter determinant spaces: 84/36 and 53,130/12,650 respectively. It checks 252/265,650 actual CAR annihilation entries, 27/125 orthogonal normalized loss syndromes, and exact zero parent and daughter lift errors on a nontrivial complex integer Hermitian logical matrix. The identities above hold for all h; the matrix is a concrete replay rather than an exhaustive enumeration of h.

## 2. Force-generated shifted contact synthesizes arbitrary spatial hopping

Number the selected directions by slopes d in F_q, with affine lines represented by y=d x+b. Between neighboring blocks A,B define the shifted same-flavor density contact

    Q_r = Σ_p N_(A,p) N_(B,M_{−r} p),   M_s(x,y)=(x,y+s x).

(Equivalently reverse the shear direction by relabeling p on one endpoint.) It has the same 0/q vs 1 intersection spectrum as Jan01j, but its logical equality condition is d_A−d_B=r. The force oscillator realization uses the same shifted pair of densities, so at a complete harmonic cycle it gives the logical root phase

    C_r |a,b> = ω^[a−b−r != 0] |a,b>,   ω=exp(2pi i/q).

The sign convention can be exchanged by r→−r; all q shifts are provided. All these density contacts commute with every independently site-tagged charge-retaining transfer. In particular no physical permutation of the present memory is necessary to change the shift: choose the shifted physical neighbor-flavor couplings.

Weighted products with nonnegative integer residues w_r=−r² mod q yield phase exponent Σ_r w_r−w_(a−b), equal to (a−b)² up to a global phase. Remove the two local quadratic phases and raise to the inverse of −2 modulo q to obtain CZ=ω^(ab). The local Fourier from section 1 then yields controlled addition SUM. All positive weights can be implemented by repeated closed force cycles. This is a finite constructive exact gate synthesis, not an assumption of arbitrary entangling control.

For arbitrary real phase φ, the affine Radon identity

    δ_(a=x,b=y) = [Σ_r δ_(a+r b=x+r y)+δ_(b=y)−1]/q

gives a rank-one two-register controlled phase as product of one-register phases conjugated by controlled additions. At the target both coordinates match, all q+1 terms on the right contribute. Away from target exactly one contributes; the result follows. This establishes arbitrary conditional phases exactly with q+1 diagonal factors and finite SUM-controlled changes of basis.

Let X_01 act as |0><1|+|1><0| on one register, zero elsewhere. A local basis rotation diagonalizes this operator. The two conditional projectors onto (a,b)=(0,1),(1,1), used with opposite phases, then implement exp(-iθ X_01⊗P_1). Conjugating by SUM_A→B maps the pair |10>,|01> onto |11>,|01>; reversing SUM gives the exact hopping pulse

    R(θ)=exp[-iθ (|10><01|+|01><10|)].

All other two-register basis states remain unchanged. The subspace in which every register has labels 0 or1 is preserved at the macro endpoint. Thus these pulses propagate hard-core logical excitations without requiring a genuine fermion to physically leave its memory block. The verifier derives CZ and SUM matrices, all q² conditional projectors, and three arbitrary hopping-angle matrices for q=3,5, with maximum residual 1.12e−15.

The compilation can be more expensive than a primitive hopping pulse; its advantage here is exact compatibility with the supplied protected force interaction and local ET controls.

## 3. Unknown-time charge-retaining protection across the full spatial macro

During every contact or force cycle the transfer F_(site,flavor)=r†c commutes with the Hamiltonian because only total active-plus-reservoir occupation appears. During a local non-diagonal control H_ET, the same transfer intertwines parent and daughter logical evolution on the relevant moving states. This follows from H_ET c_i C=c_i C h and H_ET C=C h, while the occupied reservoir flavor is inert. The local code and its daughter syndrome both remain invariant, so on the latter the reservoir precisely supplies the missing occupied point during the next contact. During an individual contact cycle the state may leave the stationary code, but full-period propagation returns it to the correct syndrome or code at the boundary.

Consequently a transfer at an arbitrary time within any elementary segment is equivalent, on its allowed code input, to moving that loss to the end of the segment. Inductively, every macro composed of complete contact cycles and these local controls has the same property. For at most one loss in each original affine block, arbitrary timing and simultaneous independent losses in different blocks do not require intermediate recovery. The product final decoder handles the losses even if logical blocks are entangled. The physical reservoir can retain a distinct site/flavor tag, and total local charge is unchanged throughout. The continuum/excitation calculations below are carried out at these logical macro boundaries.

The proof does not establish protection against two losses in one base block during local non-diagonal controls; an invalid logical block could contaminate other blocks through later couplings. The stronger recursive loss guarantees of Jan01j apply directly to its transversal equality gate, not automatically to every gate synthesized here. The retained reservoir must continue contributing to the contact force; true escaped charge, decoder faults and arbitrary environment phase noise are not repaired by this argument.

There is also a physically important limitation: every operation in this construction preserves total microscopic charge q at every memory node, including local reservoir occupation. The propagating label-1 excitation therefore carries **zero excess Gauss charge** in this model. It is an actual propagating protected information mode but not a derivation of a mobile charged elementary particle. To obtain a charged mode one must add a reciprocal inter-node charge transfer or an emergent gauge charge different from this fixed microscopic charge constraint.

## 4. Two-layer wave propagation and exact mass/velocity scales

Put two logical blocks A_j,B_j in each 1D unit cell. One macro applies R(theta1) on all intra-cell bonds, then R(theta2) on all inter-cell B_j,A_(j+1) bonds. In the one-excitation sector the Bloch update is

    U(k)=exp[-i theta2 (cos k sigma_x+sin k sigma_y)] exp[-i theta1 sigma_x].

Consequently its two eigenphases ±epsilon obey exactly

    cos epsilon(k)=cos theta1 cos theta2−sin theta1 sin theta2 cos k.

For positive angles less than pi/2 and theta1+theta2<pi the gap at k=pi is m=|theta1−theta2|, with no additional pi-quasienergy node. The low-momentum dispersion has epsilon²=m²+v² (k−pi)²+O((k−pi)^4), where v²=m sin(theta1) sin(theta2)/sin(m), continued at zero mass. This is a derived dimensionless quasienergy gap, not a measured physical mass.

The exact maximal group velocity at finite angles is min(sin(theta1),sin(theta2)). To see this, order the angles a<=b, put x=cos k, and use

    1−(cos a cos b−sin a sin b x)^2−sin²b (1−x²)
      = (sin a cos b+cos a sin b x)^2 >=0.

Equality occurs at x=−sin a cos b/(cos a sin b) (or its limiting value in the equal-angle massless case). This is below the strict causal one-cell-per-macro circuit bound. Causal speed in physical units still depends on supplied cell size and macro duration.

For a controlled continuum refinement choose delta t as the small parameter, theta1,2=theta±M delta t/2 and k=pi+p delta t, with lattice cell size delta t in selected units. Then the update tends to exp(-i delta t H_D) with

    H_D = M sigma_x+p(sin²theta sigma_z−sin theta cos theta sigma_y).

The mass and momentum parts anticommute, and the momentum part squares to sin²theta I. Thus E²=M²+sin²theta p². This is the actual two-component Dirac generator, not only a matching dispersion. The finite-step momentum-sector energy errors are O(delta t²) in the numerical refinement (fixed theta=.6, M=.35), decreasing from .00255349 to 9.9644e−6 at refinements 8 to128. The strict local macro propagation and the similarity of this spectrum to a relativistic field do not derive Lorentz invariance in 3D, chirality, observed particle masses or a physical universal speed. The gate angles are supplied controls; taking the mathematical continuum limit requires physically rescaling the macro duration and does not certify constant-cost microscopic refinement.

## 5. Reciprocal interaction from the same contact; two-particle propagation

Restrict a logical register to empty/occupied labels 0,1. The direct comparator exponent becomes

    [a!=b]=a+b−2ab.

Removing the two local one-body phases leaves ω^(-2 n_A n_B), a reciprocal excitation-density phase derived from the same shifted force interaction. It preserves total logical excitation count. The arbitrary conditional projector synthesis above also permits continuously chosen interaction phase φ n_A n_B. Interaction strength is a controllable parameter, not independently derived as a physical coupling constant. No local mean-field substitution is used.

On a ring of 24 logical sites, simulate the two alternating hopping layers with theta1=theta2=.41, then apply the simultaneous neighbor contact phases. Starting with adjacent excitations, after 32 steps the no-interaction and supplied q=5 force contact (phase magnitude 4pi/5) give respectively adjacent probabilities .203078 and .818380, and mean separations 5.67268 and 1.54233. Norm residuals are below 2e−15. This is a finite interacting Floquet benchmark, not by itself a proof of a Floquet bound band. Both excitations move and affect each other's phase; effective hard-core statistics are supplied by the logical occupancy constraint. Microscopic fermions remain in their separate nodes, so this does not establish relativistic fermionic statistics for the propagating modes.

## 6. Exactly propagating composite in the continuous force-compiled comparator

Using the same arbitrary hopping and conditional-density phase gates, symmetric product formulas simulate the continuous nearest-neighbor hard-core model

    H = −t Σ_j (|10><01|+h.c.)_(j,j+1) + V Σ_j n_j n_(j+1).

This is a separate continuous-time comparator, not an identification with the finite-angle Dirac walk. The gates retain the previously proved protected property. Its two-particle sector at total momentum K reduces to a half-line relative coordinate r>=1, with relative hopping J_K=2t cos(K/2) and a contact potential V on r=1. For |V|>|J_K| the normalized exponentially localized relative wavefunction is

    ψ_r = sqrt(1−λ²) λ^(r−1),   λ=−J_K/V,

and substitution gives the exact propagating bound band

    E_b(K)=V+4t² cos²(K/2)/V.

For attraction V<0 this lies below the scattering continuum, with gap (|V|−|J_K|)^2/|V|. In particular at t=1,V=−3 the band exists for every K, has minimum binding gap 1/3, and has finite center-of-mass dispersion. Expansion around K=0 gives nonrelativistic inertial mass |V|/(2t²)=1.5 in selected lattice units. The composite is not static storage: its group velocity is generically nonzero. The binding and inertial mass are different concepts and neither is identified with observed rest masses.

The verifier reproduces the energies and relative probabilities in a length-80 relative-coordinate chain at five momenta, with energy residual below 4e−15 and probability residual below 8e−16. On a finite ring of 12 sites the symmetric force-compiled product formula converges to its exact continuous comparator with operator-norm error .0637183 at four time steps, .000973549 at 32 steps, consistent with second-order convergence. The instantaneous elementary force periods and local h controls implement the simulated gates; the Trotter limit is a controlled numerical expansion rather than a derivation of an autonomous physical lattice Hamiltonian operating at zero overhead.

## Reproduction and scope

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json. NumPy and SciPy only. The certificate includes full fermionic CAR bases and exact integer syndrome-lift actions, shifted contact arithmetic and logical synthesis, Bloch unitary and velocity identities, continuum dispersion and generator checks, an actual two-excitation Floquet trajectory, and finite spectral/Trotter checks for a continuous interacting comparator. The exact operator results concern the specified charge-retaining model with ideal supplies; no arbitrary escaped charge, actual hardware threshold, emergent physical charge, autonomous scheduling law, universal spacetime dynamics or experimental TOE is claimed.
