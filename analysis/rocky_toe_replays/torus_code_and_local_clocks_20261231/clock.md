# One world clock versus local quantum clocks: an exact locality discriminator, clock-frame repair and Pascal memory theorem

## Reconciliation and scope

We independently read the new parallel Pass 13164 (`645fbf9888623a1affe13a1f291adaf71436180b`), including `analysis/PASS13164_MANY.md`, the complete `toe_pass13164_grains.py` and associated clock and Newtonian-pull JSON. That calculation solves a supplied conformal Einstein constraint: the volume $V$ is the clock, the positive Hamiltonian is proportional to its extrinsic curvature, and its weak-field comparator contains a square root of total matter energy. Its two-grain quantum calculation compares square-root and linear time; it reports ordinary unitary norm and gravitational clustering. This new test deliberately turns off direct interaction and asks whether the square-root clock alone factorizes on disconnected matter registers. It does not test the full conformal equation or invalidate its Newtonian attraction computation.

Primary literature context: Höhn, Smith & Lock, [Equivalence of approaches to relational quantum dynamics in relativistic settings](https://arxiv.org/abs/2007.00580), distinguish covariant clock POVMs and temporal frames for quadratic clocks. Singh & Friedrich, [Emergence of Gravitational Potential and Time Dilation from Non-interacting Systems Coupled to a Global Quantum Clock](https://arxiv.org/abs/2304.01263), explore gravitational interactions from a global clock. Castro-Ruiz, Giacomini & Brukner, [Entanglement of quantum clocks through gravity](https://arxiv.org/abs/1507.01955), give a gravitational time-dilation entanglement mechanism including spatial separation. Husain & Pawlowski, [Time and a physical Hamiltonian for quantum gravity](https://arxiv.org/abs/1108.1145), supply a dust clock without a square-root Hamiltonian. None is evidence that the disconnected finite comparator below is a physical nonlocal force. The project-specific contribution is its closed-form discriminator, all-order expansion, extensive scaling, explicit clock-readout comparator and exact recoverability capacity in the equal-gap family.

## 1. Exact disconnected-register discriminator

For positive background energy $M>0$, define the calibrated generator
$$
f_M(E)=2\sqrt M(\sqrt{M+E}-\sqrt M).
$$
The calibration simply subtracts the vacuum phase and rescales the common parameter to unit derivative at zero energy; the Pass 13164 square-root model has this structure for fixed commuting energy levels and an integrated common clock factor. Set two noninteracting two-level matter registers to gaps $A,B>0$: $H_A=A |1\rangle\langle1|\otimes I$, $H_B=B I\otimes |1\rangle\langle1|$. The chosen common clock update is $\exp[-iT f_M(H_A+H_B)]$.

Its irreducible two-register phase coefficient is
$$
\eta_{AB}=f_M(A+B)-f_M(A)-f_M(B)
=-\int_0^A\int_0^B\frac{\sqrt M}{2(M+x+y)^{3/2}}\,dy\,dx<0 .
$$
Thus $AB\sqrt M/[2(M+A+B)^{3/2}]\le|\eta_{AB}|\le AB/(2M)$. Removing all independent local phase gates leaves controlled phase $-T\eta_{AB}$. In particular three independent witnesses agree exactly:
- Starting at $|++\rangle$, concurrence equals $D=|\sin(T\eta_{AB}/2)|$.
- Starting B at $|+\rangle$ while A chooses energy eigenstate 0 or 1, the trace distance between B's two conditional output states is exactly $D$.
- The Heisenberg commutator $\|[X_A(T),X_B]\|=2D$.

These identities follow by diagonal evolution, evaluating the two conditional relative phases on B, or the determinant of the normalized pure-state coefficient matrix. They are independent of graph distance because $f_M$ contains no graph metric. Local one-body rephasing or any state-independent invertible scalar reparameterization of time cannot make the nonlinear generator additive for an interval. Discrete revival times are not excluded. The derivative bound is strict for positive gaps. A differentiable function on an interval of independent energies would factorize all such phases only if affine.

135 explicit complex-matrix tests verified the formulas, maximum discrepancy $4.68\times10^{-15}$. At $A=B=T=1,M=8$, $\eta=-0.0525816769559636$, trace distance/concurrence $0.0262878098421844$; $M=128$ yields $0.001930493368277$. An additive comparison $U_A\otimes U_B$ gives zero identically.

This is a conditional-clock nonfactorization test, **not a demonstrated superluminal signal**. The operational interpretation assumes an independently controllable A preparation and B measurement relative to the very same ideal common clock. In gravity these are nontrivial gauge-invariant observable and causal-access assumptions. The original parallel model's torus is connected, whereas this test deliberately supplies disconnected matter Hamiltonians. True local physics must specify clock transport/constraint reduction and independent local observables before interpreting the coefficient as attraction.

## 2. Higher-order and thermodynamic obstructions

With $n$ independently supplied binary equal-gap cells, expand the reduced energy in products of occupancies $x_i\in\{0,1\}$. The coefficient of an order-$r$ monomial is the finite difference
$$
c_r=\sum_{j=0}^r (-1)^{r-j}{r\choose j} f_M(j)
=(-1)^{r-1}\sqrt{M/\pi}\int_0^\infty e^{-Mt}(1-e^{-t})^rt^{-3/2}dt.
$$
The classical square-root energy induces every order $1\le r\le n$, strictly alternating sign. This integral follows the elementary Laplace representation of the square root via convergent differences. It also proves that omitting higher connected terms from the global reduced generator is an approximation, not an exact local rewriting. At $n=10,M=16$, for example $c_2=-0.0285645129$ and $c_{10}=-8.14154737\times10^{-8}$. All ten coefficients were independently reconstructed using high-precision quadrature and finite differences plus eleven occupancy-weight reconstruction tests, maximum discrepancy $8.18\times10^{-38}$.

A large clock reservoir weakens each fixed-energy pair effect by $1/M$. But an extensive remote source can evade that limit: set $M=\mu n$, let one region choose zero or $n/2$ units of independently prepared internal energy, and use a unit gap in the receiver. For fixed $\mu>0$ and even $n$,
$$
\lim_{n\rightarrow\infty}\eta_{n/2,1}
=(1+1/(2\mu))^{-1/2}-1.
$$
At $\mu=1$ this is $-0.1835034191$, so the ideal conditional single-receiver trace distance at $T=1$ tends to $0.09162303031$. It is not eliminated by making the total system large at fixed mean energy density if the sender controls a finite fraction of its independently assigned energy. At $n=32768$, fixed pair eta is only $-1.52581\times10^{-5}$, yet the half-system response remains $-0.1834999427$. Tested 21 combinations through this size. No claim is made that such instantaneous global preparation or global conditioning is available in a physically causal cosmological setting.

## 3. Why clock choice matters: an exact frame repair in the static comparator

Classically, for $H=H_A+H_B$ independent of the clock, $\{O,f_M(H)\}=f_M'(H)\{O,H\}$. On each sharp conserved energy shell this merely changes the time parameter. More strongly, impose the toy quadratic constraint $p_V^2=M+H$ and choose its positive branch. The canonical change $P=p_V^2-M, t=V/(2p_V)$ satisfies $\{t,P\}=1$, turning the constraint into $P=H$. A sign choice of the clock coordinate selects the orientation of conditional evolution. The corresponding quantum spectral reparameterization on the positive branch is unitary with the Jacobian $dp_V/dP=1/(2p_V)$. A time POVM covariant with respect to $P$ is not the same physical readout as a POVM covariant with respect to $p_V$. In the static model the additive-energy clock then gives a product evolution for disconnected systems. This does not follow for the full time-dependent metric/wave Hamiltonian and is not a construction of native gravitational lapse dynamics.

A finite history-state experiment makes the distinction exact. Four equal-gap binary cells in product $|+\rangle^{\otimes4}$ have total weight $w=0,\ldots,4$. Couple a single five-dimensional clock spectral register by the isometry
$$
|x\rangle\mapsto |w(x)\rangle_C |x\rangle.
$$
For clock projection onto $L^{-1/2}\sum_w e^{itw}|w\rangle$, the conditioned matter state is $e^{-itH}|+\rangle^{\otimes4}$, an independent product; at $t=2\pi k/L$, these $L=5$ readouts form a complete Fourier projective measurement. Alternatively a projection onto $L^{-1/2}\sum_w e^{it f_M(w)}|w\rangle$ yields the square-root conditional state. Each of these latter settings is used as a separate binary projective test and is **not assumed to form a complete orthogonal clock basis**. Every individual success probability equals $1/5$. With $M=8$ and the readout labels $2\pi k/5$, the volume-clock conditional entanglement across the two-pair split rises to (0.0995382867) bits, while the additive clock conditional entropies are zero. Ten conditional states verified to $1.93\times10^{-16}$. Ignoring the shared clock gives the *same* matter marginal regardless of which measurement is used. This explicitly prevents reading the conditional nonfactorization as unconditional communication.

## 4. Clock uncertainty, recovery and a Pascal information capacity

Let a known or uncertain global time apply $U(T)=\exp[-iT f_M(H)]$. Exact correction for arbitrary unknown time $T$ is equivalent to correction of complete dephasing in the spectral projectors \(\Pi_w\) of $H$: $f_M$ is strictly increasing, so these are also its spectral projectors, and the finite set of exponentials spans the corresponding spectral algebra (linear independence of distinct frequencies). In particular, for KL code projector $P_C$,
$$
P_C\Pi_w P_C = a_w P_C,\qquad a_w\ge0,\quad\sum_w a_w=1.
$$
For any $a_w>0$, $\Pi_wP_C/\sqrt{a_w}$ is an isometric embedding of the logical code into the $w$ sector. Hence logical dimension $K\le\max_w\operatorname{rank}\Pi_w$. A maximal-energy-degeneracy eigenspace attains equality. General active codes are isometric copies of the same logical state spread over independently resolvable energy sectors; clock evolution acts only on that syndrome, and decoding exactly eliminates it. Thus a clock evolution cannot at the same time be an exactly correctable error of arbitrary duration and a nontrivial decoded logical gate of the same code, without adding a different observable/control.

For $n$ identical equally spaced $q$-level systems this maximum sector dimension is the largest coefficient of
$$
(1+x+\cdots+x^{q-1})^n.
$$
Symmetry and unimodality give its central coefficient (ordinary Pascal for $q=2$, trinomial for $q=3$). At 40 equal-gap binary cells the maximum logical dimension is (137846528820) (37.004 bits); at 40 equal-gap qutrits it is (934837217271732457) (59.697 bits). The binomial/trinomial coefficient sequence was generated exactly through 120 cells. Local CLT gives loss $\frac12\log_2 n+O(1)$ bits relative to $n\log_2 q$. With rationally independent single-cell gaps the energy sectors can instead be all one dimensional, leaving no nontrivial exactly clock-robust code. Protection here concerns only shared unknown clock evolution, not arbitrary local errors.

A nontrivial active code in four qubits encodes four dimensions as equal superpositions of isometric copies in weights 1 and 2. KL residual $1.11\times10^{-16}$; 41 arbitrary signed times recover random logical pure states with residual $3.52\times10^{-16}$. The maximal four-equal-qubit capacity is six dimensions (weight 2).

Clock uncertainty does not automatically erase conditional nonlocality. With Gaussian time uncertainty of standard deviation $\sigma$ around $T$, B's conditional beat frequency is $\omega_a=f_M(a+B)-f_M(a)$, so its coherence factor is $z_a=e^{-iT\omega_a-\sigma^2\omega_a^2/2}$. The trace-distance comparator becomes $|z_0-z_A|/2$. Finite uncertainty can leave it nonzero even when mean $T=0$: at $M=8,A=3,B=2,\sigma=1,T=0$, it is $0.0474513977$. Fifteen Gaussian quadrature checks agree to $2.29\times10^{-16}$.

Complete dephasing in the global total energy is special: it is also a convex mixture of shared *local* additive-energy rotations, because both $H$ and $f_M(H)$ have identical projectors. For equal-gap qutrits, three cells require seven equally spaced phases to reproduce that mixture exactly, residual $2.80\times10^{-17}$; an individual receiver cannot distinguish independent remote choices through that fully dephased channel. Full erasure of clock coherence therefore restores the local comparator but discards exactly the cross-energy coherence needed for clock dynamics. Within an exact clock-noise code, all retained logical information sits in degeneracies or in isometric copies and does not track the arbitrary clock error phase.

## Conclusion

Global volume is a viable supplied relational parameter in some expanding cosmological solutions, but the square-root generator by itself is neither a proof of local gravity nor a substitute for a local clock algebra. This calculation isolates a finite conditional nonfactorization independent of spatial separation; it also constructs the alternative additive clock readout in a static controlled history state. Operational clock access, local reference-frame transformation, full geometric backreaction, independent labs and continuum causality remain open. A robust next target is to derive the local clock POVMs and lapse from actual exchange records, and to test whether the same local clock recovery that preserves information also preserves genuinely reciprocal gravitational dynamics. In a fixed-energy comparator there is already a sharp tradeoff: arbitrarily robust clock-noise correction removes the same generator from logical evolution while protecting an exact Pascal or generalized trinomial number of degrees of freedom.

Replay: `OPENBLAS_NUM_THREADS=1 python clock.py > replay.json`; compare with `clock.json`. All tests are numerical finite checks of the displayed analytical identities and exact integer coefficient census. No empirical physical constants, chiral gauge theory, or TOE were derived; no physical clocks or hardware were used.
