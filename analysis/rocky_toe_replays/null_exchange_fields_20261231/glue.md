# Distributed protected tree/cotree cells with genuine frame-gauge links and a conservative defect cost

Builds on projected.py in previous packet: literal identification of any proper nonempty edge subset frustrates two fixed-three-particle tree/cotree codes, whereas separate six-mode cells admit virtual matched-mode interactions. We do not identify any physical modes here. Repo search for "Ising syndrome string virtual hopping tree cotree" gave no direct hits; related prior work includes native inverse-Laplacian thermal syndrome forces, Wilson transport and projected.py. Established ingredients include superexchange and [planar Ising ground-state matching (Bieche et al.)](https://doi.org/10.1088/0305-4470/13/8/005); the present contribution is their explicit tree/cotree realization, not a novel matching theorem or a physical gravity derivation.

## 1. Local relative-frame transport and exact gauge symmetry

Write J=P_cut-P_cycle, with J²=I and tr J=0. Choose three matching cut/cycle orbital pairs at each separate six-mode cell such that the signed opposite-edge duality S swaps the paired cut and cycle orbitals (S²=I). Filled branch projectors P_s=(I+sJ)/2, s=±1, satisfy s=+1 tree, s=-1 cotree. The actual many-fermion parent is Delta sum_x(I-P_code,x), with three particles per encoded cell. Add one qubit per link, computational label b_l in {0,1}. Microscopic transfer

    V = -t sum_(x,y) [ c_x† S^(b_xy) c_y + h.c. ],

is conditional on the link qubit; the notation c is the six-mode annihilator column. In the matched cut/cycle orbital basis S is simply pairwise swap. The microscopic gauge generator

    G_x = Gamma(S)_x product_(l incident x) X_l

is an involution; all such generators commute. The actual signed exterior action Gamma(S) on the local Fock space preserves P_code and swaps conditional hopping. Thus [G_x,H]=0 exactly, including any electric term -g sum X_l and any magnetic term made from products of Z_l on closed cycles. The projection G_x=+1 is an imposed Gauss condition, not dynamically selected by the supplied Hamiltonian. This is Z2 frame transport, not the gravitational deformation algebra.

The three-cell triangular model with one particle per cell per color on average (total three particles in each of three conserved orbital-pair colors) has 20³ matter configurations and eight link configurations. Gauge covariance of all 24 one-color hopping/link configurations verified by signed CAR matrix conjugation; lift to three identical independent color factors preserves it. All generators square to I and commute. The only action other than identity that leaves all links fixed is simultaneous swap at all cells, which has no fixed basis occupations as each color has odd particle total. Hence the exact physical Gauss rank is 64,000/8=8,000. Encoded Gauss rank is 8 (matter branch states times link bits divided by gauge group).

## 2. Effective gauge-invariant compatibility law from actual fermion exchange

For arbitrary supplied one-body unitary link U, the sum of squared directed hopping amplitudes out of a two-cell branch state is

    6 - 2 tr(P_s U P_r U†).

Every such hop breaks both cell constraints and costs 2 Delta. Two hops on different links cannot restore every local particle number on a simple graph. Within a single link two hops cannot rotate either filled Slater into its orthogonal complement (requires replacing three orbitals). Therefore the second-order Hamiltonian on the entire encoded branch register is exactly diagonal:

    H2(x,y) = -3t²/(2 Delta) + t²/(4 Delta) s_x s_y tr(J U J U†).

For U=S^b, the trace is 6(-1)^b. Its compatibility law is

    H2 = -(3t²/Delta) sum_l [1 - s_x Z_l s_y]/2.

Unlike prior single-link Ising calculation, all link signs now are locally covariant quantum reference values. Satisfying a link lowers energy by 3t²/Delta. A local frame flip changes the branch sign and its incident link bits, leaving the relative bond invariant. Flux parity is exactly the obstruction: around a length-L cycle satisfying every bond requires product Z_l=(-1)^L. Thus even elementary square cycles prefer trivial flux, while odd triangles prefer nontrivial flux. Geometry and reference frame jointly decide which curvature signature is unfrustrated.

At fixed finite graph, h=||tV_unit|| and gap Delta, the Feshbach low-energy self-energy differs from its second-order comparator in operator norm by at most 2h³/[Delta(Delta-2h)] for h<Delta/2 and low eigenvalue |E|<=h. This follows from the resolvent identity; it is not a uniform-in-volume estimate. Link-bit electric dynamics beyond second order can change the flux sector, so static sector results assume g=0 (or sector externally pinned).

## 3. Actual triangle fermionic spectrum

Sparse exact fermion matrices over 8,000 matter states per link background; all eight branch configurations included. Relative signs of hopping derived by occupation parity in each color, not hard-coded in effective interaction. The projected second-order matrices have spectra:

- trivial flux: -6 (six), 0 (two), in t²/Delta units;
- nontrivial flux: -9 (two), -3 (six).

Full lowest eigenvalues at Delta=1 gave the positive defect energy E_trivial-E_nontrivial divided by t²: 3.0345567, 3.0087109, 3.0021850, 3.0005467 for t=.1,.05,.025,.0125 respectively. At .0125 both encoded ground weights exceed .99929. Thus the relative curvature costs the predicted exchange energy in a real many-fermion parent, not just in the projected Ising ansatz. This establishes neither deconfinement nor dynamical gravitational curvature.

## 4. A conservative source energy equal to optimal syndrome-repair cost

On a bipartite square patch absorb the minus sign per link by staggered branch orientation. The unsatisfied bond set is a binary error chain on the dual graph. The boundary is exactly the nontrivial plaquette flux syndrome; equivalently all consistent choices differ by primal-vertex spin cuts. On a simply connected open grid no independent homology obstruction remains. Thus the minimum source energy in the second-order quantum-parent Hamiltonian is

    E_defect - E_0 = (3t²/Delta) min_{partial e = syndrome} |e|.

For two isolated interior plaquette defects, away from an outer boundary shortcut and no extra winding, the minimizing chain length is dual graph separation, giving a linear static confining potential with string tension 3t²/Delta in lattice units. A boundary can screen the defects and on a torus extra winding constraints must be tracked. The full 4x4 vertex-grid census covers all 512 possible bounded-face syndromes (nine plaquettes, 24 links) and all 32,768 branch configurations modulo global inversion per syndrome, totaling 16,777,216 exact integer comparisons. Independent shortest-path computation in the syndrome graph always matches the spin ground energy. The stored arrays give degeneracies and optimal defect lengths.

This is a precise energy-cost form of error correction: nearest compatible record configuration minimizes physical virtual-exchange energy. Unlike the prior thermal inverse-Laplacian forces, this is a zero-temperature energy and a **linear confining**, not Coulomb/Newton, potential. The Ising matching theorem itself is established. What is supplied is the local parent, link transport choice, Gauss projection and externally fixed source flux; no native graviton or continuum gravity closure. The mechanism suggests studying a fluctuating continuous relative-frame field as a possible route to transverse modes and nonconfining response, but the discrete Z2 comparator cannot establish it.

Replay: python glue.py (NumPy/SciPy). JSON includes exact 24 gauge checks, 16,777,216 spin comparisons and eight sparse many-fermion diagonalizations. This code works in three separately conserved color-number sectors, not the entire nine-particle space; actual hopping and parent preserve those sectors and all encoded branches lie inside. The dimension claim refers to that specified sector.
