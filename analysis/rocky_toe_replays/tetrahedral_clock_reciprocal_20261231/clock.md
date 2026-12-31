# Native screened flux loops, geometrical sign and an autonomous circulation clock

Baseline c86873c9c6d652dd43f954ec6d843f039710accc Life 0.112, prior clock.md (native matter-link penalty and transfer) and exchange_geometry.md (color-blind bosonic circulation with oriented scalar). This pass studies a source-free spatial loop of identical screened ternary flux blocks. It derives a weak history-transfer obstruction, a signed geometric phase, a native repair that restores comparable transfer order, and an actual stationary circulation-clock Hamiltonian. All physical microscopic interactions in the construction are positive pair swaps plus scalar energy offsets and small local coefficient adjustments. Numerical simulations are complete 27/81-dimensional leading-order screened effective models, not dense 18/24-qutrit microscopic simulations.

## 1. The source-free Gauss loop comes from the same microscopic screened contacts

Assign a screened six-qutrit ternary flux block to each oriented link of a triangle or square. Let n_i=E_i+1 be a label 0,1,2. At a source-free vertex, conservation requires incoming and outgoing E equal. Use the previous positive physical pair weights w=u u^T+2, u=(0,0,1,1,−2,−2), between consecutive link blocks, at strength g. The leading virtual interaction on each link-link contact is

    K2(w)=−(28/3+6n_i)(28/3+6n_j)/12.

The full positive microscopic Hamiltonian retains every six-qutrit parent. A degree-two vertex needs the local counterterm 3n_i²+(28/3)n_i+(28/3)²/12, in units g²; all diagonal local functions are realizable by native S23 and S45 coefficients plus an identity. Then the entire leading g² energy is exactly

    H_G=(3/2)Σ_(cyclic i)(n_i−n_(i+1))².

Its zero-energy sector is three circulation histories |q,q,...,q>, q=0,1,2. The first constraint violation has two domain walls, so gap=3g² for both triangle and square. This is a source-free gauge constraint model; no charged dynamical vertices are added in this pass.

## 2. A native static perturbation produces a weak history edge at higher order

Use the same positive contact modification between every consecutive link pair,

    g(w+η d), d_22=d_44=1, all other d_ij=0.

Here indices are physical constituents in different screened blocks. η>0 is small. The entire second-order screened Hamiltonian on m link blocks is exactly

    H_eff/g²=H_G+η V1+η² V2,

where the pair contribution to V1 is K2(w+d)−K2(w)−K2(d), and V2 has K2(d). Cross terms between different contacts vanish at this order by singlet selection. Native identical local diagonal adjustments cancel the first-order diagonal history energies and second-order history self-energies. No arbitrary history coupling is inserted.

There is a precise selection rule: the mixed covariance F_i=Σ_k u_k M_ki between Q_u and a residual constituent has no matrix element between n=1 and n=2. These labels differ in BOTH disjoint pair parities (+,-) and (-,+); Q_u is invariant under both parities, while a single local generator can change at most one. Thus V1 cannot implement a direct 1↔2 change of an individual clock. The simultaneous two-clock flip elements of the chosen pair V1 are −1/3 for 0↔1, zero for 1↔2, −1/12 for 0↔2.

We fully diagonalize the 27D and 81D effective Hamiltonians (3 or4 flux blocks). To derive the actual weak-link order without numerical fitting, use the canonical graph-subspace downfold in η. For bare history projector P and complement Q, H_G|_Q=D, write A=PHP, C=QHP, D(η)=QHQ. The invariant low space is the graph of X satisfying

    C + D(η)X − X A − X C†X=0.

Its first three coefficients are X1=−D^−1 C1, X2=−D^−1(C2+D1X1), X3=−D^−1(D1X2+D2X1−X1 A2−X1 C1†X1). The canonical Hermitian effective matrix uses (I+X†X)^(±1/2), yielding H4=B4+[X1†X1,B2]/2 with B2=A2+C1†X1 and B4=C1†X3+C2†X2. This is the actual perturbative expansion of the native leading Hamiltonian; no separate desired transition graph is supplied.

The 1↔2 history edge vanishes at η² and η³ and is nonzero at η⁴. The exact coefficient matrices are constructed in the verifier; the following are displayed numerical values in the chosen real energy basis:

    spatial loop     t01/η²           t02/η²           t12/η⁴
    triangle          +.7332959212      −.02864437192     −.000252240195
    square            −.1481481481      −.002314814815    −.000294710219

Actual canonical low-band matrices at four η values confirm the predicted limits. At η=.05, triangle band gap 2.8972845g² and worst bare-history overlap .9975547; square gap 2.8472449g² and overlap .9970282.

## 3. A geometric sign distinguishable by coherent interference

A real three-state circulation-history hopping matrix with all three nonzero links has gauge-invariant phase

    arg(t01 t12 t20),

since diagonal rephasing of its history states cancels in the product. The above triangle has phase zero and square phase π at sufficiently small positive η; individual hopping signs alone are basis-dependent. This geometrical distinction is a phase in the *synthetic circulation-history graph*, not automatically a Wilson magnetic flux threading the original spatial loop. The original spatial model was real and no time-reversal-breaking Chern response is claimed. The weak link is too small at low η to use as a balanced coherent clock without repair.

