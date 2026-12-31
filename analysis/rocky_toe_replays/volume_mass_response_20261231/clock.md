# Matched graph-clock preparation, heralded phase sampling and recurrent event-gate obstruction

Baseline: preceding Life clock work (native P2/P4 exchange clock ratio phi and two-time Hamiltonian identification; /clock.md conserving phase-reference bounds and stationary sign recording). This pass tests preparation and recurrent sampling under a single stationary law, rather than giving an external choice of clock steps. It obtains an exact conserving matched-bank preparation, an optimal heralded preparation theorem for independent phase states, and a sharp spectral obstruction to independent noncommuting autonomous triggers. The graph exchange laws and encoded couplings remain supplied; no origin of absolute time or physical gravity is inferred.

## 1. Exact stationary phase-bank preparation directly from complementary graph eigenstates

Let A_n be the dimensionless path adjacency, n=2 or 4, and Q_n alternating signs on its two sublattices. Q_n A_n Q_n=-A_n. In two identical graph copies, with one fixed excitation per copy, the original energy is J L_n with

    L_n=A_n tensor I+I tensor A_n.

The Perron eigenvector v and its opposite-energy partner w=Q_n v have energies ±J for n=2 and ±phi J for n=4, respectively. The prepared simple product v tensor w is already a total-energy eigenstate at energy zero, but carries no relational phase entanglement.

Let P0 be the exact zero-energy spectral projector of L_n. Its expression requires rational coefficients only:

    P0(P2)=I-L²/4,
    P0(P4)=[(L⁴-12L²+16I)(L²-5I)(L²-I)]/80.

Indeed for P4, opposite frequencies are ±phi and ±1/phi, so nonzero squared energy sums are 4phi², 4/phi², 5 and 1; the first pair has sum 12 and product 16. This is an exact integer-polynomial construction. Define

    K_n=(Q_n tensor Q_n) P0.

The two-copy parity involution anticommutes with L_n and preserves its kernel, so K_n is Hermitian, K_n²=P0 and [K_n,L_n]=0 identically on the full one-excitation-per-copy Hilbert space. K_n sends v tensor w to w tensor v, and vice versa, while acting by zero outside the zero-energy sector. A single time-independent Hamiltonian g K_n prepares

    exp(-i pi K_n/4) (v tensor w)
      = [(v tensor w)-i(w tensor v)]/sqrt(2).

Using the same strength g for the P2 and P4 matched pairs, both are prepared simultaneously at pi/(4g). The global state is an exact eigenstate of the **original additive energy** throughout and carries the two stationary relational phases of the previous four-level matching construction. Arbitrary fixed relative phase offsets may be applied by supplied diagonal energy-commuting controls. No unequal irrational primitive coefficient is inserted into the matching operator. The preparation Hamiltonian itself does generate evolution; this is stationarity under the original additive graph energy, not a claim of being an eigenstate of both old and preparation Hamiltonians. If preparation continues under the same gK, the two pairs oscillate back through complementary and product configurations; permanent storage requires a separate decoupling/record mechanism.

