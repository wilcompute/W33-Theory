# Actual interacting mirror removal in a finite eight-flavour Majorana slab
## Scope and previous work

The preceding Life v0.145 pass's mirror.py showed that canonically blocked Haar wavelet filtering, despite avoiding the original seven regulator corners, merely relocates them at finite coupling in the atom-derived Dyson comparator. The crucial missing test is an actual spatially coupled finite many-body system, with the Green function computed from the exact interacting ground rather than a substituted self-energy. This investigation uses the smaller BDI symmetry class, not the 3+1D Spin10 model. The latest parallel Pass 13169 (855c468d4e1794bb89aeb68fa4e8733d7e752ee6) concerns symmetry selection, atom-supporting law and witness rules; its conclusions do not establish the following mirror Hamiltonian.

Repo searches for "Fidkowski Kitaev mirror", "Majorana mirror Green", and "Fidkowski Kitaev chain" found earlier random quartic gap tests in analysis/toe_pass13146_far.py and explicit prior finite chiral comparators in analysis/rocky_toe_replays/constrained_geometry_20261230/chiral.md, winding_causal_response_20261231/chiral.md and local_causal_phase_seams_20261231/chiral.md. The known eight-Majorana symmetry-protected gapping mechanism is due to [Fidkowski and Kitaev](https://arxiv.org/abs/0904.2197) and [their interacting classification](https://arxiv.org/abs/1008.4138). [You et al.](https://arxiv.org/abs/1403.4938) analyze zeros in interacting fermion Green functions; [Araki et al.](https://arxiv.org/abs/2608.29963) report a domain-wall FK chain simulation. Here the concrete contribution is the explicit stabilizer quartic plus nonzero spatial quartic, the active-region Green zero counting proof, and quantitative finite many-body localization of zeros using the complete Lehmann resolvent, distinguishing genuine selective gapping from a local atomic Green zero.

## 1. Microscopic finite model

Use four sets of eight Majorana operators: A1, B1, A2, B2. Each obeys canonical anticommutation {gamma_i,gamma_j}=2 delta_ij. Treat A1 as the mirror edge and B2 as the physical edge. The active region contains A1=a, B1=b and A2=c (24 Majoranas, 4096 Fock states); the supplied final termination leaves B2 exactly decoupled. The gapped dimer links are b_j to c_j and tunable intra-cell hopping is a_j to b_j. Thus the exactly free physical edge is not a test of an arbitrary finite-thickness interface with both weak bonds nonzero.

At a use four quartic stabilizers S_j = product of these Majoranas in ascending order, with supports

    0123, 0145, 0246, 4567.

They commute (all pair overlaps even), square to identity, and their nonempty products never have nonzero trace. They define a unique all-positive ground on the sixteen-state mirror atom and gap 2 in the chosen normalization. The active Hamiltonian, with dimensionless couplings, is

    H = -sum_j S_j - i sum_j b_j c_j + it sum_j a_j b_j
        + v sum_(j=0,2,4,6) a_j a_(j+1) c_j c_(j+1).

The v terms are genuine quartic interactions across the first two cells, not hopping, a mean-field mass, or an atom self-energy substituted into a free lattice. The H is parity-even. For t=v=0 all twelve stabilizers (four mirror, eight independent dimer bilinears) have independent commuting action, hence unique active ground and complete gap 2. A sufficient norm bound for a unique gapped active ground is

    gap >= 2 - 16|t| - 8|v|.

The inequality follows from the perturbation norm at most 8|t|+4|v| and min-max. It ensures actual gapping for a small nonzero rectangle of spatial couplings. The larger finite spectra below are numerical ED, not a proof of a volume-uniform or all-coupling gap.

The antiunitary time reversal sends a,c to themselves, b to minus themselves, and i to -i. It leaves every term invariant, including the spatial quartic. To implement it exactly in Jordan-Wigner coordinates, pair four complex modes within the a cluster and eight with real c and imaginary b. Multiply complex conjugation by U=a1 a3 a5 a7 (indices zero-based). Since U conjugates precisely those four imaginary a's to their negatives, T=UK has the prescribed action and T^2=+1. The verifier explicitly checks all 276 distinct Majorana anticommutations and the exact symmetry of all three Hamiltonian pieces.

## 2. Full Green function theorem: imbalance is a zero count, not a pole count

Let Omega be the unique active ground with energy E0, and D=H-E0 restricted to opposite total fermion parity. The uniform active gap guarantees D positive. Define X columns gamma_i Omega. The complete Majorana Lehmann Green function in this normalization is

    G(z)=X^dagger(z-D)^(-1) X + [X^dagger(z+D)^(-1) X]^T.

At zero frequency set C=X^dagger D^(-1) X. Then G(0)=C^T-C, imaginary antisymmetric and Hermitian. The unique ground may be chosen T invariant. If signs eta_i and eta_j coincide, antiunitarity gives C_ij real; Hermiticity then makes G_ij(0)=0. If signs differ it permits imaginary C_ij. Thus with sixteen plus-sign and eight minus-sign Majorana operators the exact Green function has block form

    G(0) = [[0_16, K], [K^dagger, 0_8]],  rank <=16.

There are at least eight *zeros* of G(0) for every unique symmetry-preserving gapped active state. Unlike the free chiral imbalance counting zero-Hamiltonian eigenvalues and hence zero-energy poles, the interacting Green form counts zeros of a fully gapped system. This is a statement about that finite Green function, not a derivation of a higher-dimensional anomalous regulator invariant or a general theorem about its interacting topology.

Moreover the signed slope restricted to real kernel vectors is strictly negative:

    G'(0) = -[X^dagger D^(-2) X + (X^dagger D^(-2) X)^T],
    -u^T G'(0) u = 2 ||D^(-1) gamma(u) Omega||^2 > 0,  u real nonzero.

Here gamma(u)^2=||u||^2 I, so the vector cannot vanish. Since G(0) is pure imaginary, its nullspace has a real basis; this proves negative definiteness on the nullspace, and the zero eigenvalues vanish linearly as z tends to zero rather than accidentally to higher order. A simple lower bound on their positive slope magnitude for normalized u is 2/[2(12+8|t|+4|v|)]^2, using a norm bound on D. All other active poles occur at positive or negative odd excitation energies bounded away from zero.

### Why hopping alone does not move the zeros

When v=0, the exact equation of motion gives [H,c_j]= -2i b_j with the sign convention above. Hence D c_j Omega = -2i b_j Omega and D^(-1)b_j Omega = c_j Omega/(-2i). The matrix element C_{a_i b_j} is proportional to <Omega|a_i c_j|Omega>, which is pure imaginary by CAR but real by the antiunitary symmetry; it vanishes. Together with the equal-sign restriction, G(0) annihilates all eight original mirror directions exactly. Turning on the spatial quartic makes [H,c_j] contain cubic terms, so this rigid localization is no longer enforced, even though the total zero count still is.

## 3. Actual finite spectral checks

The verifier uses sparse Hermitian eigensolvers in both parity sectors (2048 each) and direct sparse linear solves against the entire opposite-parity matrix. No low-state truncation or effective self-energy is used for the Green matrix. Each configuration returns lowest gap, ground and linear-solve residuals, the eight-zero projector's weight by layer, minimum nonzero static Green magnitude, zero slopes, and a direct finite-imaginary-frequency Lehmann check at omega=10^-4. The test includes all ten parameter points below.

| t | v | actual active gap | zero weight A1 | zero weight A2 |
|---:|---:|---:|---:|---:|
| 0 | 0 | 2 | 1 | 0 |
| .05 | 0 | 1.949641 | 1 | 0 |
| .1 | .02 | 1.899168 | .999999929 | .000000071 |
| .25 | 0 | 1.741659 | 1 | 0 |
| .25 | .1 | 1.748006 | .999988764 | .000011236 |
| .5 | .1 | 1.482460 | .999952984 | .000047016 |
| .5 | .25 | 1.498709 | .999701239 | .000298761 |
| 1 | .1 | .930525 | .999771561 | .000228439 |
| 1.5 | .3 | .476131 | .994029189 | .005970811 |
| 2 | .5 | .179867 | .970495740 | .029504260 |

There are exactly eight numerical Green zeros at each point (not merely the lower bound). Their B1 weight vanishes to numerical precision. At t=2,v=.5 their slopes' magnitudes range from 2.473652 to 10.422354, and all spectral weight in the active region has a nonzero many-body excitation gap; thus these are not an almost invisible massless regulator pole. Unlike the unchanged location at v=0, the genuine spatial interactions produce movement of the zero subspace into the neighboring c cluster. It remains primarily localized to the mirror in the tested range. The gap decreases sharply at strong hopping; no extrapolation to arbitrary t is warranted.

The untouched physical B2 operators commute with the full Hamiltonian, which is H tensored with identity on the decoupled edge in the graded product convention. They connect its degenerate ground states and have Majorana two-point propagator 2I_8/z. The opposite sign boundary pole therefore coexists with the eight active Green zeros and the active excitation gap in this specified termination. A coupled second weak bond, finite-size mixing, gauge-covariant Spin10 dynamics, and the full three-dimensional tangential Brillouin torus are not present in the example. This establishes a working actual-interaction comparator rather than the desired 3+1D mirror solution.

Replay: OPENBLAS_NUM_THREADS=1 python mirrorint.py > replay.json; NumPy/SciPy required, compare floating results with tolerance. No experimental or complete TOE claim.
