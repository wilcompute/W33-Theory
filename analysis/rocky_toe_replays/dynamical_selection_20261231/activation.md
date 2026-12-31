# Autonomous activation dynamics: exact triangular entangler, odd-girth spectroscopy and Motzkin loop amplitudes

Baseline: master 2627115 (Life v0.91), activation_record_dynamics_20261231/manycell.md and activation_topology.md. The preceding group theorem classified closed activation histories as A_n or S_n, but did not establish that actual autonomous Hamiltonian evolution realizes such operations coherently. Here we give an exact deterministic entangling revival and a general amplitude theorem. The existing encoded cell isometry supplies a phase bit and a logical qutrit, with energy independent of its phase. No new elementary energy conservation law is assumed. The Hamiltonian strengths, encoded edge couplings, blank initial configuration and evolution duration remain supplied.

Write P for all phase bits blank, and V=H_birth+H_hop. On every edge, the equal phase double flip acts on data as identity with amplitude h; an unequal phase double flip swaps the two data labels with amplitude J. These are the same conserving operators as the prior packet. Set H=Delta sum P1+V, where the optional penalty Delta controls activation energy separately from the conserved charge. Both h,J are real. We use positive h,J for the no-cancellation claims and allow either sign for the exact revival.

## 1. Exact autonomous entangling gate on one triangle

On the triangle, the even phase subspace consists of vacuum and the three configurations with two active cells. Every pair creation acts as identity on data. Let B be the normalized birth isometry from the data space to the equal sum of the three two-active configurations; then vacuum-to-active block is sqrt(3) h B. Let A be the active-sector hopping adjacency carrying the associated transpositions (without J).

The data permutation representation splits into the symmetric, alternating and standard irreducible sectors of S3; on three qutrits their total dimensions are 10,1,16. Let S_ij swap data i,j, and C=(123). The two basic operator identities are

    B^dagger A B = (2/3)(S12+S23+S13),
    A^2 B = B(2I+C+C^-1).

The latter identity follows by enumerating the two-step active paths: two backtracks and two nonbacktracking paths, whose permutations are the two oriented three-cycles. On symmetric/alternating data, AB=±2B directly. On the standard sector C+C^-1=-I and the transposition class sum vanishes. Hence B and AB are orthogonal isometries there; A interchanges them. The exact accessible Hamiltonian blocks for the three irreps are consequently

    H_± = [[0,sqrt(3)h],[sqrt(3)h,2Delta±2J]],
    H_st = [[0,sqrt(3)h,0],[sqrt(3)h,2Delta,J],[0,J,2Delta]].

These are exact Krylov reductions of the 108-dimensional qutrit-data triangle (dark active sectors do not couple to initial vacuum). In the special case Delta=0, put R=sqrt(J²+3h²)>0. The vacuum amplitude in the symmetric/alternating sector is

    A_±(t)=exp(∓iJt)(cos(Rt)±i(J/R)sin(Rt)),

and in the standard sector

    A_st(t)=(J²+3h² cos(Rt))/R².

At T=2π/R, all three have exactly unit magnitude. Therefore **every data input** returns its phase bank to the original blank state, with the deterministic logical unitary

    G(T)=exp(-iJT P_sym) exp(+iJT P_alt)
        =exp[-i(JT/3)(S12+S23+S13)].

No postselection, reference phase measurement or external ordering of the constituent exchanges is required; a single fixed time-independent Hamiltonian enacts the gate at its revival time. Strength tuning varies the central exchange phase continuously. The supplied timing/readout is not itself autonomously derived. With h=J>0, T=π/J, JT=π, and

    G=(I-2C-2C^-1)/3,

which maps |001> to (|001>-2|010>-2|100>)/3. Each single-qutrit cut is entangled (site zero vs rest entropy 0.991076 bits). With h=sqrt(5)J, the phase is π/2. This replaces the prior unselected reachable-history interpretation by a deterministic **coherent group-algebra gate**. It does not select an individual odd permutation, establish universal control from this one operation, or determine the primitive physical coupling h/J.

