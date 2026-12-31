# Geometry-clock readout under conservation: optimal reference scaling and exact stationary escape

Baseline: previous clock_spectrum.md (two calibrated irrational times determine a finite Hamiltonian up to phase/energy zero, with sharp Fibonacci worst-case alias scaling), native_clocks.md (the two identical-strength P2/P4 hopping clocks with frequency ratio phi, and four-level complementary stationary history), and the autonomous triangular bank revival in activation.md. This pass asks which phase information can actually be sampled without a nonconserving external reference, and how to make the readout coherent using the prior fixed interaction. We distinguish independently prepared clock states from pre-correlated stationary histories. No external phase is silently supplied by a measurement device.

## 1. Exact conservation resolves the two frequencies as separate charges

In the selected P2 and P4 opposite-energy eigenstates, shifts of energy origin give two-state spectra 0,2J and 0,2 phi J. Here phi=(1+sqrt(5))/2 comes from the integer adjacency of P4, not an added unequal hopping coefficient. Let a,b in {0,1} be the two clock energy occupation labels. Joint clock energy is 2J(a+phi b). We test the operationally simple pair of independent balanced phase readouts: four equally likely signal states

    |psi_(s,t)> = (1/2) sum_(a,b=0,1) (-1)^(sa+tb)|a,b>, s,t=0,1.

These are the two equatorial sign bases relative to the coherent reference's phase convention. Arbitrary fixed equatorial phase offsets are equivalent by diagonal energy-preserving unitaries. This is a four-hypothesis discrimination problem, not full single-shot estimation of continuous clock angles, nor a bound on every possible Hamiltonian tomography protocol.

Suppose the auxiliary reference has levels 2J(n+phi m), n,m integers in a finite set, with arbitrary complex normalized amplitudes c_nm. Exact additive conservation means a+n and b+m are individually conserved integers: irrationality forbids equality of distinct integer pairs. A POVM commuting with total energy is block diagonal in these two conserved labels. Such POVMs are precisely the measurement class implementable using invariant pointer initialization and exactly conserving interactions followed by pointer-only invariant readout (we need only necessity for the bound; an explicit measurement suffices for attainability). Energy degeneracies may be present; one replaces each c_nm by a vector with norm |c_nm|, with identical formulas.

More generally any finite reference energy spectrum decomposes into cosets of the additive subgroup 2J(Z+phi Z) of R; within each coset fix an origin and label levels by unique integer coordinates. Total energy blocks of different cosets never coincide, so their mutual coherences do not assist these readouts. This includes arbitrary energy-matched ancillary degrees of freedom if their combined finite Hilbert space is counted in the reference. No restriction that the spectrum itself is an exact rectangle is needed for the universal bound below.

## 2. Exact optimal phase discrimination with a finite reference

At fixed total pair (x,y), the four signal hypotheses have unnormalized amplitudes

    v_(s,t)(a,b) = (-1)^(sa+tb) c_(x-a,y-b)/2,

where missing reference levels have amplitude zero. Let r_ab=|c_(x-a,y-b)| and eta_ab its phase. The optimal conditional block measurement is the sign-Fourier POVM with vectors

    u_(s,t)(a,b) = (-1)^(sa+tb) eta_ab/2.

On the present basis states these four POVM elements sum to the identity; the outcome probabilities correctly include missing boundary levels. This is optimal even over arbitrary conserving joint POVMs. Proof: average any block POVM over the Z2 x Z2 sign group to obtain a covariant POVM of the same success. Its seed has each diagonal entry 1/4, because summing all sign conjugations must give identity. Positivity implies every off-diagonal magnitude at most 1/4. Its objective is therefore at most (sum r_ab)^2/16, attained by the specified rank-one phase-aligned seed. Summing orthogonal total sectors yields the exact answer

    P_opt(c) = (1/16) sum_(x,y) (sum_(a,b=0,1)|c_(x-a,y-b)|)^2.

Reference phases are immaterial to the mathematical optimum because the POVM can match them (the convention for known supplied reference preparation). For a rectangle of d1 x d2 levels, the quadratic form is a tensor product of the tridiagonal matrices M_(d1),M_(d2) divided by 16, with diag(M)=2 and adjacent offdiags=1. The largest eigenvalue is thus

    P_opt(d1,d2) = cos²[pi/(2(d1+1))] cos²[pi/(2(d2+1))].

