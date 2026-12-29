# Interacting carry clocks, reciprocal gearing, and a three-dimensional optical relative reference

Intake: [Life v0.10/carry clock](https://github.com/wilcompute/W33-Theory/commit/a60797526f0bc1e82c9fbe368b0b1ff23e741987). Its reversible carry cycle supplies a finite counter with autonomous compensation but does not calibrate two interacting counters. Related primary experimental/theoretical context: [Roulet and Bruder, quantum synchronization and entanglement generation](https://arxiv.org/abs/1806.09878); their open self-sustained oscillator setting is distinct from our closed reversible Hamiltonians.

## 1. Reciprocal phase interaction induces a gear transition

Let clocks A,B have reversible counter states i∈Z_p,j∈Z_q. Both local tick generators are shifts S_p,S_q. Supply a reciprocal phase-comparison energy with no external schedule:

    H=Δ(1−P)−J_A(S_p+S_p†)−J_B(S_q+S_q†)
    P=Σ_(i/p=j/q mod 1) |i,j><i,j|.

Each shift acts on one local counter, and P is a two-counter interaction symmetric under interchanging the clocks (and their sizes/couplings). This is a finite local pair control with a supplied sharp phase penalty, not a derivation of the penalty from W33. The Hamiltonian is Hermitian, and the coupling is reciprocal: no prescribed leader, observer or chosen direction. A direct tick of one clock usually violates the lock condition and costs Δ.

Write d=gcd(p,q), p=da, q=db. The exact lock configurations are (aℓ,bℓ), ℓ∈Z_d. Only d common phases exist. If d≥3, an adjacent pair of locked configurations has shortest elementary hopping length a+b, with unique positive directions and C(a+b,a) monotone paths. No intermediate configuration on such a path is locked: coprimality of a,b excludes equality of their fractional progress before both finish. At small hopping relative to Δ the reciprocal model therefore induces a coherent joint gear transition, rather than inserting a simultaneous gear operator into the microscopic rule.

Proof of the leading matrix element: let Q=1−P. In the usual energy-dependent block elimination, the first off-diagonal term in P-space is −P H Q (QHQ−E)^(-1) Q H P. Expand this resolvent at E=O(J²/Δ) on the gapped Q subspace. The shortest paths have exactly a A-ticks and b B-ticks through a+b−1 denominators equal to Δ at zeroth order; each path has coefficient −J_A^a J_B^b/Δ^(a+b−1). The sign is negative independently of path length (a consequence of −J nearest hopping). Hence the total coefficient is

    − C(a+b,a) J_A^a J_B^b / Δ^(a+b−1) + higher orders.

The common translation by (a,b) ensures identical diagonal energy corrections and identical nearest-gear amplitudes; at d≥3 farther distinct nonadjacent lock states are higher order. For d=2 different shortest winding signs may coincide, so the coefficient formula above is not asserted for that case. For d=1 the lock subspace has one state: strong equality penalty alone produces no low-energy multistate clock, though virtual windings may still return to that state.

Example p=6,q=9, d=3: A must make two local ticks while B makes three. Equal J yields leading effective symmetric three-cycle hopping −10 J^5/Δ^4, hence a ground–first gap 30 J^5/Δ^4+O(J^6/Δ^5). With Δ=1, numerical exact-Hamiltonian diagonalizations yield gap/(30 J^5)=1.0000151,1.0000514,1.0000617,.9995104 at J=.020,.035,.050,.080, and the fourth eigenvalue stays above .5. This is an interacting coherent clock motion with a genuine perturbative calibration ratio, not an externally scheduled pair of tick sequences. Its exact finite ground state is stationary; actual coherent wave packets tunnel in either direction. No unidirectional rate, dissipative attractor, or irreversible event record follows from the ground gap.

For the actual prior carry periods p(m)=m³+1: p(2)=9 and p(3)=28 have gcd=1, so exact strong-locking collapses the accessible low-energy counter to one phase. p(2)=9 and p(5)=126 have nine common phases but an adjacent transition needs 1+14=15 local hops; p(3)=28 and p(5)=126 have 14 common phases and require 2+9=11 local hops per gear step. Increasing counter accuracy need not make reciprocal synchronization faster. Equal fractional phase advance in two different clocks means unequal raw tick counts, in the ratio p:q. Their transport distances per complete winding D(m)=m³−m also differ. This supplies a concrete falsifier of equating every uncalibrated local event count to the same time and speed merely because a reciprocal coupling was introduced. A softer comparator may admit approximate locking at more phases; it is not excluded by the sharp comparator test.

## 2. Two optical modes: a qutrit relative reference, not two clocks

Take a physical two-mode, fixed total photon number N=2 system. Its occupation basis |0,2>, |1,1>, |2,0> is a qutrit. It realizes the spin-one Schwinger representation J_z=(n_A−n_B)/2, J_x=(a†b+b†a)/2. A reciprocal beam splitter plus detuning gives H=δ J_z−2J J_x. Spin rotation gives exact energies −ω,0,+ω, ω=sqrt(δ²+4J²). The unique ground has amplitudes (p_B,sqrt(2 p_A p_B),p_A), p_A=(1−δ/ω)/2 and p_B=1−p_A.

The normalized relative phase coherence is V=2|<a†b>|/N=2J/ω, so sufficiently large reciprocal J protects relative coherence against detuning. At zero detuning V=1 and the occupation probabilities (1/4,1/2,1/4) give entanglement entropy 1.5 bits between the optical modes. Yet each local mode's reduced state is exactly diagonal in photon number, <a>=<b>=0, and global optical phase acts only as a scalar in the fixed-N sector. This is a relative reference, not two independent absolute phase oscillators. If using a single photon instead, the exactly two-mode fixed-N sector has dimension 2, not 3. One photon in three modes has dimension 3, but is only abstractly isomorphic to the spin-one space here; the mode occupations and operations differ. W33 qutrit data is not, by its dimension alone, a physical pair of independent clock tensor factors. An operational temporal correlation or self-entanglement claim needs explicit sequential preparations and measurements; the fixed-N relative-state result does not identify temporal intervals with separate subsystems.

This optical example gives a reciprocal interaction which selects coherent relative phase in its unique ground, including an exact detuning susceptibility. Closed finite unitary evolution itself does not make that ground an attractor: distances between states are preserved, and finite spectra imply recurrences rather than convergence from arbitrary preparations. There is no spontaneous classical limit-cycle clock or time arrow derived from entanglement alone. An additional preparation, environment, or relational readout law is needed.

Replay in Node.js: exact lock counts, minimal path counts, full real symmetric Jacobi diagonalization of the 54-state clock Hamiltonian, and the analytic optical ground vector and visibility residuals. No full hardware or gravity claim.