The same gate has an exact timing-error expansion. Let e be a small timing offset. Since U(T) preserves the whole blank subspace, the compressed block at T+e is P exp(-ieH) P times G. Exact moments at Delta=0 are PHP=0, PH²P=3h²I and PH³P=2h²J(S12+S23+S13). Therefore the block is

    [I-3h²e² I/2+i h²J e³(S12+S23+S13)/3+O(e⁴)] G.

The blank-return probability is 1-3h²e²+O(e⁴), with state-independent quadratic term. After a successful blank-return check the first non-scalar timing distortion is cubic, not first order. This is an ideal timing-only diagnostic, not protection against local noise or unflagged leakage.

For Delta>0, the exact vacuum-coupled eigenvalues are roots of the displayed 2x2 matrices and cubic

    z[(z-2Delta)^2-J^2]-3h^2(z-2Delta)=0.

At small h,J relative to fixed Delta the leading nontrivial effective term is h²J/(2Delta²) (S12+S23+S13), with symmetric sector energy shift higher than alternating for J>0. This agrees with direct third-order loop enumeration; the leading second order scalar is -3h²/(2Delta). No thermodynamic limit is asserted.

## 2. Graph odd girth is an exact dynamical amplitude invariant

Every history returns to vacuum precisely when the multiset of traversed edges has even degree at every vertex (each action toggles both endpoints). Such a multigraph decomposes into cycles, including backtracked double-edge cycles. If g is the graph's shortest odd cycle length, any odd closed history contains an odd simple cycle and hence has at least g operations. At length g it must traverse exactly once every edge of a simple shortest odd cycle. Conversely every ordering of those g edges is a valid vacuum-returning history and no proper prefix is a vacuum return. The number of births equals deaths, so the permutation parity equals the length parity. All amplitudes in P V^g P are positive for h,J>0; hence no cancellation removes the leading odd-permutation group-algebra contribution. Odd moments below g vanish; for bipartite graphs every odd moment vanishes. For h=J, each shortest cycle contributes g! h^g in the trivial representation, so the scalar term of the first odd order of the vacuum propagator equals the number of shortest odd cycles times (-iht)^g. This gives an actual phase-sensitive topology discriminator, not just a group count.

The odd moment also has a nonzero off-diagonal contribution in the one-marker sector with a single distinguishable qutrit label (two local levels suffice), because at least one odd permutation moves the marker, and no path amplitudes have negative sign. Thus this does not rely on a full antisymmetric n-qutrit state, which would be zero for n>3. Off-diagonal imaginary amplitudes can be detected with a calibrated phase reference; absolute transition probabilities alone need not distinguish them. Set Delta=0 for this moment/propagator statement (ordinary diagonal phase penalties insert additional steps not governed by the edge parity).

## 3. Exact Motzkin polynomial for cycle virtual histories, reconnecting Catalan amplitudes

Consider one simple cycle of n≥3 edges and traverse each edge once. At a proper selected subset S of used edges, components are paths, and the activation penalty is 2 Delta c(S) where c counts components. Each component contributes two active endpoint vertices, so its energy denominators agree with the earlier exceptional junction virtual-boundary recurrence. Distinguish the amplitude at every step: edge addition with zero or two already-used adjacent edges has weight h; with exactly one neighbor it has weight J.

For this calculation remove the common Delta power from the denominators. The sum over histories to a proper selected subset, denominator included at the last step, factorizes into a product of interval amplitudes F_l: the recurrence numerator picks the final edge in any component, and the total denominator is 2c(S). The induction is the same as the Catalan path factorization: summing the component-specific recurrence gives 2c(S) times the product of F_l. Here

    F_0=1, F_1=h/2,
    F_l=J F_(l-1)+(h/2) sum_(a,b≥1,a+b=l-1) F_a F_b, l≥2.

A last edge at an end of a nontrivial path has one already-used neighbor (two choices); an interior last edge joins two nonempty components. The generating function of nonempty intervals is

    F(z)=z[h/2+J F(z)+(h/2)F(z)^2].