The maximizing envelope is the product of normalized discrete sine vectors sin(pi(n+1)/(d1+1)) and sin(pi(m+1)/(d2+1)). This trades size directly for genuine independent phase information while conserving energy. For d1=d2=64 (4096 reference sectors), the success is 0.9988325677558675, with no heuristic optimization.

The rectangular ladder can itself be supplied using d1-1 copies of P2 and d2-1 copies of P4, each in the two opposite-energy eigenstates (one fixed excitation per graph copy). Symmetric Dicke states indexed by occupation count provide each ladder's levels, with their gaps from identical microscopic J. Their coherent sine envelopes are supplied resources, not produced spontaneously from blank eigenstates. The actual graph-clock Hilbert space may be much larger than the used d1*d2 coherent-sector dimension.

## 3. Arbitrary finite-reference dimension bound (sharp scaling)

The preceding rectangular formula does not merely reflect an inefficient chosen geometry. Let f=|c| on one arbitrary finite support S subset Z², M=|S|, ||f||_2=1, extended by zero. Define A=(I+S_x)/2 and B=(I+S_y)/2 for lattice shifts. The success formula is ||AB f||². The contractions commute, so the error epsilon is at least max(dx,dy) where

    dx=1-||A f||²=||S_x f-f||²/4,
    dy=1-||B f||²=||S_y f-f||²/4.

An elementary discrete two-dimensional Sobolev bound gives the universal M scaling. Put g=f². At any site, g is bounded by half the total variation of g along its row and similarly its column (each row goes from zero up to the site and back to zero). Multiplying and summing gives

    sum f^4 <= TV_x(g) TV_y(g)/4
             <= ||S_x f-f||_2 ||S_y f-f||_2.

The last inequality is Cauchy-Schwarz on g differences, using ||S_i f+f||≤2. Also sum f^4 >= 1/M by Cauchy-Schwarz on the support. Thus epsilon >= max(dx,dy) >= 1/(4M). For any pure reference with several energy cosets, the overall success is the weighted sum of that of each normalized coset envelope: no allowed measurement sees a cross-coset matrix element. Each coset has at most D occupied energies if reference Hilbert dimension is D, and degeneracies cannot increase the count. For a mixed reference use a pure-state convex decomposition (optimal discrimination success is convex); the bound holds for every component. Hence for arbitrary finite energy reference,

    1-P_opt >= 1/(4D).

This is sharp in dimension scaling, not claimed sharp in coefficient. On the square d by d ladder, D=d² and D(1-P_opt) tends to pi²/2. Exact discrimination of both independent balanced phase signs under additive conservation with a fresh independent finite reference is impossible; approximation error scales optimally as Theta(1/D). At least one coordinate range of a rectangle must grow if error goes to zero, and both must grow for both signs. This bound does not forbid exact measurement of data already encoded inside energy-degenerate relational degrees of freedom.

The inequality also identifies why microscopic phase reference cannot be ignored in the earlier two-clock Hamiltonian branch reconstruction: incommensurate exact calibrated samples identify the generator, but a finite energy-preserving observer cannot assume exact independent phase-basis readout from a fresh reference. The derived bound is specifically for this sign-discrimination primitive; it is not directly a minimax bound on Hamiltonian reconstruction. Fibonacci branch conditioning and finite measurement-resource errors are distinct.

## 4. Exact stationary relational escape through correlated energy matching

A joint state prepared with complementary levels of the four-state matched bank is not an independent fresh signal plus reference. Let r_ab have energy 2J[(1-a)+phi(1-b)] (already generated by one copy of each graph clock). Consider

    |Psi(alpha,beta)> = (1/2) sum_(a,b=0,1) exp[i(a alpha+b beta)] |a,b>|r_ab>.