The projector coupling has finite support in these small graph systems but is not an ordinary two-site exchange. There is a sharp limitation on replacing it with bare local cross interactions. For physical hard-core sites in two graph copies that each separately conserve excitation count, a pure two-site cross-copy interaction is diagonal in local occupations (average over separate number rotations if needed). Restricted to one particle per copy, a pure cross-copy interaction is a diagonal function f(i,j). If it commutes with the original graph energy on the connected product graph, every adjacent value of f agrees and f is constant. Even allowing arbitrary internal terms on each copy, cancellation of the diagonal commutator along an i-hop requires f(i,j)-f(i',j) to be independent of j, since local internal commutators act independently of the other copy. Connectivity then forces f(i,j)=u(i)+v(j), with no true cross interaction. Thus actual entangling conserving matching needs richer support, an auxiliary mediator, or excursions outside the fixed-copy sectors. There is no hidden claim that the polynomial is a microscopic homogeneous pair law.

## 2. Exact heralded independent-phase preparation and sampling

The previous pass derived optimal approximate readout of two independent balanced signs using a coherent energy reference of active dimension D: failure scales as Theta(1/D). We now ask the distinct question of **zero-error conclusive readout**, allowing a failure flag. Signal labels a,b in {0,1} carry energy 2J(a+phi b). The four independently prepared sign states have amplitudes (-1)^(sa+tb)/2. The auxiliary reference is prepared independently with finite-site amplitudes c_nm on the irrational energy lattice 2J(n+phi m). The total pair (x,y) identifies an exactly conserved energy sector. In that sector the four sign vectors have components

    v_(s,t)(a,b)=(-1)^(sa+tb)c_(x-a,y-b)/2.

Group-average a candidate unambiguous POVM to make its conclusive success equal over the four sign labels (without changing average success). If any of the four amplitudes is zero, the group orbit is linearly dependent, hence this covariant exact discrimination has no positive conclusive probability. Otherwise reciprocal basis vectors have components (-1)^(sa+tb)/(2 c*_(x-a,y-b)); sum of the four reciprocal-vector projectors is diagonal with entries 1/|c_(x-a,y-b)|². Positivity of the failure element therefore forces the optimal block conclusive probability to be the minimum of the four squared amplitudes. A diagonal filter reducing all amplitudes to this smallest magnitude, followed by an energy-preserving sign Fourier measurement, achieves it. Conditional on success before Fourier readout, the signal and reference are *exactly* the matched stationary pure phase history of the preceding pass (in the measured total-energy sector). Thus the exact conclusive probability is

    Q(c)=sum_(x,y) min_(a,b=0,1) |c_(x-a,y-b)|².

The measurement/filter are energy-invariant block operators; no external phase timing is needed to specify their projectors. Explicit implementation of their many-level conditional couplings as a microscopic local Hamiltonian is not established.

## 3. Exact optimal finite reference dimension for heralded readout

Let S be a finite set of m occupied reference lattice sites and count all complete unit squares N_square(S), with four corners present. The objective Q(c) is precisely the layer-cake integral of N_square on the intensity superlevel sets S_u={sites with |c|² >= u}; total intensity normalization is integral |S_u| du=1.

For any finite S, compress rows horizontally, replacing each row by an initial interval of the same length. This cannot decrease complete square count: for adjacent rows with lengths a,b, the old number of neighboring pairs in their intersection was at most max(0,min(a,b)-1), which the compression attains. Next order nonempty rows contiguously by decreasing length. This cannot decrease the sum of min-adjacent-row lengths minus one (view threshold sets of row lengths and count adjacent row pairs). The resulting Ferrers diagram has r nonempty rows and c columns; its complete-square count is m-r-c+1. Since m<=rc, r+c>=ceil(2 sqrt(m)), yielding

    N_square(S) <= m-ceil(2 sqrt(m))+1.

This is attained by a Ferrers diagram with dimensions r,c as close as possible to square, with r+c=ceil(2 sqrt(m)), rc>=m and r+c-1<=m; fill the first row to c and remaining rows consecutively decreasing from c to one until total m is reached. Apply this bound level-by-level and note that support cardinal may decrease at higher levels. For dimension at most D the **exact** optimum is consequently

    Q_opt(D)=max_(1<=m<=D) [m-ceil(2 sqrt(m))+1]/m.

The uniform envelope on a maximizing Ferrers shape attains equality. It is sometimes beneficial not to occupy all D levels (e.g. D=10, best support m=9), so a raw volume count can overstate the achievable probability. As in the previous result, arbitrary finite reference spectra split into disjoint energy-lattice cosets; degeneracies contribute only sector amplitude norms, and mixed-state optimal success is convex. Therefore the bound is valid for arbitrary finite Hilbert dimension D, not only prior rectangular examples. On a prescribed d1 by d2 rectangle, the uniform optimum is (d1-1)(d2-1)/(d1 d2): horizontally neighboring pairs per row are at most (d1-1)/d1 of the row count, and vertically neighboring pairs of those horizontal edges are at most (d2-1)/d2 of their count. Apply layer-cake once more.

The optimum heralded failure is Theta(D^(-1/2)), in contrast to the earlier min-error Theta(D^(-1)). At D=d², the uniform square gives (1-1/d)^2 success, exact optimum. For independent signals and independent reference, probability of projecting onto any **one fixed total energy sector** cannot exceed 1/4: the four equally probable clock energies are distinct and the reference probabilities of the four complementary energies sum to at most one. This remains true with arbitrarily many reference levels; multiple energy sectors must serve as potential heralded matched banks. We do not assert that this discrimination bound is a universal lower bound on every form of Hamiltonian reconstruction.

## 4. A fixed gate-carrying graph-clock law with genuine recurrent triggers

Take the P2/P4 path clock with sublattice stage vectors |a>,|b> from the previous work. Replace each even-to-odd graph hopping by the same matter unitary U and its adjoint on the reverse edge. The resulting single fixed Hermitian local graph-to-register Hamiltonian (local along the path, though U may be a supplied multiqubit matter gate) has invariant prepared stage subspace with generator

    H_A=Jw (|b><a| tensor U + |a><b| tensor U†), w=1 or phi.

This follows because all vertex amplitudes passed from one sublattice to the other carry the same U, so the Perron-stage mapping survives exactly. Its square is J²w² I. At every odd half-cycle, the clock is active and the matter has acquired U; at each even half-cycle the clock is blank and matter has been restored (U† uncomputes). This is a true repeated coherent state-dependent trigger without externally choosing which primitive exchange runs next. It preserves the native graph one-particle number, and if U is matter-charge-preserving it also preserves that additive charge. If U=U† it commutes with the bare graph clock energy as well within the full path comparator (the decorated H is graph adjacency tensor U). It is not an indefinitely accumulating logical gate: the clock returns along the inverse edge law. An observer still needs an actual reading criterion/record capacity; a continuous observation schedule is not generated just by naming a half-cycle.

For two such path clocks interacting with the same matter, let A and B denote their effective stage-flip involutions with matter decorations U and V. With unit J the static Hamiltonian is H=J(A+phi B). Here A²=B²=I irrespective of U,V. Define W=AB, a unitary. The square is

    H²/J²=(1+phi²)I+phi(W+W†).

W² acts within each clock-stage pair as the appropriately oriented matter group commutator (square-loop holonomy). Consequently the eigenvalues of H² are (1+phi²)+2phi cos(theta) where exp(i theta) are eigenvalues of W. This gives a precise dynamical link between noncommutation of relational operations and distorted clock spectra.

**Exact no-go:** If the full joint spectrum on the prepared stage/matter subspace equals that of the two independent clocks, namely ±J±phi J, then H² has only the two extreme possible eigenvalues J²(1±phi)². Hence W+W† has eigenvalues only ±2. Since W is unitary, its eigenphases must be 0 or pi, yielding W²=I, AB=BA and trivial square holonomy. Thus two independently functioning clock spectra cannot also execute noncommuting relational gates in this edge-decoration model. The argument extends to any two unequal nonzero weights, not just phi. If U,V commute, independent direction terms commute and can evolve concurrently with no external ordering, but each direction's full cycle uncomputes. This is an obstruction to combining unchanged two-clock spectral calibration with nontrivial loop gates, not a claim that every interacting notion of time is impossible.

In particular choose U=X and V=Z on a supplied degenerate matter qubit. They are Hermitian involutions, so each bare graph clock energy still commutes with H independently, even in the coupled system. Yet A and B anticommute, and

    H²=J²(1+phi²)I.

The two independent Rabi clocks collapse to a single frequency J sqrt(1+phi²). This is not a small energy-nonconserving error: noncommuting triggers alter the entire clock spectrum while preserving all original additive energies. It is the sharpest explicit example of the trade-off.

At a full revival of an undecorated two-state or pure-gauge decorated clock, the full-cycle matter update cannot accumulate new data. Nontrivial coherent cycle accumulation can occur in the prior triangle revival, but requires loop holonomy and changed spectrum/clock design; finite closed coherent records eventually recur. The present result gives an actual trigger and a concrete obstruction to recovering independent clocks and noncommuting matter gates simultaneously, not a universal spacetime dynamics.

## Verification, sources, and limits

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py. Exact integer zero-energy projector and preparation checks on both path pairs (maximum residual below numerical precision), rank of pure-diagonal cross commutation constraints, all 65,535 nonempty subsets of a 4x4 lattice for the exact Ferrers bound, 150 irregular weighted support/filter controls, finite geometry spectral-decorating intertwiners and six exact numerical joint spectra plus 12 recurrent trigger steps. Mathematical proofs do not rely on finite enumeration. Primary context: Page and Wootters, https://doi.org/10.1103/PhysRevD.27.2885; unambiguous discrimination/resource constraints, Bartlett-Rudolph-Spekkens, https://arxiv.org/abs/quant-ph/0610030 and Ahmadi-Jennings-Rudolph, https://doi.org/10.1088/1367-2630/15/1/013057. The stationary graph-projector couplings, reference preparation, and supplied matter gates are model choices; the exact spectral obstruction derives from the specified edge-decorated Hamiltonian. No spontaneous irreversible sampler, unique physical energy scale, gravitational law or experimentally validated TOE is claimed.
