# Moving neutral matter on an extended gauge chain, and an isolated quartet dispersion

The preceding two-cell full strong-Wen exterior operator established a genuine reciprocal gauge response and direct neutral quartet transfer coefficient. This pass separates two distinct goals: actual multi-cell dynamics with all retained local conversion/diagonal terms, and an analytically controlled long-ring propagating quartet band. The second purposely freezes other interactions to identify the isolated composite mechanism; it is not the complete conversion-active matter model.

## 1. Actual three-cell gauge dynamics, not a sequence of independent local conversions

Start with the full 1024-dimensional local H4 derived in the previous packet from the exact strong-Wen endpoint, where the physical atom–Schmidt environment excitation energies are 4K and 8K. Reconstruct it from physical CAR V² paths, including folded and diagonal terms, and independently verify the previous local quartet probability 0.800679835568455. To make an actual three-cell many-body calculation tractable retain the three complete spinful flavors (-5,-1,+7). Freeze the other two by local occupancy projection (obtainable as the large positive inactive-mode penalty limit on a finite system). This is a supplied truncation; all entries of H4 allowed within the projected 64-dimensional local Fock space are retained. In particular the neutral quartet (-5,-1,-1,+7) remains active, including opposite spin channels. The retained charges alone have sum 1 and cubic sum 217, so they do **not** constitute an anomaly-free standalone Weyl multiplet. They are a local vectorlike lattice transport control, not a candidate chiral continuum. The original full five-charge multiplet remains anomaly-free at the linear and cubic perturbative level.

Take the open three-cell chain. Gauge covariance attaches U_j^q to each charge-q single-fermion transfer across bond j. In the physical neutral sector Gauss fixes E12=Q1 and E23=Q1+Q2=-Q3. All shifts change the appropriate link flux by the transported signed charge. After exact elimination of the two electric registers, the Hamiltonian is

 H=sum_x H4(x)-t sum_bond T_bond + kappa (Q1²+(Q1+Q2)²).

Here T includes the actual fermionic hopping signs. We do not separately fix each cell charge, since that would remove the charged intermediate states and genuine electric response. The total-neutral Sz=0 sector has 2946 states. As earlier, the model corresponds to the slow moving bath limit when exterior hopping and electric energy scale with the strong-Wen fourth-order induced local scale h⁴/K³; it does not describe arbitrary fast bath hopping with those fixed local coefficients.

The initial left quartet is the normalized quartet component of the local projected operator acting on vacuum; middle and right are vacuum. Compare with an initial all-vacuum state, keeping the right and middle initial states identical. Both are gauge neutral. Evolve each under the exact finite many-body Hamiltonian. Define operational transport through total variation distance of the full local occupation distribution for the two preparations. Local quartets can be created in situ, so a right quartet probability by itself is not a transport signal. The controlled comparison measures influence of the left preparation on the far-right local observable.

In units of the dominant local quartet coupling .0625, compute 81 time samples through tau=16 for each (t,kappa) choice. Results:

 t/scale  kappa/scale   max middle TV   max far TV   max far E²
 0          0             <6e-14         <5e-14        0
 .1         0              .04036         .003988       .242346
 .1         .1             .03160         .002189       .021736
 .4         0              .36868         .181244       6.750638
 .4         .1             .40888         .221471       .604591
 .4         .5             .46746         .184228       .146464
 1          .1             .43460         .478376       4.136578

The nonzero far-end effect is an actual propagated influence across two gauge links, not a local conversion artifact. At t=.4 increasing electric penalty from zero to .5 reduces the far-bond field fluctuation by a factor about46 while retaining nearly the same maximum occupation distinguishability. The readout need not be monotone in kappa; the electric fluctuation and the coherent information transfer are different observables. This is finite three-cell evidence, not a proved infinite-chain ballistic signal or evidence of a physical force constant.

## 2. An analytically isolated propagating neutral quartet

The previous pure electric-path result gave a direct coefficient t^4/kappa^3 times a rational sum. Now place exactly one particle in each of four labeled spin/flavor modes on a ring of L sites, retaining only the number-conserving pure hopping and actual local H4 **diagonal** energy D(pattern) for these four modes. All other modes and all onsite number/flavor conversion terms are frozen in this comparator; the three-cell calculation above does not freeze conversion. The point of the band calculation is to isolate and control propagation of a single composite, not claim that the full H4 dynamically selects these four particle labels.

Take a minimal neutral quartet with sum charges zero and no proper nonempty subset neutral. With all electric fields zero, Gauss forces the four particles to occupy a common site: every proper split produces at least one nonzero electric field. Thus the zero-field quartet manifold has dimension L. All L positions have identical onsite energy D(full)+(L-1)D(empty). Fix the reference zero-winding field. A separated configuration has at least kappa electric excitation (integer flux), whereas its diagonal local-energy detuning depends only on the set partition of the four labeled particles. There are exactly 14 nontrivial partitions. The code evaluates all of them using the actual H4 diagonal; both quartet choices have minimum detuning .06250000000001 and maximum .21875000000002 (consistent with 1/16 and 7/32, numerical rather than exact interval certification). Thus the computed diagonal favors the coincident quartet, not partitioning. If all shifts are nonnegative, the bare band gap to separated states is at least kappa; more generally it is bounded below by kappa plus the minimum detuning when positive. Pure hopping norm on this fixed four-particle ring is <=8|t| independent of L (each single-particle hopping adjacency has norm <=2). Hence the composite band is isolated by min-max for sufficiently small t relative to this gap, uniformly in ring length. Nonzero uniform winding costs at least L*kappa when all particles coincide; winding loops need at least L hops and are absent through fourth order for L>=6. This is the supplied periodic-ring gauge comparator, not the open-chain gauge experiment.