Every term has the same total energy 2J(1+phi); the entire state is exactly stationary. It encodes *two* independent relational phase coordinates. Its pure-state quantum Fisher information for (alpha,beta) is the 2x2 identity (4 times the covariance of the two binary labels, independently uniform). Each reduced clock and their joint reduced density matrix are phase-blind; the phases reside in the joint coherences with the bank. The four sign choices alpha,beta in {0,pi} are orthogonal, and their projective basis lies within a single energy eigenspace. Exact energy-conserving joint discrimination is therefore possible using this finite bank. There is no violation of the independent-reference bound: the signal is pre-correlated with the matching reference energy, not an independently supplied unknown phase state. Continuous phases still require repeated estimation; no one-shot real-valued angle readout is claimed.

Even the independent-reference setup can be expressed as stationary mixed states by dephasing the product signal/reference density matrix in total energy sectors: every invariant POVM has identical statistics before and after this twirl. The remaining phase information is relational, not absolute clock motion. The twirl's physical implementation and preparation are not derived here.

## 5. Static autonomous pointer recording using the earlier native triangle revival

The exact matched relative-sign projector can be used in the prior native activation model, without a nonconserving externally timed phase-basis rotation of the signal. Let Pi_1,Pi_2 be the commuting projectors onto negative first/second sign in the four-dimensional matched sign subspace. Both commute with the clock/reference energy. For each sign choose a separate triangle pointer prepared in a charge-matched superposition of a symmetric and a standard data permutation state. Concretely use data with one color 0 marker and two color-2 spectators, so all position configurations have identical additive physical charge. Let |S> be the equal superposition of the three positions, and |St>=(|position 1>-|position 2>)/sqrt(2). With pointer phase bank blank, initialize |r0>=(|S>+|St>)/sqrt(2); its partner |r1>=(-|S>+|St>)/sqrt(2) is orthogonal at identical charge.

The earlier homogeneous triangle h=J=g has a static revival at T=pi/g, scalar -1 in symmetric and +1 in standard permutation sectors. Thus its full evolution maps |blank,r0> to |blank,r1> exactly. On the matched clock-bank sign subspace use the single static interaction

    H_sampler = Pi_1 tensor H_triangle(1) + Pi_2 tensor H_triangle(2).

The two terms commute. They conserve clock/reference energy and pointer physical charge; each controlled triangle is just off for positive sign, on for negative sign. At the native pointer common revival time T both phase banks reset and their data pointers contain the two orthogonal sign records. For any coherent superposition of signs the unitary coherently copies the orthogonal sign labels without deleting the input, with no separately timed pulse or external gate ordering. Measurement of the degenerate pointer data is energy conserving. This is exact for the matched-bank four-sign problem. The independent-reference rectangular POVM has boundary elements with missing levels; its invariant implementation instead uses an ordinary finite neutral Naimark ancilla or an energy-conserving block isometry, whose preparation/duration is similarly supplied.

The conditional projectors H_sampler are supplied generally multi-subsystem conserving interactions; we have not compiled them into homogeneous microscopic nearest-neighbor exchanges. Readout is at a specified common revival duration; there is no claim of permanent halt or irreversible record without further memory. Choosing g=J uses the prior single strength, but not all projector couplings have been derived from geometry. In particular the incommensurate phase readout is a relational *measurement* primitive, not a demonstrated independent sampling trigger at both ideal geometric clock flip times. The result identifies a real mechanism for recording the sign without an external phase reference and quantifies the resource cost when one instead insists on a fresh independent phase test. A 3+1-dimensional causal metric, Newtonian or Einstein dynamics, universal speed, absolute time or arrow of time are not derived from these two clocks alone.

## Verification, literature, and limitations

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py. Independent analytic and numerical controls: P2/P4 energy spectra, explicit optimal POVM and eigenvalue formula on 11 rectangles (up to 4096 active sectors), 200 irregular complex supports testing the Sobolev and dimension bound, four exact-sector dephasing comparisons with the same POVM, four orthogonal matched stationary signs and exact QFI matrix, native triangle pointer numerical reset residual 5.16e-16, 20 coherent controlled recording superpositions. Standard relevant literature: Wigner-Araki-Yanase measurement restriction and symmetry reference frames (Bartlett/Rudolph/Spekkens, https://arxiv.org/abs/quant-ph/0610030), Page and Wootters stationary relational dynamics (https://doi.org/10.1103/PhysRevD.27.2885). The operational discrimination and dimension proof are model-specific, not a universal quantum-gravity lower bound. No experimentally validated TOE or physical constant derived.