This weighted Motzkin recursion (binary trees with unary continuation) has a closed coefficient by standard Lagrange inversion. Choose the final edge of the full cycle (n choices); it is a death with amplitude h. The shortest-cycle virtual path sum in the trivial data representation is

    W_n(h,J)=n h F_(n-1)
       = sum_(k=0..floor((n-2)/2)) n(n-2)!/[ (k+1)! k! (n-2-2k)! ] × h^(2k+2) J^(n-2-2k)/2^(2k+1).

The corresponding Schur complement sign is (-1)^(n-1), and restoring denominators gives W_n/Delta^(n-1). This is the contribution of the paths traversing this cycle exactly once, not the full effective Hamiltonian for all orders and all graphs. For odd girth g it is specifically the total earliest odd-order contribution per shortest odd cycle: there is no shorter odd closed history or one with a vacuum midway, so lower-order folded terms cannot make an odd contribution at that order. For even cycles there can be competing shorter histories. We do not claim uniform convergence of perturbation theory in the growing system.

At h=J=1, the generating equation becomes F(z)=z(1+F)^2/2, giving

    W_n(1,1)=2^(1-n) binomial(2n-2,n-1),

**exactly** the old Catalan exceptional-junction tunneling coefficient (set n=2s for that older family). Thus the same virtual boundary combinatorics arises independently in coherent activation dynamics. The dimensionless coefficient differs when births and hops have different strengths: the full Motzkin polynomial is the more general law. For example

    W_3=3 h²J/2,
    W_4=h⁴/2+2h²J²,
    W_5=15h⁴J/8+5h²J³/2.

This is the row sum of a nonnegative permutation-weighted group-algebra operator, not a physical mass or particle prediction. The identity, even and odd components should not be conflated.

## 4. General fourth-order even-loop terms, and a low-energy dispersion obstruction

For a triangle-free graph the nontrivial fourth-order term has contributions from each length-two wedge (two distinct incident edges, each traversed twice) and from each simple square (each edge once). The former gives one of each inverse three-cycle per wedge, as in previous open-chain calculation. The latter: of its 24 shortest histories, eight are pure births/deaths (scalar), eight give the two oriented three-cycles for each of its four length-two paths, four each give the two disjoint edge-pair swaps, and all 16 nonidentity histories have exactly two active sites throughout. Thus the nontrivial Schur term is

    -h²J²/(8Delta³) × [sum_wedges(C+C^-1)
      + sum_squares (sum_four_cyclic_triples(C+C^-1)+4(S12 S34+S23 S41))].

Fourth-order return-to-vacuum folded terms and all birth-only contributions are scalar. This formula is finite-graph leading perturbation theory; cycles can share edges (each distinct square counts once). In a cycle graph of n≥5 (no triangle or square) the wedge-only term on a single logical marker is a hopping generator on nearest and second neighbors with weights 2 and 1 respectively. Relative to the uniform sector with a=h²J²/(8Delta³), the dispersion to leading order is a(6-4 cos k-2 cos 2k), asymptotic to 6a k². The finite-size spectra check this. The bare activation-induced bands thus do not produce a linear relativistic cone solely because history holonomies are large.

## Verification and scope

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python activation.py. This uses standalone integer matrix identities for the three triangle Krylov sectors at seven coupling settings, six full 108-dimensional numerical revival tests, exact orderings of cycles lengths 3 through 9 with rational penalty products (matching Motzkin polynomial coefficient term by term), independent odd-girth compressed moment computations on one-marker graphs, exact square history counts, and four wedge-band diagonalizations. For the equicoupled triangle the full-gate and blank-return residual is 6.13e-16; largest six-case residual 1.30e-15. The exact proof does not depend on numerical diagonalization. Literature context: Bravyi, DiVincenzo, Loss, Schrieffer-Wolff transformation for quantum many-body systems (https://arxiv.org/abs/1105.0675); classical even-subgraph cycle expansion, e.g. https://arxiv.org/abs/cond-mat/9901001. The relation to phase activation and the exact triangle revival is established here. No experimentally validated TOE, topology selection, physical energy unit or native fault-tolerance threshold is claimed.
