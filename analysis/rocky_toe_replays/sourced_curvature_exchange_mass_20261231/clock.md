# Screened reference entanglement from positive native exchange, through a gapped virtual sector

Baseline master d52074dd56380db492dcf7d8f2e58eadcb5a272f (Life 0.107), prior six-qutrit protected neutral octet clock, exchange-only rails, and new invariant detector. Goal: generate a coherent entangling phase between protected clocks, using actual physical pair exchanges and retaining the parent gaps. We derive the exact leading interaction coefficient, an all-irrep separation bound, and integrate the actual time-dependent exchange Hamiltonian in its reduced symmetry sectors. No supplied logical entangling gate.

## 1. Exact locality obstruction to continuous in-place entangling

Let P_A,P_B be the two six-qutrit global-singlet ground projectors of the preceding result (each encodes one qubit, parent gap 3/2). For any one physical site and any single-site operator O, P_A O_i P_A=tr(O)/3 P_A. Hence for ANY two-body interaction joining one site in A to one in B, its projection to P=P_A⊗P_B is a scalar. Within-block terms project to local logical operators only. If a supplied time-dependent sum of pairwise terms preserves the *fixed* product code throughout a continuous gate, its restricted Hamiltonian therefore contains no logical interaction and cannot entangle the two qubits. This holds for arbitrary pairwise operators and signs, not just SU(3) swaps; it does not exclude finite excursions or a moving dressed code.

For a nontrivial positive two-body interaction, virtual color excitations provide the way out. The construction below keeps the energy barrier present rather than removing the parents.

## 2. Four positive cross-swaps yield exact leading ZZ

Write H0=H_A^parent+H_B^parent, each as in the previous pass. Retain both parents throughout. Label the first two data constituents in each block A1,A2 and B1,B2. The physical interblock pulse is

    H(g)=H0+g V,   V=Σ_(i=1,2;j=1,2) S_(Ai,Bj) − (4/3)I,  g≥0.

The constant shift simply removes the common first-order phase; it need not be physically implemented. Each new exchange coefficient is positive during a nonzero pulse. All existing parent swap coefficients remain positive. The complete matching between the selected pairs respects both within-pair permutations S_A1A2,S_B1B2, which act as exact logical Z_A,Z_B on the code and commute with H(g) for all g. It also commutes with the auxiliary octet selectors and global SU(3) action.

Using Fierz, V=2 Σ_a Q_A^a Q_B^a where Q_A=T_A1+T_A2 (and analogous Q_B). Acting on a block singlet, any Q_A^a produces a total adjoint state at parent energy exactly 3 (the auxiliary is unchanged). Thus

    H0 V P = 6 V P,   PVP=0.

The first nonzero effective Hamiltonian is exactly −g² P V² P/6. By SU(3) invariance of the ground space, P_A Q_A^a Q_A^b P_A=(δ_ab/8) P_A Q_A² P_A, and the selected pair's quadratic Casimir is 4/3 in its antisymmetric anti-fundamental or 10/3 in its symmetric six-dimensional sector. Hence

    P_A Q_A² P_A = (7/3) I + Z_A.

Contracting across both blocks,

    P V² P = 1/2 [(7/3) I + Z_A][(7/3) I + Z_B].

The exact leading effective energy and interaction are therefore

    H_eff = −g²/12 [(7/3) I + Z_A][(7/3) I + Z_B] + O(g³)
    J_ZZ = −g²/12.

The conditional phase rate E_--+E_++−E_-+−E_+- is −g²/3+O(g³). Each logical branch has its own scalar, finite virtual energy. Local Z phases do not destroy entangling power and can be corrected with the native data multiplicity rotations already constructed. This yields a concrete two-qubit entangler mechanism, with no independent three- or four-body control term supplied.

## 3. Global spectral protection remains nonzero during the entire pulse

