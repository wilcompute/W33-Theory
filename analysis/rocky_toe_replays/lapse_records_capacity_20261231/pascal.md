# Conserving finite-reference Pascal communication: exact Toeplitz spectrum and simplex phase geometry

Baseline f32b92d (Life v0.84), including previous constraint_records_20261231/pascal.md: sharp coherent sector Gram theorem. Parallel Pass13156 reserved on moving matter, ending records and quiet births. This packet derives a concrete finite resource for the phase overlaps in the prior result. The resource is a supplied relative number-reference state, not an autonomous TOE mechanism. Primary background: Bartlett–Rudolph–Spekkens, reference frames and SSR (https://arxiv.org/abs/quant-ph/0610030); White–Vaccaro–Wiseman, optimal reference states under the local particle-number SSR (https://doi.org/10.1103/PhysRevA.79.032109); standard hard-core/fermion ground-state mapping (Girardeau https://doi.org/10.1063/1.1703687); Bennett–Wiesner dense coding and Bennett et al. teleportation (https://doi.org/10.1103/PhysRevLett.69.2881 and https://doi.org/10.1103/PhysRevLett.70.1895).

## 1. A strictly number-conserving physical interface

Use neutral logical registers with degenerate conserved number, signal sectors labelled by r=(r_1,...,r_n) in a finite feasible family F, dimensions m_r=product_i M_i(r_i). Fresh Bell input target dimensions are d_i, D=product_i d_i. The sender and receiver of arm i each have a finite number battery, with number states |a_i,b_i> and **fixed pair inventory** a_i+b_i=B_i. Pre-share the reference state

    |c> = sum_{x in Lambda} c_x |R+x, B-R-x>,

where Lambda is a finite set of nonnegative integer vectors, R_i>=max_{r in F} r_i and B_i>=R_i+max_{x in Lambda} x_i. This is a fixed global charge sector, even if the total sender charge is indefinite. It can be entangled between arms and across sender/receiver. It is prepared independently of fresh inputs and other entangled resources, and discarded after the following interface.

For a neutral signal label within r_i, the sender writes it to the physical signal number sector while lowering a_i to a_i-r_i; the receiver absorbs the physical signal into a neutral logical label while raising b_i to b_i+r_i. Explicitly the final battery label is

    (R+x-r, B-R-x+r).

Both local maps are isometries on the stated subspaces: they preserve orthogonality of the signal labels and all battery labels for each label, and commute with the corresponding local total number. They extend to unitary permutations of bases separately within each finite conserved-charge block by adding unused neutral states if needed. They are not passive optics, and no dynamics selecting these maps is asserted. The only transfer of occupation or input-dependent signal is the intended physical signal, not batteries or a flag. After the receiver's neutral decoding the batteries are inaccessible. All remaining teleportation, coding and decoding is on neutral labels, hence number conserving by assumption.

The environment Gram for sector coherence is therefore the precise overlap

    G_rs = sum_{x,y in Lambda: x-r=y-s} conj(c_x)c_y.

If the sender has an exactly fixed total number, Lambda is contained in one composition layer sum x_i=N. Then G_rs=0 for unequal total outgoing numbers sum r_i != sum s_i, but it may be nonzero for equal total numbers and different routes. Thus a fixed *global* number SSR is not identical to erasing route coherence. A reference entangled between fixed-inventory battery pairs can preserve relative phase across routes without an external absolute phase. Sender total superposition is required to preserve vacuum-to-occupied coherence in this interface. A product reference with fixed sender total must have definite number in each local battery, giving zero cross-route coherence.

This is an exact resource-accounting comparator with controlled shifts, independent references and discard. It does not bound every possible adaptive charge-conserving protocol that may access or recycle the battery, change its role, or encode in another resource.

## 2. Exact finite Toeplitz optimization

Under the prior communication theorem's no-saturation condition sum_{a appearing at i} M_i(a)<=d_i, any supplied real nonnegative Gram gives sharp joint all-Bell fidelity D^-2 sum_{r,s} G_rs m_r m_s. Hence define the finite matrix on Lambda

    W_xy = sum_{r,s in F} m_r m_s 1[x-r=y-s].

Equivalently W is the finite Toeplitz compression of the autocorrelation coefficients of the sector polynomial P(z)=sum_{r in F}m_r z^r, i.e. P(z)P(z^-1). If an additional independent fixed nonnegative Gram H_rs is imposed by a second phase environment, simply multiply each term by H_rs.

The exact optimum over all independent supplied battery states on Lambda, **within this interface**, is

    F_opt = lambda_max(W)/D^2.

Proof: for a pure complex battery state, |G_rs| is bounded by the corresponding overlaps with |c_x| (entrywise absolute values), so no complex phases can improve the nonnegative Gram objective. Mixed batteries are convex mixtures. W is a real symmetric nonnegative matrix, hence admits a nonnegative normalized Perron eigenvector. That pure reference makes all G nonnegative, and the earlier projected dense-coding and teleportation protocol of Life v0.84 attains the Rayleigh quotient exactly. Projection/fallback, dense coding and corrections are applied on neutral states; the conserving interface transfers only the physical pattern, including the fallback allowed pattern. Failure rows remain orthogonal to the correct dense-code label. There is no postselection. Arbitrary initial neutral entanglement does not circumvent the bound. This theorem needs the explicit finite support, no-saturation and specified interface.

The resource problem is now spectral rather than combinatorial guessing: sector coefficients determine an autocorrelation hopping operator on the composition simplex of admissible extra charges. Its dimension is multiset Pascal binomial(N+n-1,n-1) for n arms with fixed extra sender total N. At finite budget the optimal coherent information transfer is a single Perron root, not the square of the unconstrained sector count.

## 3. Closed forms for two and three arms

For exactly one excitation, uniform occupied-mode dimension M, each allowed pattern is a unit e_i. Then W=M^2(nI + A), where A moves one unit of extra reference charge from one arm to a different arm, within fixed total N. The graph has n(n-1) directed moves before imposing nonnegative occupations.

For n=2, A is a path of N+1 vertices, with normalized Perron vector proportional to sin(pi(x_1+1)/(N+2)). Its eigenvalue is exactly 2 cos(pi/(N+2)).

For n=3, A is an equilateral triangular composition graph of binomial(N+2,2) vertices. Let L=N+3, and take the strictly positive vector

    f(x)=product_{i=1}^3 sin(pi(x_i+1)/L).

Its eigenvalue is exactly 2+4 cos(2pi/L). One proof interprets x_i+1 as the cyclic positive spacings of three hard-core particles on a ring of L lattice sites. Each particle's allowed unit shift moves one unit between adjacent gaps; for three particles this is every ordered pair of distinct gaps. The positive sine Vandermonde determinant of three consecutive momenta equals f up to a constant because the three angular gaps sum to pi. The signed determinant obeys the sum of the three nearest-neighbor one-particle eigenvalue equations, vanishes on collisions, and is positive on the ordered sector after choosing its constant phase. The six shift terms therefore give 2+4 cos(2pi/L) times f, including boundaries. Positivity certifies the Perron root. This is a discrete free-particle sine identity, not a fitted coupling.

Consequently the exact optimum is M^2(n+lambda_max(A))/D^2. At N=0 no route coherence survives. As N grows it tends to n^2 M^2/D^2, the unlimited coherent sector capacity. For two arms the deficiency is M^2 pi^2/[D^2(N+2)^2]+O(N^-4); for three arms it is 8 M^2 pi^2/[D^2(N+3)^2]+O(N^-4). At N=2 for three arms lambda_max(A)=2 phi, giving an exact finite-reference golden-ratio point separate from the previous asymptotic Fibonacci support growth.

## 4. The vacuum as a slack coordinate: an exact joint-reference advantage

For two qubits with one mode per occupied arm and at most one excitation, take Lambda={(x1,x2): x1+x2<=N}. The slack x0=N-x1-x2 converts its reference graph to the **same three-coordinate triangle**, because differences between the three patterns (vacuum,e1,e2) become transfers between three simplex coordinates. Note that slack is a mathematical coordinate, not a third transmitted arm. Sender total may be coherent across layers but each sender-receiver battery pair still has fixed total number.

The exact maximum is

    F_opt(N) = [5+4 cos(2pi/(N+3))]/16.

Its endpoints are 3/16 without extra reference and 9/16 asymptotically. To compare independent references under the same maximal extra sender number, their support widths a,b must satisfy a+b<=N, and each binary shift overlap is at most eta_a=cos(pi/(a+2)), eta_b=cos(pi/(b+2)). The independently optimized fidelity is max_{a+b=N} [3+2(eta_a+eta_b)+2eta_a eta_b]/16, from the previous Gram formula. Batteries may have identical overall capacity B_i=N+1 in both comparators; the budget constraint is the maximum **additional sender charge beyond the one-per-arm buffer**, not the total pair inventory (which is fixed and larger).

At N=1, joint optimum 5/16 versus independent 1/4. At N=2, joint optimum (5+4cos(2pi/5))/16 = 0.389754..., independent 0.34375. This is a real extra contribution of a distributed correlated phase reference. The optimal entanglement was supplied, not manufactured for free. No universal comparison under arbitrary alternative reference preparations or reuse is claimed.

## 5. Arbitrary cyclic number transfer and general bounds

For n>=3, if a second phase environment permits only neighboring route overlaps on a cyclic arm graph, take H=I+q Adj(C_n), q>=0 such that H is PSD (q=1/2 suffices for all n>=3; q=1 works for n=3). Then W=M^2(nI+q A_cycle), where the reference moves unit charge only between adjacent cyclic gaps. The preceding hard-core-particle identity generalizes exactly: use x_i+1 as spacings of n particles on a ring with L=N+n sites, z_1=0 and z_j=sum_{i<j}(x_i+1). The strictly positive sine Vandermonde

    f(x)=product_{i<j} sin(pi(z_j-z_i)/L)

obeys the eigenvalue equation with

    lambda_cycle = 2 sin(n pi/L)/sin(pi/L).

Indeed the determinant of centered n consecutive waves (integer momenta for odd n, half-integer for even n) gives f times a constant phase, and the eigenvalue is the sum 2cos k_j. At the periodic wrap the boundary sign of the fermionic determinant and momentum parity cancel in the positive ordered wavefunction. It vanishes on collisions, and invariant translation reduces the equation to the spacing graph. Hence exact optimum M^2(n+q lambda_cycle)/D^2. This derives a cyclic generalized-Pascal phase graph from conserving transport rather than imposing a continuum frequency. For n>=4 it does **not** solve the all-pairs reference graph; that graph has additional shifts.

For the complete n-arm graph for any n, a simple rigorous pair of bounds on its Perron root is

    2(n-1) eta + (n-1)(n-2) eta^2 <= lambda_complete <= n(n-1) cos(pi/(N+2)),
    eta=cos(pi/(floor(N/(n-1))+2)).

Upper bound: each unordered pair of coordinates, with all others fixed, admits a path adjacency of at most N+1 vertices; apply its operator norm bound and sum over pairs. Lower bound: embed an (n-1)-dimensional box of side floor(N/(n-1))+1 using the last coordinate as slack; choose product sine reference on the box, yielding overlap eta for transfers involving slack and eta^2 for every pair of non-slack coordinates. Thus the deficiency from the unrestricted coherent limit is Theta(N^-2) for fixed n>=2, without assuming an exact higher-dimensional formula.

## 6. Verification and boundaries

Replay OPENBLAS_NUM_THREADS=1 python pascal.py. Verifier constructs the Toeplitz compression by explicit allowed difference counts, enumerates the actual paired-battery input/output labels, checks local and pair number conservation, verifies the direct environment Gram against the Rayleigh quotient, and compares Perron eigenvalues. Exact path/triangle eigenvectors tested through N=32, triangle slack through N=32, cyclic n=3..6 through N=8, complete-graph bounds n=4,5 through N=12, heterogeneous multiboson sector examples, and explicit fixed sender-total coherence obstruction.

The result distinguishes geometry of the possible number records from the ability to choose a positive phase reference on that geometry. It gives an exact finite resource capacity for a supplied number-conserving interface with discarded independent battery. It does not derive the battery from the W33 temporal commutation geometry or prove a general conservation-law resource barrier when reference recovery/feedback is permitted. A realistic optical test requires charge-conserving neutral-to-field transduction and calibrated fixed-number resources, not a purely mathematical identification of one excitation with all photons.
