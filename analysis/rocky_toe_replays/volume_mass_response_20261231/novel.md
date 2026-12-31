# The energy of active quantum memory: a sharp cyclic clock/data capacity law and mass ambiguity

The research question is not whether energy and mass can be written in information units. It is what energy is operationally forced by storing a quantum message and actually executing distinguishable clock ticks, and whether the observed ticks determine that energy uniquely. We derive sharp exact capacity and excitation-energy theorems for specified finite Hamiltonians, including fixed-total-energy relational clocks. These supply conditional mass-energy costs if inertial/gravitational equivalence is independently imposed, and give a counterexample to deriving absolute gravitational mass from discrete exchange records alone.

Related established work: Margolus–Levitin, [The maximum speed of dynamical evolution](https://arxiv.org/abs/quant-ph/9710043), already treats the minimal energy of a single cyclic sequence of orthogonal clock states, so we make no novelty claim for that single-state bound. Prior repo work `analysis/PASS12369_12372_INFORMATION_DUALITY.md`, `analysis/BT3965_BT3972_topology_control_causal_density.md` and `analysis/search_drivers_12406/constants_info.py` likewise discuss orthogonal-transition speed limits. `analysis/rocky_toe_replays/polar_clock_20261222/POLAR_CLOCK.md` studies a specific flag-walk clock capacity. The newer repo energy-bank and history work distinguishes active and physical blank memory. Here we give an exact simultaneous **arbitrary coherent data** and clock subspace theorem, with phase-residue capacities, a sharp fixed-spectrum average-energy extremizer, and fixed-total-energy relative versus local data costs. Relational time is established physics; see Moreva et al., [Time from quantum entanglement](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.89.052122) and [Quantum time: Experimental multitime correlations](https://arxiv.org/abs/1710.00707); finite autonomous clock engineering includes [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). We do not claim that the supplied clock Hamiltonian, clock calibration or initial coherence originates from the native TOE.

## 1. Exact phase multiplicity theorem for D coherent messages and N orthogonal ticks

Let H be a finite Hamiltonian with a specified energy-zero reference, U=exp(-i tau H/hbar) a fixed autonomous tick. A D-dimensional arbitrary logical message is embedded by an isometry V. Require:

    (U^j V)^dagger (U^k V) = delta_(jk) I_D for 0<=j,k<N;
    U^N V = exp(-i N beta) V.

The first condition means the N successive clock slices are perfectly distinguishable **without sacrificing any quantum data**, including data entangled with an external reference; the second means an exact periodic clock, with common phase and no logical holonomy after a cycle. An advance may of course implement an additional logical unitary in other models; this theorem specifies a cyclic blank/data reset.

Let P_r project to the tick phase exp[-i(beta+2pi r/N)] for r=0,...,N-1. Exact periodicity ensures V has support only in their sum. The orthogonality constraints V^dagger U^j V=0 for 1<=j<N and V^dagger V=I_D are exactly the discrete Fourier transform of the positive operator-valued weights V^dagger P_r V. Inverting gives

    V^dagger P_r V = I_D/N    for every r.

Equivalently V=1/sqrt(N) sum_r V_r, where each V_r is an isometry into the separate phase eigenspace P_r. Conversely any such isometries give all required orthogonal slices and periodic reset. Hence the exact coherent memory capacity for this autonomous clock is

    D_max = min_r rank P_r.

This is not the total Hilbert dimension divided by N unless phase multiplicities are balanced. It does not rely on assuming a tensor-factorized clock register. It follows from orthogonality and one given autonomous unitary. The theorem applies for any chosen beta, and one may maximize over the possible common phase if desired.

## 2. A sharp energy law with fixed Hamiltonian and arbitrary stored messages

Since H commutes with its spectral phase projectors, the maximally mixed logical message has mean excitation energy

    E_av = (1/(N D)) sum_r tr(V_r^dagger H V_r).

Let E_(r,1)<=... denote the energies in phase eigenspace P_r, with degeneracy counted. Ky Fan's minimum principle (or expanding the orthogonal projector in an eigenbasis and filling the D lowest levels) yields the exact attainable bound

    E_av,min(D) = (1/(N D)) sum_r sum_(a=1)^D E_(r,a).

Achievement: use the D lowest eigenstates separately in each phase class and the Fourier-sum encoding above. This is for **average over the maximally mixed logical input**, not a general minimax energy theorem; every individual code state does satisfy the weaker mean of the lowest energy in each residue class. If H-E0 is nonnegative, shift E0 to zero. The minimum nonnegative energies of the phase classes have spacing 2pi hbar/(N tau), with offset beta chosen modulo 2pi/N in [0,2pi/N), using the phase convention after the ground shift. Hence every such active clock state has

    E-E0 >= (hbar/tau) [beta + pi(N-1)/N]
           >= pi hbar (N-1)/(N tau).

The last inequality is saturated if the spectrum has D independent states at each of the N lowest equally spaced energy representatives. This recovers the established periodic single-state speed limit as D=1, but adds the explicit data-dimensional spectral inventory and sharp energy extremizer. If one independently assumes a localized system has inertial energy increase delta E/c^2, then the conditional excitation-mass bound is delta m >= pi hbar(N-1)/(N c^2 tau). It concerns actively executing orthogonal ticks, not a universal mass per stored bit. Active gravitational mass requires the physical source/metric coupling in addition, and the base rest energy E0 is not determined by the tick.

## 3. Native finite q-level banks: an exact generalized Pascal law

Supply M identical q-level registers with noninteracting energies 0,epsilon,...,(q-1)epsilon. Let g(n)=[x^n](1+x+...+x^(q-1))^M. For tau=2pi hbar/(N epsilon), U^N=I and the phase dimensions are the modulo-N sums

    D_r = sum_(n equivalent r mod N) g(n).
    D_max = min_r D_r.

The energy extremizer fills the lowest n in each residue class until D states have been selected. Thus both memory capacity and required average energy are exact combinatorial functions of the generalized Pascal coefficients. In the natural case N=q, every residue dimension is q^(M-1) (one register's value uniquely completes the residue of the remaining M-1). The full N D-dimensional bank is then exhausted, and

    D_max = q^(M-1),     E_av,min(D_max) = epsilon M(q-1)/2.

For three qutrits and N=3, all phase multiplicities are 9. The sharp average excitation energies for coherent data D=1,2,3,9 are epsilon times 1, 3/2, 5/3, 3 respectively. This data-energy relation depends on supplied architecture and spectrum, not merely the abstract entropy of the message. For comparison a static fixed-energy shell n supports g(n) coherent messages with every pure and mixed memory state carrying the exact same energy n epsilon; entropy can range from zero to log g(n) without changing its energy. Such a shell has only one autonomous clock phase, so no nontrivial perfectly distinguishable ticks under H. This cleanly separates storage capacity from energy of operation.

A fixed total excitation oscillator shell from earlier work cannot alone exhibit a readable clock generated by H=epsilon times total excitation. It needs coherence across phase residues or a different internal generator; the theorem specifies necessary resources.

## 4. A genuinely relational, fixed-total-energy clock

Take two banks A and B with local number Hamiltonians H_A,H_B and a fixed total excitation K. The joint physical Hamiltonian is stationary on that entire shell, yet relative evolution U_A=exp(-2pi i n_A/N) can define N different relational records. Its phase dimensions within the shell are now

    D_r(K) = sum_(n equivalent r mod N) g_A(n) g_B(K-n).

The same theorem shows the maximum coherent JOINT data dimension is min_r D_r(K). Since n_A ranges only from 0 to K, supporting N distinct residues requires K>=N-1. In terms of the chosen proper tick duration, minimum total excitation energy in this nonnegative equally spaced architecture is thus at least (N-1)epsilon=2pi hbar(N-1)/(N tau), twice the minimal excitation of the single autonomous clock. Saturation at K=N-1 is possible for data up to the smallest product multiplicity. This is not an assertion that one can locally read all joint data.

In a total-energy eigenstate, local reduced states commute with their corresponding local energy: cross terms between distinct n_A necessarily carry orthogonal reference energy K-n_A and vanish upon tracing B, and conversely. Therefore the N relational histories can be **exactly orthogonal as joint records while both local density matrices are identical** at every relative tick. The interaction/correlation or comparison is essential. Explicit examples at N=3:
- 2+2 qutrits and K=2: phase dimensions (3,4,3), D=3.
- 3+3 qutrits and K=2: phase dimensions (6,9,6), D=6.
- 3+3 qutrits and K=3: phase dimensions (14,18,18), D=14.
- 4+3 qutrits and K=5: phase dimensions (99,81,86), D=81.

There is also an explicit local data readout using the reference. Take A of three qutrits and choose D=3 isometries V_r into energies (r+1)epsilon, r=0,1,2. Take B a single qutrit with orthogonal reference energies (2-r)epsilon. The joint equal-weight superposition is in exact total energy 3epsilon. Fourier measurement of B yields one of three outcomes, each probability 1/3 independent of the arbitrary input. Conditional A isometry is (up to normalization) the corresponding Fourier-sum code V_j, preserving all D-dimensional quantum data including external reference entanglement. This is a direct finite-dimensional Page-Wootters-style clock comparator, not an external time generator; comparison/readout is still supplied.

## 5. Why even perfect clock/data records do not fix gravitational mass

The spectral multiplicity theorem uses tick phases, but they constrain H only modulo a full energy quantum 2pi hbar/tau. On the simplest N-level grounded clock, H_0 has energies epsilon r, r=0,...,N-1. For every nonnegative integer K' define H_K' with energies epsilon[r+N K' for r>0, 0 for r=0]. Ground energy remains exactly zero. Then

    exp(-i tau H_K'/hbar)=exp(-i tau H_0/hbar)

as full operators. All integer-tick histories, including arbitrary interventions between integer ticks, therefore agree exactly, along with clock/data capacity and stored information. Nonetheless the periodic code's mean excitation increases from epsilon(N-1)/2 to epsilon[(N-1)/2+K'(N-1)], without bound as K' increases. This is not an arbitrary scalar energy shift: the ground is fixed and energy splittings change. If one additionally supplied universal mass-energy equivalence and gravitational sourcing of this excitation, the same apparent digital record history would correspond to different physical mass responses. Perfect integer exchange records alone cannot determine such a response.

A calibrated fractional proper-time change distinguishes the candidates. For the initial equal-weight Fourier clock, echo survival under a fraction f of an ordinary tick is

    |(1/N) sum_r exp[-2pi i f E_r/(N epsilon)]|^2
       = 1 - (2pi/(N epsilon))^2 Var(H) f^2 + O(f^4).

Thus fractional-time response measures energy variance (and a coherent Ramsey phase reference can in principle access the mean). A weak-lapse experiment is such a fractional-time perturbation only if the clock-metric interaction is physically supplied. This explicitly identifies the missing empirical datum: calibrated clock-rate response to geometry, not the count of discrete exchanges by itself. A universal coupling H_coord=N_lapse H_proper would make its lapse derivative supply proper energy, but that is an additional physical law, not something derived from the cyclic records here. Reconstructing the Einstein source/constraint dynamics would still require reciprocity and local stress response.

## 6. Verification

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python novel.py. The exact integer generating-polynomial dynamic program covers 160 bank cases (q=2..5, 1..20 physical registers, several tick counts). Twenty direct small-bank optimal clock/data isometries and 200 random alternative code isometries verify orthogonality, periodicity and the sharp mean-energy extremizer. Six fixed-total-energy constructions verify all joint slice Gram matrices and both local marginals (max local error <8.4e-17, joint orthogonality <8.5e-16). The conditional local qutrit-data clock verifies selected Kraus isometry/normalization residual 2.23e-16. Sixteen grounded energy alias controls verify identical integer-step unitary, unbounded analytic mean excitation, and the fractional-time echo variance. Matrix residual checks are numerical; all dimension counts and energy level choices are exact integers and the bounds follow from the Fourier and spectral arguments. No observed gravity, astrophysical mass, dynamic source law or full TOE is claimed.