## 4. Native repair: a controlled local parity transition supplies the missing edge

On each link choose the real symmetric logical operator L=|1><2|+|2><1|, and introduce its static coefficient f√η in the screened effective Hamiltonian, f=.4. This operator is physically implementable by the six residual pair swaps: on the sign-standard S4 representation these span all real symmetric 3×3 matrices. Solving the explicit six-by-six linear system gives the native coefficients; adding a common positive offset shifts only a scalar, as the sum of the six swaps is −2I. The positive weights are frozen in the microscopic Hamiltonian at strength g²f√η. They commute with each parent and are not a repeated phase pulse.

For the square, transition |1111>→|2222> via four local flips borrows constraint energy at each intermediate. Of the 24 shortest histories, 16 have contiguous flipped pairs halfway (two walls, cost3), and eight have split flipped pairs (four walls, cost6). First and third intermediate costs are always3. Thus

    t12 = −(16/27+8/54) f⁴ η² = −(20/27) f⁴ η².

The other two leading amplitudes remain unchanged: each requires changing all four zero labels through two pair moves, and the added local field never touches label zero. Mixed lower-order contributions to 1↔2 do not occur because V1 lacks the one-link 1↔2 transition. With x=√η the full canonical graph expansion for H_G+xL+x²V1+x⁴V2 (including link-local diagonal counterterms at x²,x⁴) independently verifies zero x² and x³ history matrices, and the predicted x⁴ matrix. Thus on the repaired history band, in units g²η²,

    t01=−4/27,   t02=−1/432,   t12=−20 f⁴/27≈−.018962963.

All three transfers now occur at the same perturbative order and the π product sign persists. Four exact 81D diagonalizations verify the repaired effective matrix and finite-band protection; at η=.05 gap2.799934g² and worst overlap .9934975. A positive centered flux cost .05 in the dimensionless history matrix, comparing its π phase to an externally sign-reversed same-magnitude zero-phase benchmark, gives maximum transition-probability contrast .0139666 on a tested time grid. The opposite-sign comparator here is a diagnostic, not a second native square implementation. The three energy eigenvalues differ for the two phases. No accidental equality of graph counts is being used.

## 5. A stationary coherent circulation clock with positive flux stiffness

The repaired square history has three coupled flux levels. Instead of suppressing the flux energy entirely, add a supplied positive cost κ(q−1)² and a linear bias a(q−1), distributed equally among the four native link Hamiltonians. These are local diagonal swap functions as above. In units g²η² take κ=.02. Up to a common scalar the traceless 3×3 history Hamiltonian is

    K_clock = K_ring + diag(κ/3−a, −2κ/3, κ/3+a).

For equal level spacing it suffices to impose det K_clock=0. This is an ordinary quadratic equation in a; its small real solution for the constructed ring is a=−.0074807989985. The exact specified leading eigenvalues are −Ω,0,+Ω with Ω=.15000707256. The Fourier time states in the energy basis cycle under the static Hamiltonian at interval 2π/(3Ω)=13.9619757/(g²η²), residual 7.1e−16. The positive cost, bias and geometric phase are retained jointly; the matching condition is a supplied calibration, not a symmetry-derived universal constant.

More strongly, one need not assume the limiting history-only Hamiltonian at finite η. For four η values, choose the single native linear bias by equating the two actual energy spacings of the lowest three eigenstates of the complete 81-dimensional leading Hamiltonian (including all Gauss-violation states and the positive cost). At η=.01 the calibrated bias is −.01792006980, the band gap 2.89738424g², worst bare Gauss overlap .99917548, and tick interval 12.86026282/(g²η²). Direct full 81D static evolution yields the cyclic clock isometry residual 5.42e−11. At η=.005 the overlap increases to .99961629, with interval 13.37446122/(g²η²). These are numerical finite-η calibrations, not exact interval-certified root bounds. The initial coherent dressed clock state still has to be prepared. No repeated timing pulse is needed after initialization.

The bare aligned four-block history is protected against a known single physical qutrit erasure by the underlying screened blocks, but erasing an entire link destroys history phase (as in energy_flux_clock.md). The dressed low band has a calculable approximate overlap, not proven exact recovery. Motion of all four flux labels changes the circulation while preserving the source-free Gauss condition in the projected history description. The microscopic native Hamiltonian is static and conserves total interacting energy; the local integer Gauss constraint is energetically selected rather than an exact full microscopic symmetry.

This work uses the same screened blocks as previous matter clocks and flux links, but an 81D leading effective simulation is not a direct 3^24-dimensional microscopic evolution. Higher physical orders O(g³), especially over clock time O(1/(g²η²)), require sufficiently small g relative to η². No universal clock scale, gravitational metric, or Maxwell limit is inferred. Next steps include charged vertices on the loop, interference of physical Wilson paths, and a microscopic exactly protected gauge constraint.

Primary context: native quantum-link ring exchange https://arxiv.org/abs/1407.6066 and synthetic dimension gauge phases https://www.nature.com/articles/s42005-024-01636-3. Standalone clock.py replay passed using NumPy/SciPy.
