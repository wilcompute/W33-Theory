# Autonomous oriented shear from real microscopic pair exchanges

Previous `nativeframe.py/md` explicitly identified the native nine-mode affine loss memory's GL(2,3) action with the centered tetrahedral five-shear spinor action. Its real symmetric pair controls generate an imaginary Clifford doublet through externally ordered three-pulse conjugations; static equivariant real symmetric controls alone lack this doublet. Earlier Life work on orientation and clocks considered explicitly clock-conditioned schedules. General mediator projection is established Hamiltonian-simulation mathematics (e.g. [Cubitt, Montanaro and Piddock, Universal quantum Hamiltonians](https://pmc.ncbi.nlm.nih.gov/articles/PMC6156664/)); basis-dependent imaginary-state resources are discussed in [Hickey and Gour, Quantifying the imaginarity of quantum mechanics](https://arxiv.org/abs/1801.05123). The native application below has an exact all-coupling solution, not just a perturbative gadget estimate.

## 1. One time-independent parent, no ordered pulse sequence

The physical memory code C embeds four logical directions into the 84-dimensional three-particle sector of nine fermion orbitals. Use the exact pair lift from nativeframe, which maps any real symmetric logical h to a number-conserving real two-body physical Hamiltonian preserving C and inducing h. Fix one real Clifford generator A=G1. For any unit vector n in the imaginary doublet let

    G(n)=n4 G4+n5 G5, B=i A G(n).

A and B are real symmetric Hermitian involutions, anticommute, and AB=iG(n). Add a controller qubit with real Pauli X,Z and imaginary Hermitian Y, and an auxiliary virtual mediator qubit with real flip X_m, excited projector P_e. Supply one real time-independent Hamiltonian

    H = Delta P_e + g X_m (A X + B Z),

where memory controls are realized by their physical pair lifts. This acts on the full 84×2×2=336-dimensional cell, preserves the native code exactly, and reduces there to a 16-dimensional autonomous block. Each elementary coupling is local within the composite cell: a fermion-pair term tensored with a real controller-mediator transition. It is not asserted to be two-body on *all* elementary physical subsystems; the controller plus mediator can alternatively be treated as a single local four-level ancillary carrier. No Feynman schedule, measurement feedback, or separate imaginary driving term is required.

Write S=A X+B Z and K=G(n) Y. Both S and K are real symmetric:

    S^2=(A X)^2+(B Z)^2+AB XZ+BA ZX=2(I+K).
    K^2=I, [S,K]=0.

Consequently S annihilates P_-=(I-K)/2 and S/2 is a unitary involution on P_+=(I+K)/2. The sign of the effective rotation is encoded relationally in the product of the two imaginary operators, not inserted into microscopic matrix elements.

## 2. Exact dressed continuous evolution

In the dark sector the bare mediator eigenvalues are 0,Delta. The active sector reduces to the 2×2 matrix [[0,2g],[2g,Delta]] for each eigenvalue of K=+1 (the sign of S can be absorbed into the mediator excited component). Define

    Omega=sqrt(Delta^2+16g^2),
    E_-=(Delta-Omega)/2, E_+=(Delta+Omega)/2,
    chi=(1/2) atan(4g/Delta), Delta>0, g>0.

The lower-energy eight-dimensional dressed embedding of logical memory and controller into mediator states is

    J |psi> = |0> [P_-+cos(chi) P_+] |psi>
              - |1> sin(chi) S|psi>/2.

Then J is a real isometry, HJ=J E_- P_+, giving the exact continuous generator

    H_eff = (Delta-Omega)(I+G(n) Y)/4.

All-time equality exp(-itH)J=J exp(-it H_eff) follows algebraically. For initial *logical* controller Y=s, s=±1, the memory evolves under the oriented shear (Delta-Omega)sG/4 up to scalar energy: no time-dependent pulses at all. The dressed encoding has input-dependent mediator admixture sin²(chi) on active inputs and may correlate the physical controller with the data; it is not the same as a bare product initialization. Its high-band energy separation is at least Delta. Weak coupling gives the desired virtual dynamics at order g²/Delta.

## 3. Exact bare catalytic revival

Starting instead from bare mediator ground, the active survival amplitude at time t is

    a(t)=exp(-iDelta t/2)[cos(Omega t/2)+i(Delta/Omega) sin(Omega t/2)].

The excitation probability is bounded by epsilon=16g²/Omega² (this maximum is attained on active states at half a revival). For every positive integer m, after T_m=2 pi m/Omega the mediator returns exactly, with no residual excitation even on arbitrary entangled logical inputs. The remaining gate is

    U = P_- + exp(i phi) P_+
      = exp(i phi/2) exp(i phi GY/2),
    phi=m pi(1-Delta/Omega).

