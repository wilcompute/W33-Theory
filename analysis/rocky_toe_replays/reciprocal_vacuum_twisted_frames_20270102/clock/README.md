# Autonomous programmed clocks: holonomy-resolved locality and orientation doubling

The single-register sparse-logarithm theorem and minimum bandwidth are **prior repository results** in [polar_fugacity_arithmetic_20261222/clock.md](https://github.com/wilcompute/W33-Theory/blob/8a3aed03264fe11572c7a136d801d111a8b4c381/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/clock.md), independently replayed as the starting point here. This packet extends them to a time-independent local Hamiltonian that carries arbitrary exact unitary payload gates, including actual noncommuting intermediate payload dynamics and a nontrivial net gate. It supplies a sharp determinant obstruction even when the trace obstruction disappears, resolves the relevant memory size into eigenspaces of the gate monodromy, and proves a separate time-reversal orientation doubling result. It complements the prior [finite-range Dirac root theorem](https://github.com/wilcompute/W33-Theory/blob/8a3aed03264fe11572c7a136d801d111a8b4c381/analysis/rocky_toe_replays/exchange_selected_clock_memory_20270102/outside/README.md) and the latest arbitrary stabilizer-comb memory theorem in `reciprocal_dimer_memory_20270102/outside`. Unlike those, our clock is a finite periodic schedule, with a static Hamiltonian on the entire clock-and-payload Hilbert space.

External context: Cameron et al. [Universal state transfer on graphs](https://arxiv.org/abs/1310.3885) give the spectral characterization of universal perfect transfer; Connelly, Grammel, Kraut, Serazo and Tamon [Universality in perfect state transfer](https://arxiv.org/abs/1701.04145) give completeness theorems for circulant graphs of prime, prime-square and power-of-two orders and sparse composite counterexamples. Here we specifically require a global equally spaced unitary clock step with a specified payload schedule; the earlier in-repository scalar theorem was already more explicit on all prime-power periods. The new matrix-logarithm and time-reversal arguments concern this specialized architecture. No literature-priority claim is made. GitHub searches included "cyclotomic clock", "universal perfect state transfer", "clock holonomy prime power", "clock determinant logarithm", "holonomy eigenvalue clock logarithm", and "time reversal clockwise clock doubling".

## 1. Prior scalar graph theorem, and an energy-variance extension

Set hbar=1. For q orthogonal clock positions let S_q |j>=|j+1 mod q>. For any positive tick duration tau, require exactly exp(-i tau H)=S_q. Since H commutes S_q, it is circulant and its Fourier eigenvalues have form

    lambda_k = (2 pi/tau)(k/q+n_k), n_k integers.

For any nonzero ring hop r, put d=q/gcd(q,r), zeta=exp(2 pi i r/q). Because sum_k k zeta^k=-q/(1-zeta), the rth Fourier coefficient can vanish only if an integer polynomial in zeta equals 1/(1-zeta). The algebraic norm of 1-zeta in Q(zeta) is Phi_d(1). This equals p for a prime-power d=p^a and 1 otherwise. In particular the inverse is not an algebraic integer for prime powers, so those hops are mandatory in every exact logarithm. For other d each individual zero is possible by the integer polynomial (Phi_d(x)-1)/(x-1), evaluated at zeta. The simultaneously minimal support follows by Chinese remainder theorem (CRT).

Write q=prod_i m_i for its distinct prime-power factors m_i. Under CRT the shift increments every coordinate j mod m_i simultaneously. A sum of independent factor logarithms then produces the exact shift and has precisely all mandatory hops. Their graph is the Cartesian product of cliques K_(m_i), with degree sum_i(m_i-1) and q/2 times this degree many undirected edges. The compulsory ring range is exactly max_i (q/m_i) floor(m_i/2) for that minimal graph, at least q/3; any other generator may have larger range. Thus a bare chronological nearest-neighbor ring cannot realize this static exact cyclic tick for q>=4.

The existing bandwidth theorem also implies a useful uncertainty extension. Frequency eigenstates of every scalar log are flat in position. Consequently the energy uncertainty of the localized initial clock |j> is its spectral population variance. Sort the dimensionless energies tau lambda_k/(2 pi). Their differences are integer multiples of 1/q and their residues modulo 1 are all distinct. The sorted gap between neighbors is >=1/q; the identity Var= q^(-2) sum_(i<j)(a_i-a_j)^2 gives

    min_H tau² Var_j(H) = (pi²/3)(1-q^(-2)).

Consecutive sorted energies realize equality. If the generator has exactly the minimal hopping support, its eigenvalues on CRT Fourier coordinates are additive across the m_i coordinates. Differences in coordinate i have residues modulo 1 equal to all multiples of 1/m_i, up to a common phase; subtracting its value at zero fixes that phase. The same variance argument per factor, together with independence of those coordinates in the localized state, gives

    min_sparse tau² Var_j(H) = (pi²/3) sum_i(1-m_i^(-2)).
    min_sparse tau (lambda_max-lambda_min) = 2 pi sum_i(1-m_i^(-1)).

The variance minimum can be attained by centered or positive consecutive branches in each factor. The second formula is the prior spectral-width result. These are different resource measures from the mere clock dimension or branch count. The uncertainty is a property of a specified exact operational clock state and not an estimate of the physical vacuum energy.

For q=4 and q=7, the required complete graphs K4 and K7 have precisely 6 and 21 edges: the tetrahedral and Csaszar complete vertex adjacencies (or Szilassi complete dual face adjacency). This supplies a conditional *operational interpretation* of why such adjacency could be useful in an exact static clock; it does not select period 4 or 7, an embedding, a triangular or hexagonal face, or wave-particle physics. At q=12, a complete triangular genus-six candidate has 66 edges, but the minimal clock graph is K4 square K3, with only 30 edges. The two constraints therefore diverge at the next previously discussed complete polyhedral count.

## 2. General programmed clocks: the relevant memory is monodromy multiplicity

Allow a D-dimensional coherent memory at each clock position, and arbitrary unitary gates G_j. The desired static step on the full qD-dimensional Hilbert space is

    U = sum_j |j+1><j| tensor G_j,
    exp(-i tau H) = U.

The supplied G_j are the scheduled reversible operations, not irreversible measurements with an uncounted environment. A single fixed Hamiltonian runs this schedule repeatedly once initialized in the clock position basis, without a separate time-dependent gate list. Exact equal duration tau is an externally calibrated parameter; no origin of that duration is asserted.

Let V=G_(q-1)...G_0 be net monodromy on the payload. Choose Q^q=V by a spectral functional calculus so Q is scalar on each V-eigenspace. Define F_0=I, F_(j+1)=G_j F_j Q^(-1); F_q=I. The block-diagonal local frame F=diag_j F_j gives

    F† U F = S_q tensor Q.

Block-local changes of frame do not change which position-to-position Hamiltonian blocks are zero or their spatial range. Since H commutes its own exponential, the transformed H commutes S_q tensor Q and also U^q=I tensor V. Hence it preserves each monodromy eigenspace with dimension D_theta. On an eigenspace V=e^(i theta)I, global scalar shift theta/(q tau) removes the Q factor from the logarithm. The resulting Hamiltonian commutes S_q tensor I, is block circulant, and has arbitrary Hermitian D_theta-square Fourier blocks H_k with spectra

    (tau/2 pi) spec(H_k) = k/q + integers.

These blocks need NOT be simultaneously diagonalizable. This is where true coherent payload dynamics between exact ticks could evade the prior scalar theorem. The next results constrain precisely that escape.

### Trace obstruction

If a dressed block hop H_r= q^(-1) sum_k H_k zeta^k vanished, its trace would vanish. In units 2 pi/tau, tr H_k = D_theta k/q+N_k for integer N_k, so

    sum_k N_k zeta^k = D_theta/(1-zeta).

For d=p^a and p not dividing D_theta, the right-hand side is not an algebraic integer: its norm is D_theta^phi(d)/p, not an integer. Hence every prime-power-order hop of prime p not dividing the holonomy multiplicity must be present. In particular, with a simple eigenvalue anywhere in V, **all prior mandatory scalar hops return**, regardless of the total dimension of the payload. For a holonomy with simple spectrum (e.g. a nonidentity qutrit Pauli), an arbitrary memory of the same specified dimension cannot erase those graph edges.

If p divides D_theta, this trace obstruction alone disappears: use p/(1-zeta)=(Phi_d(zeta)-p)/(zeta-1), written via the corresponding integer quotient polynomial. Assigning N_k to any one branch realizes vanishing trace at the chosen offset. This does not construct a vanishing whole matrix block.

If in addition all Fourier blocks H_k commute, a shared eigenbasis exists and each fixed eigendirection has exactly the scalar branch form; every scalar mandatory hop returns on every direction. Thus to reduce the compulsory graph using a larger payload, the Fourier blocks must have genuine noncommuting intermediate dynamics. Simply tensoring hidden clock levels, or independently adding branch integers, is inadequate.

### Determinant memory/range obstruction even when the trace vanishes

Suppose the period is a prime power q=p^a. For each monodromy eigenspace put B_k=(q tau/(2 pi))H_k after removal of the scalar phase. Every eigenvalue of B_k is an integer congruent to k mod q. Its determinant b_k is consequently an integer. If the Fourier coefficient of the determinant at a primitive offset r (gcd(r,q)=1) vanished, Phi_(p^a)(x)=sum_(j=0)^(p-1) x^(j p^(a-1)) would divide the degree-at-most-(q-1) polynomial sum_k b_k x^k. Polynomial division forces equal coefficients across the p blocks of length p^(a-1), in particular

    b_0 = b_(p^(a-1)).

This is impossible. The first determinant is zero or divisible by p^(a D_theta); the second is nonzero with *exact* p-adic valuation (a-1)D_theta, because each factor is p^(a-1) modulo p^a. Therefore every primitive determinant Fourier coefficient is nonzero, even for payload dimensions divisible by p.

If H has cyclic block range R (all site-to-site blocks beyond cyclic distance R zero), B(k) has Laurent symbol with exponents between -R and R. Its determinant is a Laurent polynomial supported between -D_theta R and D_theta R, evaluated at qth roots (cyclic coefficients folded). Comparison to the forced primitive residues gives the exact necessary bounds

    D_theta R >= (q-1)/2,   q odd prime power;
    D_theta R >= q/2-1,     q=2^a >=4;
    D_theta R >= 1,         q=2.

For odd prime powers the offset (q-1)/2 is primitive. For powers of two >=4, q/2-1 is odd and primitive. The bounds concern the physical chronological ring, not arbitrary embeddings into a product graph. They are necessary, not sufficient or claimed optimal for D_theta>1.

In particular for an exact ternary-power cycle q=3^a, even a coherent memory D_theta=3^e satisfying the trace condition needs

    R >= ceil((3^a-1)/(2*3^e)).

For nearest neighbors R=1 and a>=2 this forces e>=a (since 3^(a-1)<(3^a-1)/2). Thus an optimal causal data memory of e qutrits, as certified by the previous comb theorem, cannot support arbitrarily long exact prime-power static schedules at fixed range. The determinant argument also identifies a distinction between total memory dimension D and the *smallest holonomy eigenspace dimension*: all the inequalities apply independently in each eigenspace. This is not the same as the previous finite-range Dirac root/channel-density theorem. Unlike that theorem, these matrix-log range bounds assume the full qD clock-plus-payload space is propagated exactly; they do not cover a return only on a small encoded subspace with other states participating during the tick.

### Exact interaction-rate obstruction, independent of memory dimension

The determinant arithmetic bounds only the placement of hops. A separate winding argument bounds their *strength* for any period q, not just prime powers. Again restrict to one dressed holonomy eigenspace and remove the constant scalar phase. Let H_r be the block-circulant hopping coefficients, and extend the discrete Fourier blocks to a continuous Hermitian trigonometric symbol H(k). For a ring use signed exponents of smallest absolute value; for an even-ring antipodal Hermitian coefficient split it equally between the two opposite exponents. Define

    V_H = sum_(r != 0 mod q) dist_q(r,0) ||H_r||.

Thus ||dH/dk|| <= V_H uniformly. This is a weighted interaction norm, not a supplied velocity. Our exact task is exp(-i tau H(k_j))=e^(-ik_j) I at k_j=2 pi j/q. On the continuous interpolation the relative propagator

    R(k) = e^(ik) exp(-i tau H(k))

has determinant winding D_theta, since det R=e^(i D_theta k-i tau tr H(k)) and tr H(k) is a single-valued continuous periodic real function. Consequently R(k) must have an eigenvalue -1 somewhere: otherwise a continuous principal logarithm exists on the entire circle, forcing zero determinant winding. At that k choose a unit eigenvector v with R(k)v=-v. The closest exact sampling momentum has R(k_j)=I and arc length at most pi/q. Duhamel's derivative formula gives ||dR/dk|| <= 1+tau V_H. The path of R(k)v on the complex unit sphere connects v to -v and has length at least pi (use the real inner product induced by the Hilbert norm). Hence

    pi <= (1+tau V_H) pi/q,
    BOXED:  1+tau V_H >= q.

If the block range is at most R0 and each block norm at most J, then V_H<=J R0(R0+1), giving q<=1+tau J R0(R0+1). For a nearest-neighbor chronological ring, tau ||H_1|| >= (q-1)/2. Increasing coherent memory dimension does not remove this bound; it requires larger weighted interaction norm, longer ticks, or relaxing the exact shift. It is not a speed theorem for clocks whose chronological labels are arranged differently in physical space.

The same argument works for an approximate block-circulant shift, with operator-norm sample error at most epsilon in [0,2]. At the nearest sample the vector R(k_j)v lies within epsilon of v, so its angular distance from -v is at least pi-2 arcsin(epsilon/2). Therefore

    1+tau V_H >= q [1-(2/pi) arcsin(epsilon/2)].

For approximate shifts, block-circulant H is an explicit assumption, not a consequence of approximate commutation. This bound is independent of Hilbert-space dimension and does not rely on the previous algebraic norm argument. It tests whether the time-independent local clock can become exact at fixed physical coupling and tick duration.

## 3. Time-reversal symmetry forces two orthogonal orientation branches

The preceding clockwise step is not realizable by a single scalar position-preserving time-reversal invariant Hamiltonian for q>=3: a real symmetric H has a symmetric exponential, whereas the oriented cycle is not symmetric. More generally let T be antiunitary, [T,H]=0, and let T preserve each physical clock position Hilbert space (it may act nontrivially on its internal records). Then T exp(-i tau H) T^(-1)=exp(+i tau H)=U†.

Suppose D-dimensional subspaces C_j at each position carry an exact forward cycle U C_j=C_(j+1), with any supplied unitary action on the data. Time reversal sends each C_j into a same-position reverse subspace Cbar_j=T C_j, with U Cbar_j=Cbar_(j-1). For any x in C_j and y in Cbar_j, Ux and Uy occupy distinct positions j+1 and j-1 (q>=3). Therefore unitarity gives <x,y>=<Ux,Uy>=0. These are orthogonal subspaces, requiring at least 2D internal channels at each position, or 2qD total. This argument needs exact stroboscopic propagation of those subspaces but does NOT require H itself to preserve the code during the tick. It does not apply if T reverses the location labels, or for q=2 when the two directions coincide.

The bound saturates for a bare reversible clock: take H_plus on the scalar or programmed space and H_minus=H_plus* on a second orientation channel. The antiunitary exchanging the two orientation channels and complex conjugating commutes their direct-sum H. The two stroboscopic cycles go in opposite directions. In a T-real basis this doubled Hamiltonian is real symmetric. This can be realized as number-conserving one-excitation hopping (complex weights on the graph for a single branch, paired conjugates for the two branches), and the register dimensions and locality bounds are explicit. T preserves physical position; if the system starts in a T-invariant state neither orientation is preferred. Two clock orientations are then a resource forced by exact directed scheduling under the stated symmetry, not a spontaneous selection of the arrow of time or a derivation of a physical clock rate.

## 4. Replay and scope

`OPENBLAS_NUM_THREADS=1 python autonomous_cycle.py` emits adjacent `autonomous_cycle.json`. The script uses ordinary Python exact integers, SymPy cyclotomic division, Fraction arithmetic, NumPy/SciPy numerical dynamics. It checks scalar graph support and energy variance for every q=2..128, 762 random scalar branch controls, 1,290 exact individually allowed trace-zero certificates over dimensions 1,2,3,5,9, and 220 prime-power determinant certificates. It separately builds 17 clock generators up through q=60, 16 time-reversal doubled clocks with actual opposite cycles, and 24 arbitrary noncommuting intermediate payload gate schedules with 1-,2-,3-dimensional monodromy eigenspaces (or six total channels). It also evaluates the dimension-independent winding interaction bound in all exact cases and 68 deliberately approximate scalar controls. Maximum matrix-exponential step residual 1.26e-14; maximum scheduled-gate residual 1.01e-14. The arithmetic proof is not a floating observation. The numerical schedules do not supply gauge dynamics, gravitational response, or a spontaneous choice of lattice dimension; the prior correlated spin clock provides an independent infrared host, not an identification with this finite exact digit schedule. The open task is to build exact or approximate local generators that evade the strict determinant bound using a larger dynamical code or relax exact tick distinguishability, and then couple the actual readiness operator to uniform measured lapse and common light/matter propagation.
