# Full anomaly-free flavor recovery chain and neutral fermionic triple transport

The preceding exact three-cell transport model used a tractable three-flavor subset whose chiral charge anomalies would not cancel. Here retain all five spinful flavors and use a controlled strong-electric recovery limit rather than deleting matter species. A new result emerges: the local neutral sector contains odd fermion parity states, and the gauge exchange generates **third-order neutral fermionic particle-hole composite transport** in addition to earlier fourth-order bosonic quartet motion.

## 1. All five charges retained in a controlled strong-electric chain

The full local exterior H4, obtained from the strong physical Wen endpoint via the actual V² CAR contraction, has 1024-dimensional Fock space. It commutes with total charge and spin. Its 50-dimensional local neutral charge subspace includes both even and odd fermion parity and every spin projection. The full three-cell globally neutral total Sz=0 sector would contain 3,313,414 states. At zero electric field every cell is separately neutral, leaving 14,560 states in the same total Sz=0 sector. The reduction retains all charges (-9,-5,-1,7,8), whose sum and cubic sum vanish, as well as their full spin doublets; no active flavor is removed. This is not a chiral theory or an anomaly-inflow calculation: the finite open lattice is a vectorlike gauge comparator, and the local strong-electric projection excludes freely propagating charged matter at leading order.

For the open chain impose exact Gauss law E_j=sum_(i<=j)Q_i, with neutral boundary conditions. Let D=sum_j E_j², P the projector onto every link E=0, Q=I-P. The complete moving exterior model is

 H=kappa D -t V + B,  B=sum H4(x),

where V is the sum of genuine fermionic nearest-neighbor gauge hopping terms. In the exact Gauss basis these are matter hopping with actual CAR signs and corresponding electric shifts. B preserves each site's charge, so has no P-Q matrix elements. Every individual hop changes one electric link by a nonzero charge, and PVP=0.