For a Y-eigenstate controller, the controller is restored unchanged at the endpoint and factors from the data, with arbitrary nonzero shear angle theta=phi/2 selectable by the fixed ratio Delta/g and integer m. Controller orientation is a catalyst in this ideal endpoint calculation, not a disposable ancilla. At intermediate times its state need not factor; no arbitrary-time bare fault protection is claimed. The native memory code itself is preserved throughout the ideal evolution.

The bare construction still requires choosing when to couple out the result at an exact revival; it is not an absorbing completed-clock sector. The dressed construction avoids a pulse/revival schedule but supplies a particular real encoded subspace. Neither generates a clock arrow or its initial reference from an unbiased closed equilibrium.

There is an exact leakage-speed tradeoff. At given g and epsilon, the duration per accumulated positive shear angle is

    T_m/theta = (1+sqrt(1-epsilon))/(g sqrt(epsilon)).

At bounded g and epsilon tending to zero this diverges as 1/sqrt(epsilon). If Delta is also bounded, the equivalent expression 4r/[Delta(1-r)], r=sqrt(1-epsilon), diverges as 1/epsilon. Thus increasing the energy penalty does not make this autonomous gate simultaneously instantaneous and leakage-free at fixed primitive interaction scales. There is no irreversible energy expenditure intrinsic to the perfect closed evolution: total H expectation is conserved and the catalytic controller and bare mediator return. Preparation, protection, selection, switching into a subsequent operation and readout have not been included in a thermodynamic cycle.

## 4. Arrow and relational reference can be separated

Complex conjugation leaves the physical Hamiltonian invariant, interchanges Y=+1 and Y=-1, and implements K_time exp(-itH) K_time=exp(+itH). The revised mechanism chooses which signed real rotation occurs through a controller's imaginary orientation. Real Hamiltonian thermal Gibbs states are real density matrices and have zero expectation of any imaginary Hermitian operator, in particular Y. A real finite controller initial density matrix has equal Y populations; at a revival tracing it out yields the equal mixture of rotations with opposite signs, independent of its off-diagonal coherence in the Y basis. Thus this gadget cannot obtain an absolute preferred orientation from an unbiased controller by replaying its revival. Time-ordered external pulses are replaced by a coherent finite reference, not by spontaneous equilibrium time-reversal breaking.

However absolute imaginary orientation need not be supplied to implement correlated orientation. Two local controllers in the real Bell state (|00>-|11>)/sqrt(2) have YY=+1 and each marginal I/2. Under two independent copies of the real autonomous parent, at equal revivals each logical memory receives the *same* sign in the two coherent branches (++ or --). Tracing controllers produces an equal mixture of both co-rotations. For the real Bell state (|00>+|11>)/sqrt(2), YY=-1, so opposite signs are encoded. No individual oriented marginal appears, but the relative sign is definite. When branches act differently on the data, the Bell pair can be entangled with output memories, so it is not a universally restored relational catalyst. Endpoint return of a pure Y-eigenstate is a distinct property from reference correlations of entangled controllers.

## 5. Full physical replay

`autoshear.py` independently reconstructs the nine-mode loss-memory C, annihilation matrices, normalized pair lift and fixed Clifford numerators; tests real microscopic couplings; evaluates the complete physical 336-dimensional Hermitian matrix. Five arbitrary doublet directions, three coupling ratios, 30 full bare revival comparisons, both controller orientations, and 45 arbitrary-time dressed evolutions were tested against exact formulas. Maximum full revival residual 1.71e-14, dressed continuous residual 7.65e-14, signed branch residual 1.21e-14, peak excitation formula residual1.23e-15. Two-controller correlated rotation density matrices agreed within5.56e-17.

At Delta=20, g=.3, the bare one-revival rotation angle=.00281982, duration=.3135953, peak excitation=.00358709; at Delta=3,g=.4, angle=.18479957, duration=1.8479957, peak excitation=.22145329. These illustrate the controlled coupling-rate/leakage tradeoff rather than a new fundamental constant. The real H is static at both ratios.

Run `OPENBLAS_NUM_THREADS=1 python autoshear.py` with numpy/scipy; numerical frozen results in `autoshear.json`. The structural identities are exact within the prior native pair-lift algebra. Remaining physical choices include orientation-reference preparation, the particular real coupled ancilla operators, locality within the cell, the chosen direction n and couplings, and the initial low-band dressing or stroboscopic readout. No full many-cell controller alignment mechanism, spontaneous arrow, physical graviton, microscopic metric field, or TOE is claimed.
