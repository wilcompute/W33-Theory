# Fast channels, bounded flux and protected selection

This pass follows the five tests in [the preceding packet](../relay_ising_and_burst_parity/README.md). The baseline also includes [the parallel gauge-transport and clock packet](../../gauge_transport_clock_20261207/README.md) and [its reconciliation](../../gauge_transport_clock_20261207/RECONCILIATION.md). Source assumptions and independent verifiers are below. This is not full CI or a completed interacting field theory.

## 1. A separate channel can carry the mass hierarchy, but not for free

In dimensionless lattice units, consider a local free 3D Wilson–Dirac control
\[
H(k)=\beta\otimes B(k)+v\sum_{i=1}^3\alpha_i\sin k_i\otimes P_f,\quad
B=\Lambda|b\rangle\langle b|+\delta|s\rangle\langle s|
   +r\sum_i(1-\cos k_i)P_f.
\]
The orthonormal flavor vectors \(b,s\) define heavy and light channels, respectively, and \(P_f\) projects onto the bare fast flavor. Let \(\eta=\langle s|P_f|s\rangle\) with \(0<\eta<1\). The free pole at the origin has mass \(\delta\), slow-probe weight \(1-\eta\), and limiting speed \(v\eta\) as \(\delta\to0\). Degenerate first-order perturbation theory in the light subspace yields the velocity exactly at \(\delta=0\). The derivative of the signed light mass under an independent perturbation \(+\epsilon P_f\) is exactly \(\eta\) at zero momentum. Thus the fast channel creates *both* the speed and the sensitivity to independently shifting its mass.

After choosing the Dirac direction along the sine vector, the positive energies are the two singular values of \(B+i v|\sin k|P_f\), each with multiplicity two. At \(\delta=0\) and any nonzero momentum, \(B\) is strictly positive because \(b\) and the fast flavor span the two-dimensional space. The singular pencil has no kernel there: its real quadratic form is \(B\). The heavy singular value is always at least \(\Lambda\) by evaluating the real expectation on \(b\). The single light Dirac point is therefore not a doubler or a second light pole nearby. The replay at \(v=1.6,\eta=.25,\Lambda=1.25\) gives three directional speeds within \(5\times10^{-9}\) of 0.4, slow residue .75, and the lightest of the other seven zone corners at .17690375. Using a tiny mass from a relay is possible *as a supplied parameter*: it does not derive a microscopic coupling of the relay's many-body doublet to a Dirac field.

**Converse.** Suppose instead that the zero-momentum mass matrix has an independent positive fast-channel floor, \(B(0)\succeq MP_f\), and that the limiting kinetic vertex in direction \(i\) acts solely in the fast block with norm bounded by \(v\). For a normalized light flavor with mass \(\delta\), \(\delta\ge M\eta\), whereas the compressed limiting kinetic slope is bounded by \(v\eta\). Therefore the linear velocity of an emerging light cone is bounded by \(v\delta/M\). The same projection argument applies with a degenerate light space by bounding the norm of the projector compressed to that space. The converse is not a no-go for off-diagonal kinetic terms or an indefinite mass matrix. The positive rank-one shared mass avoids the *separately* positive fast cost through destructive interference in flavor space. Protecting its alignment is an independent question, not answered by the free Wilson construction. For context: [Kaplan's lattice/domain-wall benchmark](https://doi.org/10.1016/0370-2693(92)91112-M).

## 2. Bounded link dimensions require a distributed source

[Relay proof and replay](relay/README.md). A sharp Gauss cut obstruction for point \(A\) survives any time evolution between the same physical flux endpoints. Encode the charge instead on a degree-three ladder with independently hard-core rungs and one retained source unit. Only two integer electric states are needed on each rung. With a supplied alignment penalty (and pinned rail flux), the transition order becomes \(k-1\) rather than \(k(k-1)/2\). The weighted-tree coefficient follows by factoring an integral over relative flip times. An exact open-Ising reduction certifies an isolated exponentially small doublet at fixed hopping with a uniform hard gap.

## 3. A mixed metric susceptibility goes beyond the flat generator

[Lapse and strain proof and replay](lapse/README.md). Two covariant actions can give identical flat scalar evolution and identical first metric-source variations. A supplied \(F(\phi)R^2\) term nevertheless changes the mixed response of a nonuniform lapse and spatial strain. The source rectangle is a *symmetric* susceptibility, not a Berry or time-loop holonomy. A second shear response separates \(R^2\) from Ricci-squared. This compares off-shell metric sources, not complete graviton S-matrices.

## 4. Single-boundary compact gauge control

[Compact wheel proof and replay](chiral/README.md). A continuous, symmetric, compact equal-flux extension onto a wheel is obstructed by an integer degree equation. Quantum dynamics can avoid choosing a classical extension, by spreading the flux in the Hilbert space. In the guarded reciprocal qutrit wheel this yields extra modes, quadratic dispersion and zero isolated local pole weight in the large-wheel limit. It is a gauge-side negative control, not an interacting Weyl simulation or an exclusion of more general single-boundary regulators.

## 5. Physical readout faults defeat ideal pair checks

[Factory protocol and replay](faults/README.md). The preceding ideal pair classifier has no zero-syndrome malignant pair in its tested set, but its minimum nonzero syndrome weight is one. The new replay produces exact readout witnesses and quantifies the overhead of repeating the current checks rather than changing the check basis. Five independently measured check products give an optimal linear distance-three appendix to the specific 24-bit record, replacing 48 additional repeat measurements. This is not a circuit-level noise threshold.

## Extra. A local Pascal/Fano selector with an exact connectivity threshold

Give every possible triple in the seven-point set a red bit and a blue bit. For each unordered pair of vertices impose a unit quadratic penalty \((n_e-1)^2\) separately for each color, with \(n_e\) the number of selected triples of that color that contain \(e\). Add one for every triple present in both colors. This uses pair incidence and the color overlap only; each pair term involves five bits, and its square expands into one- and two-bit terms. Its zero configurations are exactly the 240 ordered disjoint Fano pairs, not selected by inserting their labels.

The replay recovers the 30 exact covers and divides them into two 15-sets by the parity of a labeling permutation. Disjointness is bipartite, with a 15-by-15 incidence block \(A\) satisfying \(AA^\mathsf{T}=4I+4J\). The disjointness spectrum is \(\pm8\) and \(\pm2\) (multiplicity 14 each for the latter). Keeping one color fixed permits a width-12 move; no two different legal states are closer. At width 12 the state graph is two copies of the line graph of this bipartite graph, with 120 states per component and spectrum \(14^1,8^{14},4^{14},(-2)^{91}\) per component. Both components encode the same uncolored tori, but with opposite assignments of colors to the two parity classes. A width-16 change is the first support size joining the components and yields a connected degree-42 graph.

A separate minimax enumeration of all shortest bit-flip histories over the four stabilizer orbits gives a barrier of 6 for width 12 and only 5 for width 16, in the native penalty units. Thus perturbative order counts how many updates are needed, while peak barrier counts how costly the worst intermediate update is; these order the same two routes differently. The barrier reported here is restricted to shortest histories, not all longer paths. Prior Fano-pair combinatorics: [Finashin](https://www.mathnet.ru/eng/im8015); torus family context: [Ceballos–Doolittle](https://arxiv.org/abs/2307.11859). 

## Reproduce

Python 3 with NumPy/SciPy for the free channel and relay. From repo root, run each subdirectory replay with Python; the factory replay takes the repository root as its first argument. Frozen outputs sit beside their scripts. The exact top-level selector is included in core/replay.py.