Use the strong-electric scaling J=t²/kappa fixed, epsilon=t/kappa ->0. The bare complement gap of D is >=1. For finite chain length the rescaled perturbation has bounded norm epsilon||V||+||B||/kappa, permitting standard degenerate Schrieffer-Wolff expansion (https://arxiv.org/abs/1105.0675). Through third order the effective operator is

 H_eff = PBP + J M2 + J epsilon M3 + O(J epsilon²+||B|| epsilon²),

 M2= -P V Q D^-1 Q V P,
 M3= -P V Q D^-1 Q V Q D^-1 Q V P.

The signs correspond to original -t V. Second order must return the same link to zero flux and hence uses the same absolute charge with reverse direction; there are no opposite charge flavors in the supplied q set. This preserves each cell's parity and flavor occupation counts during the bond operation, although it allows spin exchange. Third order also must use a single bond: on an open chain three hops across more than one link leave at least one link with exactly one nonzero shift. Thus both M2 and M3 are sums of genuine two-cell bond operators, not an uncontrolled factorization of a many-body denominator. No distant simultaneous hop terms occur through third order. The asymptotic expansion is justified for fixed finite volume, and no finite-density thermodynamic error bound is asserted here.

## 2. Exact bond generator and forces-as-recovery interpretation

Enumerate all 2500 pairs of locally neutral Fock occupations across all spin sectors, and every possible two- or three-hop history. Complete M2 contains 20,052 returning histories and 6226 nonzero matrix elements. Complete M3 contains 12,288 returning histories and 2048 nonzero matrix elements. Both are Hermitian and commute with the complete two-cell spin raising operator, hence preserve full spin covariance. M2 is negative semidefinite by its resolvent form. The code verifies commutation of M2 with either local parity, and anticommutation of M3 with one local parity (therefore preserving total parity). The maximal absolute M3 entry is .07270408163265304.

There is a concrete recovery-energy relation. In the properly dressed low manifold where the leading high-component is (t/kappa) D_Q^-1 QVP, the induced electric energy satisfies, in expectation for a normalized low state psi,

 kappa <D> = (t²/kappa) <psi|P V Q D^-1 Q V P|psi> + o(1)
           = -J <psi|M2|psi> + o(1).

Thus in the strong-electric scaling the probability outside Gauss-zero-link configurations tends to zero while the induced coherent interaction and virtual electric energy remain finite. Gauge invariance itself is exact at **every** stage (matter charge and link flux change together); this is suppression of nonzero electric **flux**, not violation of Gauss law. The relation explains concretely how a constraint-energy/recovery penalty can mediate a finite interaction through virtual exchange, without a separate hand-chosen force operator. It does not derive the physical electromagnetic coupling, real-world strong/weak forces, or identify gauge redundancy with quantum error correction.

## 3. Actual all-flavor extended chain dynamics

Use the full projected local H4 and embed all M2/M3 bond entries in the 14,560-dimensional three-cell total Sz=0 sector. No separate restriction to spin singlets or fixed individual flavor population is imposed. The initial left quartet is the normalized neutral four-particle component of the genuine H4 acting on vacuum; compare with all-vacuum preparation, keeping middle and right initial states identical. For each control evolve both under the defined effective Hamiltonian and compute the local occupation-distribution total variation (TV), a gauge-invariant witness of actual left preparation influence rather than local creation at the right.

In units of the strongest local conversion scale .0625, the maximum far-site occupation TV over 61 times tau=0..12 is

 J/scale   epsilon   far TV
 0          0       3.97e-14
 .05        0       .0006629064
 .2         0       .0187220290
 .5         0       .1238388072
 1          0       .1228873281
 .2         .02     .0187220278
 .5         .02     .1238389666.

All local parity states remained even for epsilon=0, as initial states and M2/local H4 are parity-even on each site. For finite epsilon third-order M3 permits local odd-parity states: maximum left odd occupation probabilities were 5.2868e-8 and 4.47091e-7 in the last two controls, respectively. These small values are direct coherent conversion in the controlled effective chain, not a full finite-kappa microscopic simulation. Far-site signal in the strict epsilon=0 limit occurs through neutral intercell interactions without charge transport or odd parity transfer. This is a more precise distinction between interaction/information propagation and actual transport of charged particles. At finite epsilon, higher-order corrections remain to be included.

## 4. Neutral odd composite: cubic-order parity transport

Unlike the previously studied quartet where parity is even, the full five-flavor model has signed particle-hole charge triples

 (-9,+8,+1), (+8,-7,-1).

Here +1 denotes a hole of the q=-1 flavor when it participates that way, and -7 a hole of q=+7. The three signed charges sum to zero; all individual and pair sums are nonzero. Three disjoint mode-transfer bilinears on the same link commute and their six chronological orders add with the same CAR sign. The leading pure-electric transfer magnitude for such a triple is

 (t³/kappa²) C3(q),  C3(q)=sum_(pi in S3) [q_pi1²(q_pi1+q_pi2)²]^-1
                         =2 sum_(i<j) 1/(q_i² q_j²).

The exact coefficients are 73/1296=.05632716049 and 57/784=.07270408163, respectively. The second is independently the largest complete M3 matrix element in the exhaustive CAR bond census. These processes move a gauge-neutral fermion-parity excitation, not a net electric charge; they are allowed in the all-flavor system where zero local charge does not enforce even local fermion parity. This is structurally distinct from the bosonic fourth-order quartet and one order faster in hopping. The idea resembles strong-coupling composite transport in gauge theories (e.g. https://arxiv.org/abs/hep-lat/0211018), but our explicitly Abelian charge arithmetic is not SU(3) baryons or a physical neutrino.

## 5. Isolated odd-composite propagating band with generated diagonal terms

As an independent single-composite control, freeze spectator occupations to a translation-identical neutral even background at every site. Select three specific spin-resolved modes with the signed charge changes above and fix exactly one particle excitation for each addition mode and one hole excitation for each removal mode. Freeze other interactions except the **actual generated local H4 diagonal**, taken from the full physical microscopic endpoint. This is an artificial number-conserving single-composite sector, not a projection justified for the full conversion-active chain. In the zero-electric manifold all three excitations must occupy the same site because no proper subset is neutral. Their composite changes local fermion parity from even to odd, and clockwise or anticlockwise transfer can preserve neutral charge.

The code exhaustively finds four even neutral backgrounds for each selected spin-resolved triple. For representative backgrounds encoded as binary occupation integers 116 and 202, their composite occupations 357 and 410 are odd neutral. Over all partitions of the triple, the minimum local diagonal detunings relative to the coincident state are -1/32 and approximately zero, respectively; hence the electric energy stabilizes separated intermediate states once kappa>1/32 (numerical diagonal evaluation, no interval certification). The exact diagonal-corrected virtual denominator is Delta(S)=kappa q(S)² + D(B xor S)+D(C xor S)-D(B)-D(C), where B is background and C coincident composite occupation. The leading hopping magnitude is J3=t³ sum_(pi)1/[Delta({pi1})Delta({pi1,pi2})]. Second-order return shifts the whole position manifold uniformly by translation symmetry on a periodic ring, and no position-changing transition occurs before third order. At t small relative to the electric gap the fixed three-excitation hopping norm is <=6|t| independent of ring length, providing a uniform band separation from split charge configurations in this isolated comparator.

At kappa=10 the dressed coefficients J3/t³ are .0005649903504 and .0007247802375. At kappa=100, kappa² times these approach the pure-electric limits .05634429956 and .07268141229, respectively. The bandwidth is 4|J3| and maximum group speed 2|J3| in lattice units, with reciprocal leading dispersion -2J3 cos(k) up to scalar shifts and a hopping sign convention. The code diagonalizes the leading band on an 18-site ring. This is a controlled cubic kinetic scale for an odd composite in a supplied single-excitation sector; it does not establish a relativistic fermion, chiral Weyl cone, spin-statistics continuum, or its stability against the full onsite flavor conversion and opposite-wall degrees of freedom.

## 6. Replay and open physics

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Full endpoint CAR local H4, 2500 locally neutral bond inputs, exhaustive second/third returning histories, 14,560-state full-flavor effective 3-cell sector, seven comparison evolutions, six dressed odd-composite band cases. All asserted Hermiticity, charge conservation, spin covariance, local parity and time-normalization checks pass. Related primary context: https://arxiv.org/abs/1105.0675 (SW), https://arxiv.org/abs/hep-lat/0211018 (strong-coupling composite transport), https://arxiv.org/abs/2505.20436 (mirror-decoupling constraints). Prior project packets established fourth-order neutral conversion, full local H4 and truncated-flavor transport; the present reduction restores every flavor and resolves leading neutral bond interactions and odd parity transport. A genuine anomaly-compatible chiral interface still requires both boundaries, dynamical gauge fields beyond electric links, gapless photon, chiral spectral flow and proof that mirror modes do not relocate. This model does not meet those continuum conditions.