For a subset S transported one step toward a neighboring empty site, its exact virtual denominator relative to the quartet manifold is

 Delta(S)=kappa [sum_(j in S)q_j]^2
           +D(S)+D(S^c)-D(full)-D(empty).

The complete leading direct nearest-neighbor amplitude is

 J=t^4 sum_(pi in S4) [Delta({pi1}) Delta({pi1,pi2}) Delta({pi1,pi2,pi3})]^-1.

All 24 directed shortest histories contribute with the same CAR sign because the four distinct hopping bilinears commute. Every proper intermediate subset has nonzero charge, so no direct first-, second- or third-order quartet transport is possible. Fourth-order folded contributions are diagonal in the position manifold since second-order returns cannot move the quartet. Second-order diagonal shift equals -2t² sum_i 1/Delta({i}) on a periodic chain: the coordination number two makes it a scalar, not a position-dependent pinning energy. All other fourth-order diagonal processes are also translation-invariant and therefore scalar within this manifold. Fourth-order next-nearest-neighbor transfer is impossible, since displacing all four particles by two links takes at least eight hops.

Consequently the leading quartet band has dispersion

 E(k)=E_0+delta E_2+delta E_4 -2 J cos(k)+higher orders,

with the fourth-order scalar delta E_4 unnecessary for bandwidth or velocity. Up to a uniform sign convention for the composite basis, the direct coefficient is negative in the Hamiltonian. The maximum group speed in lattice units is 2|J| and bandwidth is 4|J|. The finite-ring isolated band is protected by the electric gap; this protection slows propagation to fourth order, rather than eliminating it. This is a reciprocal even-in-k nonrelativistic band, not a chiral dispersion or a derivation of physical mass. The small-t expansion is justified for the fixed four-particle model by the uniform norm/gap separation, not for a finite-density many-body thermodynamic phase. On even L>=6 rings closed odd-order hopping paths are absent by sublattice parity; higher-order corrections can change the dispersion but do not change the leading coefficient.

## 3. Actual onsite detuning does not remove the large transport hierarchy

Using the **actual generated diagonal** D values, at kappa=10 the two direct coefficients J/t⁴ are respectively

 (-9,-5,+7,+7): 1.99155982125e-6,
 (-5,-1,-1,+7): 1.74588992155e-4.

Their ratio is about87.7. At kappa=100 the scaled kappa³ J/t⁴ coefficients are .00199951368 and .177942877, approaching the preceding rational pure-electric constants .002000401067 and .178321995465. At kappa=.1 the scaled coefficients are .00136990926 and .04606538409, showing that the actual diagonal interactions substantially affect the hierarchy at weaker electric penalty. All tested direct-path denominators remain positive. The generated onsite diagonal contributions thus do not spoil the electric path hierarchy in the strong-recovery regime, but neither can they simply be neglected at arbitrary coupling.

The pure-electric limit bands at L=6,10,18,34 were independently diagonalized and compared to the cosine dispersion to <1e-15. For kappa=10,t=.1 their bare direct J coefficients are 2.00040107e-10 and 1.78321995e-8; velocities and widths differ by ~89.1. The onsite-dressed coefficient discussed above is a refinement of those pure-electric matrices, not a separate full lattice diagonalization. This model gives a precise geometry/charge-recovery mechanism for distinct composite *kinetic scales*, rather than independently inputting each bandwidth. It does not establish a rest mass or relativistic effective dispersion.

## 4. Scope and replay

Primary context: https://arxiv.org/abs/1105.0675 (finite gapped SW perturbation), https://arxiv.org/abs/1905.00652 (open-link Gauss elimination), https://arxiv.org/abs/hep-lat/0004016 (strong coupling and lattice chiral difficulties), https://arxiv.org/abs/2505.20436 (interacting mirror constraints). The previous full local H4 and two-cell motion packets are the baseline. New here are actual propagation across two gauge links with neutral conversion retained, exact dressed denominators and partition gap analysis, and arbitrary-length isolated composite dispersion with scalar second-order shift by translation symmetry. The conversion-active three-cell model is not the isolated pure quartet band. In an actual anomaly-compatible chiral interface all five flavors, mirror and physical walls, full reciprocal gauge dynamics, any topology-induced interactions and all allowed interconversion processes must remain present. None of those continuum requirements follow from this toy composite dispersion.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Standalone CAR local H4, 7 time-dependent three-cell comparisons, 8 leading-band diagonalizations, 8 onsite-dressed coefficient controls, 28 partition detuning checks. Numerical propagation controls include both preparations, normalization and uncoupled far-null checks. No physical mass, continuum anomaly matching, or full TOE is claimed.
