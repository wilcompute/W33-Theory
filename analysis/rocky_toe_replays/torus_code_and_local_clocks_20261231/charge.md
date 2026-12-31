# Autonomous detuning: an exact long-time resonance, an annealing no-go, and uniform local protection

This extends prior [Jan01d charge transport](https://github.com/wilcompute/W33-Theory/blob/43e8c0aa1292a340e89f8a4820bbcd0fe0f98349/analysis/rocky_toe_replays/tetrahedral_winding_and_exchange_20261231/charge.md). That work supplied two distinct incommensurate cell scales and compensating link batteries: the finite two-cell harmonic shell uniquely identifies both local Gauss vectors. The question here is whether repeating or allowing those scales to self-select can protect an extended system without assigning a distinct irrational frequency to every site. The answer is negative for a simple linear detuning recurrence, but the same local *pair energy* can select relative orientation and protect charge balance in a different encoding.

Repository archaeology also identifies a prior actual positive exchange penalty for screened ternary clocks ([shared_exchange_geometry/clock.md](https://github.com/wilcompute/W33-Theory/blob/645fbf9888623a1affe13a1f291adaf71436180b/analysis/rocky_toe_replays/shared_exchange_geometry_20261231/clock.md)) and prior hard/soft Gauss penalty analyses. Thus a positive Gauss energy is not itself a new result. The new content is the explicit connected coherent failure of periodic detuning, the general annealed-tag obstruction, and uniform dynamical bounds on the replacement local port-balance model.

## 1. A two-hop failure of repeating detuning

Keep one matter excitation of the prior triplet charge q_C=-2, with the doublet charge q_W=+3 available as an incorrect link label. On an open chain of n sites, give every link a three-state battery |0>, |C>, |W>. The physical Hamiltonian permits nearest-neighbor hopping with the respective link raising operator |C><0| or |W><0| and its adjoint. Correct amplitude g; incorrect amplitude eg with e=.35. All primitives are time independent. Start at the left endpoint with empty batteries. On this initial connected component, every link behind the particle is in C or W and every link ahead is empty, so the entire exact reachable basis is a binary prefix tree of 2^n-1 words, including the empty word. There is no path projection in time evolution. The chosen finite three-state battery forbids further raising of an occupied link; this comparator is not the prior nine-state oscillator battery.

Write r_j=1 if crossed link j is W, and r_j=0 otherwise, including uncrossed links. The local normalized charge defect is

    G_j = r_j-r_(j-1), with r_-1=r_(n-1)=0.

The actual hypercharge defect is 5G_j. The linear charge budget detuning is H_det=Δ sum_j c_j G_j, with c_j=(-1)^j/2. This arises algebraically from repeated alternating matter scales plus their compensating batteries, so that correctly labeled hops preserve each defect and cost zero detuning. Every individual wrong hop costs magnitude Δ. But consecutive incorrect hops cancel: with three sites and both crossed links W, the dipole has charge +5 at site 0 and -5 at site 2, of equal detuning weight. More generally any equal-sublattice endpoints connected by consecutive wrong shifts have zero net linear energy. The periodic sequence encodes a few global sums, not every individual Gauss label.

The full n=3 basis is R,C,W,CC,CW,WC,WW. Their unperturbed energies respectively are 0,0,Δ,0,-Δ,Δ,0. The order-g physical cluster R,C,CC has zero-energy eigenvector z=(R-CC)/sqrt(2), while WW is another zero mode. Eliminating the off-resonant states to second order in g/Δ gives the effective matrix on (z,WW):

    -(e²g²/Δ) [[1/2, 1/sqrt(2)],
               [1/sqrt(2), 1]] + O(g³/Δ²).

There is one intermediate W for R↔WW; the CW and WC virtual states cannot connect these zero modes at second order. The nonzero spectral splitting is 3e²g²/(2Δ). The initial state R has weight 1/2 in z and no direct WW component. Contributions from the two order-g nonzero eigenvalues to WW vanish in the limit g/Δ→0, so the WW probability at the nominal resonant half-period t*=π/(1.5e²g²/Δ) tends to **4/9**, not zero. This scaling follows finite-dimensional degenerate perturbation theory at two separated scales; the neglected O(g³) energy errors accrue only O(g) phase at t* of order g^-2.

Full 7-state diagonalization, Δ=1:

| g | t* | P(WW,t*) | peak sampled near t* |
|---:|---:|---:|---:|
| .1 | 1709.71 | .442432 | .447850 |
| .05 | 6838.84 | .444877 | .445950 |
| .02 | 42742.76 | .443997 | .444976 |
| .01 | 170971.03 | .444698 | .444720 |
| .005 | 683884.12 | .444551 | .444580 |

These are long-time resonances in a connected Hamiltonian with nonzero *correct* transport, not merely accidental degeneracies between disconnected configurations. Single-hop error protection or a short-time experiment cannot detect this failure. This does not rule out periodic linear protection on all experimentally relevant finite times, nor more carefully chosen compliance profiles, additional interactions or other error sets.

## 2. Why an autonomous frequency environment does not fix the sign

One can generate the relative A/B assignment dynamically rather than manually. Put identical spin tags on a bipartite chain and use the antiferromagnetic exchange-energy comparator

    H_tag=J sum Z_i Z_(i+1) - h sum X_i .

At h=0 every ground configuration has alternating orientation. Global conjugation by the product of all X_i maps the two ordered states. Coupling detuning through H_tag(G)=H_tag+a sum_i Z_i G_i gives local matter scales in which the neighboring signs are selected by the ground-state interaction, not inserted site-by-site. However, the relaxed lowest energy E(G)=lambda_min(H_tag(G)) is concave in G: it is the minimum over normalized states of affine functions of G. The same conclusion holds at finite temperature for the relaxed free energy by the Gibbs variational formula (minimum over density matrices of Tr rho H + T Tr rho log rho). For any tag Hamiltonian with a symmetry taking every coupling operator to its negative, E(G)=E(-G); therefore

    E(G) <= E(0), F_T(G) <= F_T(0).

This argument does not require commuting coupling operators, a particular tag spectrum, a particular defect size, or perturbation theory. **Passive annealed linear-detuning degrees of freedom cannot generate a positive symmetric Gauss-defect penalty by themselves.** Ground-state reorganization actually tends to favor nonzero defects. A frozen tag preparation, positive bare energy, nonequilibrium schedule, or other nonlinear/microscopic constraint can evade the premises. This is not a no-go against energetic protection in a fixed excited or isolated sector.

Numerical checks of the true quantum spin comparator J=2,h=.4,a=1 on open chains n=4,6,8,10, with G=(1,0,-1,0,...), verify conjugacy, strongly antialigned relative tags, and a negative defect energy:

| n | mean neighbor ZZ | E(G)-E(0) |
|---:|---:|---:|
| 4 | -.978311 | -.0337144 |
| 6 | -.983787 | -.0362700 |
| 8 | -.985581 | -.0363872 |
| 10 | -.986548 | -.0363919 |

The finite ground states are globally symmetric (no absolute orientation selected); these calculations do not claim spontaneous finite-temperature chirality. They demonstrate that stronger relative order is not enough to establish a positive defect cost.

## 3. Uniform binary-port pair energy: positive charge cost without distinct detunings

There is a constructive alternative within a supplied microscopic port encoding. For 2m binary ports at each bounded-valence vertex, place the same centered density-pair interaction J(n_i-1/2)(n_j-1/2) on every unordered local port pair. Since (n_i-1/2)^2=1/4 identically,

    J sum_{i<j}(n_i-1/2)(n_j-1/2)
      = J/2 (N-m)^2 - Jm/4,   N=sum_i n_i.

Thus particle-hole symmetric identical pair energies are exactly a positive square of integer port imbalance, not a set of hand-picked site detunings. For 2 ports the primitive energy is precisely J Z_1 Z_2 /4, favoring opposed relative orientation. The same primitive in a larger even port set favors net balance instead. A sum of signed charge/flux deviations can be encoded as N-m using particle ports for positive signs and hole ports for negative signs, choosing the reference occupancy m; integer magnitudes can be realized by repeated synchronized unit ports. This is an embedding option requiring a physical encoding and, for repeated copies, constrained locking and an implementing hopping interaction. Those resources are not derived here. The verifier exhausts all 5456 binary patterns for m=2,3,4,5,6 and independently compares pair sums to the charge-square identity.

For the prefix-chain comparator, replace all linear detuning by the positive local penalty D=K sum G_j². The normalization of G here is the difference unit q_W-q_C=5, so K=25J/2 if the literal physical hypercharge stars use the preceding coefficient J/2. Every nonphysical prefix has at least two defects; hence D>=2K(1-P), where P projects onto prefixes with only correct labels. The correct hopping receives no detuning, and neither the primitive hopping amplitudes nor K need vary with position. No projection, reset or feedback appears in the dynamics.

Write H=D+V and denote the norm row-sum bound v=g(2+e) (tree degree at most three). It is uniform in chain length for this one-particle prefix component. For initial empty prefix R, D R=0 and <R,H R>=0. Energy conservation yields

    Pr(nonphysical,t) <= v/(2K).

A sharper **all-time quadratic** bound follows conservation of the second moment. Since ||H psi(t)||=||H R||=g sqrt(1+e²), triangle inequality gives

    2K ||(I-P)psi(t)|| <= ||D psi(t)||
      <= ||H R||+v
      = g sqrt(1+e²)+v.

Therefore

    Pr(nonphysical,t) <= min(1, v/(2K), (g sqrt(1+e²)+v)^2/(4K²)).

The result is independent of system length and time in this connected one-particle model, in contrast to the periodic detuning resonance. It is not a uniform finite-density global fidelity theorem. There is a weaker finite-density statement on any bounded-degree port network: if V is a sum of M local bounded operators of norm ≤v0 and the initial state has D=0, energy conservation gives <D>≤2Mv0. Thus the mean probability of a unit charge defect, averaged over N vertices, is ≤4 M v0/(J N) for the literal J/2 sum G² penalty. Fixed M/N makes this a volume-uniform defect-density bound, not a guarantee of zero defects everywhere.

Full sparse time evolution, K=1, g=.1 and e=.35, 401 times through t=200:

| n | exact active dimension | max wrong-sector probability | max correct endpoint probability |
|---:|---:|---:|---:|
| 3 | 7 | .00123690 | .999521 |
| 5 | 31 | .00121969 | .941770 |
| 7 | 127 | .00121969 | .881646 |
| 9 | 511 | .00121969 | .827591 |
| 11 | 2047 | .00121969 | .780832 |

The rigorous first/second-moment bounds are .1175/.0290614 on every row, for *all* times. Numerical maxima have norm residual below 5.1e-12. The penalty is not a physical compact Maxwell Hamiltonian, a complete non-Abelian gauge action, or a proof of fault tolerance under bath or finite-density dynamics. Rather, this identifies a path for replacing an intrinsically non-scalable linear shell with a bounded-degree positive local interaction, showing how the shape of a repair energy matters, not just the symmetry of the information being repaired.

## Sources and reproducibility

Primary prior art on linear gauge protection and compliant/noncompliant sequences: Halimeh et al., [Gauge-Symmetry Protection Using Single-Body Terms](https://arxiv.org/abs/2007.00668), [Stabilizing lattice gauge theories through simplified local pseudogenerators](https://arxiv.org/abs/2108.02203) and [finite-time thermodynamic-limit controls](https://doi.org/10.1038/s42005-025-02035-y). These establish that noncompliant sequences can remain useful on experimentally relevant times; the explicit connected resonance above provides a particular late-time failure mechanism, not a contradiction of those results. The prior Jan01d detuning and shared-exchange clock computations are preserved and credited.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python charge.py > charge.json. NumPy/SciPy. All stated checks passed in the cloud environment. No local workstation, optical experiment, or physical gauge hardware verified.
