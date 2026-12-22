# Matter selects a native tetrahedral address and induces its tunneling graph

Base 1ce1741f, [prior bright ports](https://github.com/wilcompute/W33-Theory/blob/1ce1741f6671a08e5c7b098da20b838747113c0d/analysis/rocky_toe_replays/bright_ports_pascal_orbits_20261222/BRIGHT_PORTS.md). Rather than supply a clique as the propagation port, introduce a binary occupancy at each of the 40 Lagrangian vertices (a prospective address), and couple it diagonally and uniformly to the same massive magnetic matter D=A/(4√3). For fixed selector subset S, Q=diag(1_S), the matter H=D+fQ fills its five levels descended from eigenvalue -1. This is an annealed/Falicov–Kimball-style model: compare [Freericks et al.](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.73.235120), [Moorhouse–Williford](https://arxiv.org/abs/1504.01067). No selected subset is encoded in the interaction. Initially restrict the total number k of occupied addresses; see Section 3 for a chemical-potential variant. The geometry and matter normalization are supplied.

## 1. Exact census through fourth order: all 40 actual cliques emerge
Set P=P−, R=P+, Z=P0, and restrict the matrices to S (not full projector products). The resolvent on that address set around z=-1+w is
G(w)=P/w+W+Xw+Yw²+...,
W=−Z−R/2, X=−Z−R/4, Y=−Z−R/8.
By integrating the logarithmic determinant around -1, the coefficient of f^n in the filled-band sum is (1/n) times the trace of the w^-1 Laurent coefficient of G(w)^n. In particular:
E1=Tr P,
E2=Tr PW,
E3=Tr(PW²+P²X),
E4=Tr[PW³+P²(WX+XW)+PWPX+P³Y].
These identities include repeated-site histories automatically. A phase gauge makes every magnetic edge imaginary; write sqrt(-3)=j. All coefficients are computed over Z[j] with exact integer arithmetic and denominators 1152,55296,2654208; compare the independent direct complex matrix calculation. The trace imaginary part vanishes exactly.

All 102,090 subsets of sizes 1,2,3,4 were examined. For each k the second-order energy is completely independent of geometry. For positive f, the cubic minima are exactly:
k=2: all 240 adjacent pairs, E3=1/8, next coefficient gap 1/144.
k=3: all 160 triangles, E3=21/128, next gap 5/576.
k=4: all 40 tetrahedral K4 cliques, E3=3/16, next gap 5/288.
The first three reflect a sequence of emergent point, edge, triangle, tetrahedron active sets. All maximal cliques are those through one common isotropic point, and the symplectic group acts transitively on them, hence their exact matter energies are equal.

A symmetric f and -f contribution instead cancels the cubic. Its minima through quartic order are 540 nonadjacent pairs, 2160 independent triples, and 2700 independent quadruples, all with no pairwise adjacency. The fourth-order minimum gap from the other configurations at k=4 is 245/13824. Thus the same microscopic phase system can select either localized tetrahedral addresses or mutually separated addresses depending on the symmetry of the microscopic matter coupling. Positive and symmetric contributions are different supplied models; the result does not choose a sign for nature.

Certified finite f: take radius 1/2 around -1, so resolvent norm at most 2; for k occupied ports, |E_n| ≤ (k/2)2^n/n. Compare any two configurations, using twice that bound on the tail. At f=10^-5 (and all smaller positive f), the cubic winner sets outrank all other configurations rigorously; at symmetric ±f for f≤10^-3, the quartic winner set outranks all other configurations. Does not prove further ties in the quartic set are exact for all f.

## 2. Actual all-configuration finite-coupling and thermal controls
For each of 91,390 four-port subsets and f=0.05,0.1,0.25,0.45, evaluated full filled negative-sector energy via the exact rank≤12 compression of diag(-I,0,+I) plus f times the stacked square roots of P−,P0,P+. This represents the original 40×40 problem (extra dummy flat/optical states offset identically). Both signs tested, then symmetric average analyzed. At all tested positive values exactly 40 numerical winners, all native K4s; symmetric average gives 2700 independent winners. E gap positive f=.45 is .0005898700. Canonical Boltzmann sum across all subsets: at inverse temperature beta with beta times excitation gap =1, probability in winning cliques about .00277; at βΔ=5 about .4367; at βΔ=10 .99418. Thus low-temperature selection is real in the supplied finite static annealed model, and the entropic cost of alternatives is quantified. These finite-f spectra use floating point, not a uniform all-coupling theorem.

## 3. Set the number of active addresses without a hard constraint (but a supplied chemical potential)
The exact singleton and pair E2 coefficients imply at any k,
E1=k/8, E2=−13k/128 + k(k−1)/384.
Use a site-independent chemical potential μ=f/8+f²(−13/128+7/384). Up to constants the first two orders of energy minus μk equal f²(k−4)²/384. The same contour bound certifies k=4 beats every other integer k from 0 to 40 at f=10^-5, with a lower gap bound 2.48e−13. Hence same microscopic interaction can select four addresses and the cubic term selects a tetrahedron, without a preset occupancy pattern or imposed clique projector. μ is tuned to obtain the chosen occupancy; this is not a derivation of its numerical value. Pure first-order cancellation μ=f/8 instead favors k=20 at quadratic order. Finite symmetric delocalization remains possible.

## 4. A completely new effective geometry of tetrahedral addresses
Now regard the 40 selected K4 configurations as states of an independent occupation selector with local single-token hop -η along native dual-polar adjacency, restricted to four indistinguishable hard-core tokens. Use the exact cubic effective matter potential f³(E3−3/16), plus constant lower orders. This is a supplied effective selector hopping law, not a proof the exact coupled matter/selector system reduces to it at finite η.

Two distinct cliques meet in one vertex (240 pairs) or are disjoint (540 pairs). For disjoint cliques, the generalized quadrangle property gives a unique cross-clique perfect matching: each vertex of one clique has exactly one neighbor in the other. Exactly four local moves suffice, and shortest paths are the 4! permutations of the matching. Intersecting cliques are counterintuitively farther apart in token moves: the three distinct vertices on one side are nonadjacent to all three on the other, since each is adjacent to their common vertex and there are no off-line triangles. Three transfers require at least six moves; alternating through the shared vertex achieves six while restoring its occupancy. Thus the lowest-order inter-clique Hamiltonian connects disjoint cliques, the COMPLEMENT of the original W33 point adjacency on clique labels.

Summed all 12,960 shortest histories with exact denominators from the rational cubic potential. Every one of 540 disjoint pairs has the same coefficient 1,990,656; hence offdiagonal matrix elements at fourth order are
−1,990,656 η⁴/f⁹.
This is a leading perturbative coefficient of the effective selector model; massive fermion state corrections and higher-order terms must be included for a fully projected microscopic model. It is meaningful when η is much smaller than the smallest selector barrier (which is of order f³). Direct intersecting transition terms start no earlier than six hops, though repeated effective propagation can also reach them via other clique states. The complement graph is the strongly regular (40,27,18,18) graph with adjacency spectrum 27^1, 3^15, −3^24. At fourth order the uniform diagonal correction is the same by symmetry. The leading spectral gap is 24 times the absolute fourth-order hopping amplitude. This gives a mechanism in which a matter vacuum selects an address geometry, then allowed local exchanges yield a different macroscopic propagation graph. A finite quantum ground state with tunneling is symmetry-restoring; actual many-cell spontaneous order, gauge coupling, protection and autonomous external spatial geometry remain open.

Replay native_graph.py, selection_exact.py, port_selection.py, finite_selection.py, occupancy.py, selector_tunneling.py. The exact programs use integer quadratic-ring arithmetic for counting and Python Fraction for denominators. The root reconstruction uses NumPy, finite-coupling spectra use NumPy diagonalization. All executed.