On the full four physical constituents of the interblock contact, V has spectral interval [−10/3,8/3], as follows from the pair SU(3) irreps (3bar and 6) and their tensor products using the Casimir difference. Independently verified on the 81-dimensional physical subspace. Weyl's principle and the uncoupled parent gap 3/2 imply the fifth eigenvalue of H(g) is at least 3/2−(10/3)g. The four-dimensional trial subspace P has exactly zero compressed energy; minmax gives the fourth eigenvalue at most zero. Therefore the separation between the four dressed low states and all other states in the *full 3^12 physical Hilbert space* satisfies

    gap_all_irreps ≥ 3/2 − (10/3)g > 0  for g<9/20.

This bound does not require global-singlet restriction or error symmetry. Inside the exactly conserved global-singlet and fixed-auxiliary sector, any non-ground state necessarily excites both original blocks to conjugate nonsinglet representations. The smallest pair Casimir cost is 6. A corresponding stronger lower bound is 6−10g/3, though more conservative per-sector norm bounds are included in the JSON. The local old-code projector is *not* conserved during the pulse: it can detect the intended virtual color excitations and repeated projective checks of it would obstruct the mechanism. Global SU(3) singlet consistency is conserved exactly. At the end the old product-code readout is again appropriate.

## 4. Complete native exchange spectral calculation and positive smooth pulse

For 12 physical fundamental qutrits, the global SU(3) singlet sector is exactly the symmetric-group irrep with Young shape (4,4,4), dimension 462 by the hook formula. We construct actual native physical transposition operators in Young's orthogonal form, verify the Coxeter relations, and build both parent Hamiltonians and all four interblock swaps. Selecting both known auxiliary octet eigenvalues reduces the invariant subspace to 61 dimensions. The four exact within-pair Z sectors have dimensions 13,15,15,18, each with exactly one uncoupled ground state. This is a symmetry-exact reduction of the physical pair-exchange problem, not a phenomenological logical model. Numeric eigenanalysis confirms H0VP=6VP and all four analytical second-order coefficients. Full global singlet spectra (before auxiliary selection) independently verify separation.

To realize an approximate adiabatic controlled phase with finite duration, supply one smooth positive pulse

    g(t)=g_max sin²(π t/T), 0≤t≤T.

Compute the exact finite-coupling lowest eigenenergy in each invariant Z branch, and select T so the accumulated adiabatic conditional phase equals π. The path is retraced and has no additional Berry phase; all matrices are real and branch nondegenerate within each sector. Then integrate the actual Schrödinger equation in each full 13–18-dimensional invariant sector, including excited leakage states. The full four-dimensional computational map is diagonal after final projection, due to Z invariance throughout. The final amplitudes and all out-of-code weights are calculated without applying a supplied logical gate.

    g_max   duration         min rigorous full gap    maximum final leakage    conditional phase error
    .10     2756.42290       1.1666667                  1.25e-17                 1.20e-7
    .20      771.90119        .8333333                  1.22e-14                 9.15e-7
    .40      265.50183        .1666667                  4.56e-12                 1.25e-5

These are numerical ODE results at the documented tolerances, not certified worst-case gate infidelities to the displayed tiny digits. At g=.4 the minimum instantaneous bare-code overlap in the dressed states is .977184, showing non-negligible intermediate virtual population; final return is the result of the gapped smooth pulse, not continuous protection in the original bare code. The whole 12-qutrit system stays in its global singlet sector, so the new globally invariant detector is compatible during the pulse. The full energetic gap bound protects against leakage channels beyond that invariant sector, but says nothing about dephasing within the four-dimensional low band. Actual circuit and bath faults are not simulated.

This supplies a coherent entangling operation between previously separate neutral references while retaining strictly positive native two-body interactions and nonzero full spectral separation. It can create a relational two-clock phase without selecting an SU(3) color frame. The pulse schedule, parent coefficients and timing are supplied. It does not by itself generate physical time, move a screened clock through the rail lattice, or close active fault tolerance. The mobile antisymmetric rail still has a supplied polarized occupancy reference; combining it with the neutral screened encoding remains a distinct challenge.

Primary context: exchange-only adiabatic entangling gates https://arxiv.org/abs/1712.05849 and robust exchange-coupled gates https://arxiv.org/abs/1312.0949; Young orthogonal representations in encoded exchange https://pmc.ncbi.nlm.nih.gov/articles/PMC8204502/. Replay clock.py (NumPy/SciPy). The standalone verifier passed.
