# Autonomous compact packet clocks and a common bounded-velocity regulator

This pass builds on the previous [holonomy-resolved static clock theorem](https://github.com/wilcompute/W33-Theory/tree/ca59d8110567fceb3463dc3a346d01000ab08d1c/analysis/rocky_toe_replays/reciprocal_vacuum_twisted_frames_20270102/clock), particularly the dimension-independent interaction budget for a full exact static cyclic shift, and its [hybrid memory frontier](https://github.com/wilcompute/W33-Theory/tree/ca59d8110567fceb3463dc3a346d01000ab08d1c/analysis/rocky_toe_replays/reciprocal_vacuum_twisted_frames_20270102/outside). The original exact local fractional root obstruction is separate: [exchange-selected clock memory](https://github.com/wilcompute/W33-Theory/blob/83f599b7f8638fb423942592c7da866445a83ee6/analysis/rocky_toe_replays/exchange_selected_clock_memory_20270102/outside/README.md). We evade neither theorem in its hypotheses. We construct a finite, approximate, spatially expanded code with **exactly orthogonal** localized time labels and a fixed autonomous Hamiltonian. The same microscopic dispersion function yields free Maxwell, free vectorlike Dirac, and supplied linear spin-two regulator comparators with a common bounded group speed. The derivative/hopping polynomial and its shared normalization are supplied, not derived from a microscopic theory of the universe.

Precedents: Feynman hopping program and [Childs, Universal computation by quantum walk](https://arxiv.org/abs/0806.1972); quantum clock/control wavepackets in [Woods, Silva and Oppenheim, Autonomous quantum machines and the finite sized Quasi-Ideal clock](https://arxiv.org/abs/1607.04591). Project-specific claims are uniform code accuracy with guard-band B-spline packets, a bounded-velocity polynomial hierarchy, a shared higher-order Maxwell/Dirac/TT derivative and resource limitations. No literature-priority claim. Repository searches included wavepacket/clock, B-spline, majority polynomial, and separate-axis Wilson terms. Existing B-spline work concerns winding/symplectic tape and compact gauge interpolation, not this packet clock; prior wavepacket and common-cone work establishes the importance of approximate cones and the r=1 staggered linear spin-two regulator. We explicitly credit these rather than claiming wavepacket clocks or linear first-class gravity as new mathematics.

## 1. A high-order stencil with an exactly bounded group velocity

Set lattice spacing and hbar to one. For r>=1 define the binomial-majority polynomial

    P_r(x) = sum_(j=r)^(2r-1) binom(2r-1,j) x^j (1-x)^(2r-1-j).
    g_r(k) = 2 P_r((1+cos k)/2) - 1.
    h_r(k) = integral_0^k g_r(t) dt.

For x in [0,1], P_r(x) is a binomial tail probability. The exact identity P_r(x)+P_r(1-x)=1 gives g_r(k+pi)=-g_r(k), so its constant Fourier term vanishes. Therefore h_r is an odd periodic finite trigonometric polynomial

    h_r(k)=sum_(s odd, 1<=s<=2r-1) a_s sin(sk),

with rational coefficients. For r=1, h_1=sin k; r=2 gives h_2=9 sin k/8 - sin(3k)/24. The gate-free continuous-time excitation Hamiltonian with this symbol is Hermitian, finite range R=2r-1, and has |d(v h_r)/dk| <= v exactly, with equality at zero. This differs from standard high-order centered differences (which can overshoot reverse group speed). The gain is not achieved by shifting energy branches. The polynomial retains one tangent chirality with a partner negative-velocity region; it is not an exact isolated chiral field.

For y=sin²(k/2), the probability of r or more failures among 2r-1 trials is at most binom(2r-1,r) y^r (union bound over all r-subsets). Thus for |k|<=pi,

    |k-h_r(k)| <= [2 binom(2r-1,r)/(4^r (2r+1))] |k|^(2r+1)
                 <= C_r |1-exp(ik)|^(2r+1),
    C_r = [2 binom(2r-1,r)/(4^r (2r+1))] (pi/2)^(2r+1).

The first bound integrates the binomial tail and uses |sin(t/2)|<=|t|/2; the second uses |k|<=(pi/2)|1-exp(ik)|. The leading coefficient of 1-h'_r(k) is exactly 2 binom(2r-1,r)/4^r times k^(2r), so the order of this flattening is exactly 2r. Finite Laurent coefficients are checked by symbolic rational arithmetic.

## 2. Static local programmed dynamics, no time-dependent gate list

For q>=2 distinguishable logical times and an integer b>=1, put m=2r+1, ell=(m+1)b and L=q ell physical ring positions. Define the unnormalized discrete B-spline packet

    f = box_b * box_b * ... * box_b       (m+1 convolutions),
    box_b(x)=1 for x=0,...,b-1 and 0 otherwise.

Its support is exactly ell-m sites, from 0 to ell-m-1. Let E_j send an arbitrary payload to the normalized physical packet |f_j>=T0^(j ell)|f>/||f|| in cell j, T0 the bare shift. These q clock states have exactly disjoint support, orthogonal under arbitrary payload encodings. The last m sites in each cell are a guard band, not an uncounted record. If D0=I-T0,

    D0^m f = (I-T0^b)^m box_b,
    ||D0^m f||² = b binom(2m,m),
    ||f||² >= b^(2m+2)/[(m+1)(b-1)+1].

The difference consists of m+1 disjoint boxes weighted by binomial coefficients; the norm identity follows from the convolution polynomial. The inequality is Cauchy on the packet support using ||f||_1=b^(m+1). Thus

    eta=||D0^m f||/||f|| <= sqrt((m+1) binom(2m,m)) / b^m.

Its difference support covers exactly ell sites and still cannot overlap another translated packet. This makes the accuracy certificate a uniform operator-norm bound on the entire q-dimensional encoded clock subspace, not just one lucky packet.

Now let arbitrary supplied unitary payload gates G_0,...,G_(q-1) be installed as boundary edge transports. Define a **single unitary shift** T: advance by one physical site and carry the payload unchanged except at the last site of each cell j, where the forward hop applies G_j. T is unitary for any holonomy and gates need not commute. The actual static Hamiltonian is

    H = v sum_s a_s (T^(-s)-T^s)/(2i).

Every hopping block is fixed in space; because R<ell, a hop crosses at most one programmed boundary, applying its actual gate or inverse. No nonlocal payload root, global monodromy logarithm, or externally timed gate application is needed. If gates act on one or two payload registers, the crossing hopping blocks act on those registers; the conditional hopping interaction and graph are supplied. A constant scalar shift can make this one-particle Hamiltonian positive without affecting relative dynamics; return phase then must be tracked.

The ideal tick is T^ell: E_j is mapped to E_(j+1) G_j exactly. Set tau=ell/v; for n ticks actual autonomous time evolution is exp(-i n tau H). At an eigenphase T=e^(-ik) the discrepancy from T^(n ell) is bounded by n ell |h_r(k)-k|. Spectral calculus gives

    ||(exp(-i n tau H)-T^(n ell)) E||
       <= n ell C_r ||(I-T)^m E||
       = n ell C_r eta
       <= n (m+1) C_r sqrt((m+1) binom(2m,m)) b^(-2r).

E is the isometry over all q time labels and full payload. In the equality, the m-step differences never cross an edge carrying G (guard band remains inside each cell). Resulting difference packet columns stay disjoint and are exact norm-scaled isometries. No restriction is placed on monodromy eigenvalues or memory dimension. The operator-norm bound also holds when tensored with any spectator reference and thus controls readout error and fidelity for entangled payload. For an initial localized time, the probability of the wrong output cell is at most the square of the one-vector error. No continuous monitoring is assumed; actual measurement generally changes the clock state, and position measurement need not commute H. This proof does not derive an independent closed measurement reference.

For full-cycle error <=epsilon, take b at least ceil([(q/epsilon)(m+1) C_r sqrt((m+1)binom(2m,m))]^(1/(2r))). At fixed r and primitive speed v, L=O(q^(1+1/(2r)) epsilon^(-1/(2r))): construction pays spatial size and tick duration tau=ell/v. This is an upper bound, not a lower bound or an optimal architecture. No conflict with prior full-position winding theorem: target is a stride-ell operation only on a prepared subspace, full-space errors can be nearly 2, and physical tick duration grows with packet width.

The exact q logical labels can be read as disjoint physical cells even though the clock trajectory between labels is a spreading packet. Group speed at k=0 is v and the entire dispersion has group speed magnitude <=v. This is a maximum group-velocity bound in the homogeneous/twist-dressed one-particle model, not exact finite signal support or a universal Lieb-Robinson cone, nor an observed value of c.

### Verified numbers

For every r=1..5, b in {3,6,12,24,48} and q in {3,7,12,40}, check exact integer packet/difference norms and 1, q and 2q tick errors. For each test the code operator norm is computed from its circulant Gram matrix: translated packet error columns have discrete momentum aliases, so squared norm is q times the maximum sum of squared error weights over momentum indices congruent mod q. Small cases verify directly by matrix SVD. Nine independent genuinely noncommuting gate schedules (q up to 7, payload d up to 3, nontrivial holonomy) run with actual finite covariant shift and sparse Hamiltonian exponential for one and q ticks; exact locality and guard-band derivative Gram identities verified. Table of q=40 actual full-cycle worst encoded state norm errors:

| r | R | b=12 | b=24 | b=48 |
|---:|---:|---:|---:|---:|
|1|1|0.733635|0.251896|0.0680498|
|2|3|0.0198301|0.00126439|8.22937e-5|
|3|5|0.000429490|7.08942e-6|1.13515e-7|
|4|7|9.95570e-6|4.14789e-8|1.66902e-10|
|5|9|2.41044e-7|2.53651e-10|2.62546e-13|

Conservative proved bounds in the JSON are larger. In finest/highest-order cases numerical precision limits the residual; we do not infer more digits.

## 3. Live quantum memory versus retained archive

A reversible closed programmed payload cannot simply discard unused degrees of freedom at every temporal cut. The previous exact hybrid frontier theorem tells us minimal active memory, not storage of all previous output/environment records. A finite channel schedule can be dilated into unitary gates on fresh ancillas and retained discarded systems, then installed by this construction. However all inactive archives, initialized ancillary systems and data wires are still physically counted in payload. Exact optimal live memory does not imply exact perpetual finite closed memory; repeated q-cycle operation will not regenerate fresh pure ancillas unless reset is supplied.

We implement a five-qutrit payload (A,B,C,M,R, dimension 243) and spectator reference entangled initially with A, with B,C fixed and M,R zero. Three supplied reversible gates: (1) SWAP A with M, retaining A coherently; (2) controlled add M into B and copy M's basis label into archive R, dephasing M when R is unavailable; (3) use M as control into C, then reversible subtract R from M to clear live register while R retains its record. R is counted physically and accessed for this last uncompute, not an entirely inaccessible archive throughout. The ideal live-reference negativity at the three stages is 1,0,0; live ranks are 3,3,1. Directly evolve the 21,870-dimensional clock plus payload with q=3,r=2,b=5 and spectator reference. Actual input-state norm errors at three ticks are 0.0164204,0.0325643,0.0482212, below proved bounds. This is a demonstrator of integrated clock and record mechanism, not a globally optimal archive, exact reset or correlated noise proof.

## 4. The same stencil generates a doubler-free-in-momentum common cone

There is an exact half-angle dual of the clock polynomial:

    d_r(k)=2 h_r(k/2).
    pi_r(k)=d_r(k) cos(k/2),
    w_r(k)=d_r(k) sin(k/2).

Because h_r contains only odd sine harmonics, d_r is antiperiodic under k->k+2pi, and both pi_r and w_r are ordinary periodic finite trigonometric polynomials. They have the exact local combined symbol

    D_r(k)=w_r(k)+i pi_r(k)
          =sum_(s odd) a_s [ exp(i(s-1)k/2)-exp(-i(s+1)k/2) ].

The derivative stencil has real rational coefficients and coordinate range r (versus 2r-1 for the clock). At r=1 it reduces to familiar 1-exp(-ik). As P_r increases monotonically with x, g_r(k)>0 for |k|<pi/2. Thus d_r is strictly positive on (0,pi], odd on BZ, and vanishes only at zero. Its derivative magnitude <=1. This gives a shared cone by construction without choosing a new relative velocity for each sector.

### Noncompact linear Maxwell

On ordinary 3D cubic torus use D_i=D_r(k_i), and finite-range curl C=A->D cross A. Gradient is A->D lambda and C D=0 by commuting scalar symbols. Exactly

    C† C = (sum_i |D_i|²) I - D D†,
    spec(C† C) = {0,q,q}, q=sum_i d_r(k_i)^2.

At nonzero momentum there are precisely two transverse polarizations; longitudinal one pure gauge. For canonical quadratic H=(|E|²+v² |C A|²)/2 and Gauss D†E=0, this gives omega=v sqrt(q). This is supplied noncompact quadratic Maxwell regulator, not proof of a 3D interacting compact photon pole.

### Free Dirac with a single momentum node

Take seven mutually anticommuting 8-by-8 Hermitian Clifford matrices {alpha_i,beta_i,beta_0}. Construct

    H_D(k)=v sum_i [pi_r(k_i) alpha_i+w_r(k_i) beta_i]+m_phys beta_0.
    H_D²=(v² sum_i d_r(k_i)²+m_phys²) I.

The massless spectrum has one zero-momentum node and no other BZ zeros. Positive and negative levels each have multiplicity four. **This is eight-component vectorlike matter, not one irreducible four-spinor Dirac species.** It avoids extra momentum nodes while retaining internal continuum multiplicity. In this particular separable ansatz with independent axis functions and scalar square, Clifford enlargement is necessary: odd/even symmetry in each k_i and independently varying momenta force all distinct cross anticommutators to vanish. On one axis at k=pi, pi_r=0,w_r !=0, hence beta_i²=I; generic small nonzero ±k gives alpha_i²=I and {alpha_i,beta_i}=0. Mixed-axis coefficient independence gives all six anticommutators zero. Complex Cl6 requires matrix dimension at least 8. This is a no-go for four-component exact scalar-square separable-axis realization, not other mixed-momentum or non-Clifford constructions.

Maxwell and massive Dirac energies E obey

    |grad E|² = v^4 sum_i d_r(k_i)^2 d_r'(k_i)^2 / E² <= v²

where differentiable. Massless modes approach speed v at small momentum. And d_r(k)=k+O(k^(2r+1)), giving a matched dispersion to arbitrarily high finite order by increasing range r. This is an explicit full-BZ bound, not a fitted continuum slope. Dirac/Maxwell coefficients are rational polynomial functions of same clock stencil; shared primitive v, field content, coframe and cubic geometry still supplied. Complex target topological/anomaly and interacting electromagnetic constraints remain open.

Numerical checks every momentum of cubic sizes 4,7,12,19, r=1..5, total 44,970 momenta. Rational gradient identity, zero count, all Maxwell eigenvalues, seven-matrix Clifford identities, complete Dirac eigenvalues for mass 0,.17,1, group speed verified. r=1 axis relative dispersion error at L=19 is .00455038; r=2..5: 5.56955e-5,9.00242e-7,1.66234e-8,3.31981e-10.

### Linear tensor constraint extension (not nonlinear gravity)

Previous exact staggered spin-two construction used 2sin(k/2) in place of ordinary k. Since d_r has same antiperiodicity, same placement of diagonal h_ii on sites, off-diagonal on pair-midpoints and vector constraints on link-midpoints allows finite-range differences with symbol i d_r between staggered positions. Indeed D_r(k)=i d_r(k) e^(-ik/2), so above real Laurent derivative is same half-staggered operator after rephasing. All derivatives commute.

For nonzero momentum label t=(d_1,d_2,d_3), q=t·t, use normalized Frobenius coordinate basis on symmetric metric h and conjugate p. Linear constraints are C=tᵀh t-q tr h and M_i=(p t)_i. With supplied kinetic p:p-(tr p)²/2 and potential

    B[h]=q||h||²−2||h t||²+2(tr h)(tᵀh t)−q(tr h)²,

Hamiltonian H=(kinetic+v² B[h])/2 gives exact first-class Poisson brackets {C,M_i}=0, Cdot=t_i M_i, Mdot=0. On transverse traceless coordinates there are two canonical pairs with H_TT=(||p||²+v² q||h||²)/2 and frequency v sqrt(q), precisely Maxwell dispersion. Fourier half-stagger placements ensure finite-range real space terms; no nonlocal TT projector is part of Hamiltonian (used only for diagnostics). Check ranks, brackets, preservation and frequencies in 10,660 nonzero momentum cases r=1..5 and L=4,7,12, maximum residual 1.69e-14 at v=1, exact analytic identities for every v. This is a high-order extension of the supplied linear regulator; no new nonlinear Einstein constraints, gravitational sources, or spin-two selection from primitive dynamics claimed.

## Replay

Run OPENBLAS_NUM_THREADS=1 python packet_clock.py, python common_cone.py, python spin2_cone.py. Each writes adjacent frozen JSON. Scripts use NumPy, SciPy and SymPy; exact integer/rational arithmetic for stencil and packet and finite numerical matrix calculations. Primary mathematical/physical context includes [Yee, Numerical solution of initial boundary value problems involving Maxwell's equations](https://doi.org/10.1109/TAP.1966.1138693), [Wilson, Confinement of quarks](https://doi.org/10.1103/PhysRevD.10.2445), and repository's staggered linear ADM reduction. No hardware verification, cosmological interpretation, measured c or Newton constant, non-Abelian/gauge-dynamical matter, physical merger of clock and photon, or experimental TOE claim. Concrete advance: local programmed approximate ticks with exact distinguishable labels, explicit space/time error budget, and multiple supplied free-field sectors sharing an exact bounded group-speed regulator.
