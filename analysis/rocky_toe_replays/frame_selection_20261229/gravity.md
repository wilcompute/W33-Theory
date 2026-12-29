# Moving quantum clock rates: exact shifted-harmonic inertia, signed strain softness and quartic geometry selection

Baseline 330ad929 (Life v0.52), immediately preceding [causal clock holonomy and reciprocal field dynamics](https://github.com/wilcompute/W33-Theory/commit/330ad929). The earlier cyclic legal-cut clock established winding holonomy, scalar magnetic clock Laplacian and fixed-rate harmonic curvature, with one immobile two-level rate control. Here promote the whole spatial rate field to a finite inventory of quantum-mobile local labels. This produces an exact closed form for the *dynamical* curvature of collective clock-matter winding response, plus a different higher-order physical arrangement interaction. Primary antecedents: [Breuckmann–Terhal space-time circuit Hamiltonians](https://arxiv.org/abs/1311.6101), [Bausch–Crosson unitary-labelled graph Hamiltonians](https://arxiv.org/abs/1609.08571), [Carinci et al., exclusion-process orthogonal duality](https://arxiv.org/abs/1812.08553), and [Zhou, orthogonal polynomial multi-species exclusion duality](https://sigma-journal.com/2021/113/) for finite graphs. Established toroidal strings, magnetic graph Laplacians and exclusion self-duality are reused, not newly claimed. Novel specific result is the closed finite joint dynamic-rate winding response and its rate-pattern-dependent next term.

## 1. Actual mobile geometry model

Use N even bonds, half-filled clock-slope bits s_i∈{0,1}, Σs=N/2, and anchor a∈Z_T from the previous toroidal brickwork clock. Positive local forward gate flips s_(i−1),s_i: (0,1)→(1,0); anchor increments only for i=0. Every forward edge applies original native local unitary G_i. Clock holonomy in the matter's F^T eigenphase sector e^{iθ} can be distributed uniformly as phase θp on every forward edge, p=1/(NT). Reverse edges are adjoints. Thus clock edges depend only on the local clock slope pair and two matter sites, plus the anchor at reference site0.

Each bond i now has an independent quantum rate label R_i occupying one of a supplied finite list of positive rate strengths w_i=w(R_i). Fix the total multiset of labels; allow any spatial permutation. On each adjacent rate pair use a local exchange Laplacian g (|R_i,R_(i+1)>−|R_(i+1),R_i>)(h.c.) for unequal labels (one unordered pair). This is a quantum hopping Hamiltonian, not simulated disorder averaging. The local clock transport edge weight is w_i(R), and rate edges have weight g and leave data and clocks untouched. All rates are supplied; the Hamiltonian is positive, local, reciprocal, and conserves total inventory. Unlike previous immobile control, a weak rate label can travel continuously through the lattice by local swaps. The label positions are dynamical degrees, not only prescribed strain fields. The deck winding remains in original matter data because moving rate labels does not alter G_i; the scalar θ-sector is an exact reduction, not a new arbitrary applied interaction.

Define Hθ as the joint weighted magnetic graph Laplacian on (R,a,s). At θ=0 and g>0 the graph is connected (clock connected for each R and rate permutation graph connected), uniform vector u is unique zero ground. Let v→w denote a positive clock flip or a chosen orientation of a rate swap, edge strength r_e=w_i(R) or g, and a_e=p on clock flips, 0 on rate swaps. The matter phase is e^{iθa_e}. Geometry and clock are coupled in the operator weights, so changing one changes the other's energy and eigenvectors.

For any finite graph of this form standard isolated-eigenvalue perturbation gives the exact curvature

κ(g)=E0''(0)= (2/|V|) min_{χ real} Σ_e r_e (a_e−χ_v+χ_w)^2.

Proof: trial state near uniform u has imaginary first-order correction iθχ u; real correction cannot lower a positive phase quadratic. Expansion of the edge norm yields the stated energy factor. Equivalently L0 χ=B, B_v=Σ_out r_e a_e−Σ_in r_e a_e, with χ centered. This is a graph resistor variational problem, not stochastic equilibration of a quantum dynamics. Since g only multiplies rate-edge Dirichlet cost, κ is increasing and concave in g by taking the infimum of affine functions.

## 2. Closed exact answer for arbitrary positive rate inventory

**The result.** For arbitrary fixed multiset of N positive rates,

κ(g)=[ N/(Σ_i (w_i+g)^−1) − g ]/[2(N−1)T²].

Thus mobile-clock curvature is the shifted harmonic mean minus g. This is an exact identity at fixed graph, not a fitted interpolation or large-system approximation.

To prove, define A=p N/(Σ_i (w_i+g)^−1) and f_i=p−A/(w_i+g), so Σ_i f_i=0. On each rate configuration let periodic zero-mean b_i solve b_i−b_(i−1)=f_i. Define

χ(R,s)=Σ_i b_i(R)(s_i−1/2),

independent of the anchor. For fixed R, the clock Laplacian acting on χ is Σ_i w_i f_i(s_i−s_(i−1)). For fixed s the rate-label *unit* Laplacian acts on the function f_i(R) by 2f_i−f_(i−1)−f_(i+1): f is a function of one label and the inventory fixes A. Consequently L_rate b_i=f_i−f_(i+1) (take a spatial difference and check zero-mean). Hence L_rate χ=Σ_i f_i(s_i−s_(i−1)). The full Laplacian applied to χ is

Σ_i (w_i+g) f_i(s_i−s_(i−1)) = p Σ_i w_i(s_i−s_(i−1)) = B(R,s),

because the term (pg−A) cancels upon summation. This solves the exact quantum ground perturbation equation; it does not assume clock labels move slowly or mix quickly.

Under the uniform half-filled slope measure E[(s_i−s_(i−1))χ |R]=N f_i/[4(N−1)]. Thus evaluating direct edge strength minus inverse-Laplacian contribution, κ=(2/|V|)(Σ_e r_e a_e²−Bᵀχ), yields the stated closed form.

The g→0^+ limit is harmonic mean of rates; the g→∞ limit is arithmetic mean. Strict increase and concavity for a nonconstant inventory follow from the mean-shift formula (or variational inequality, with strict rate potential gradients unless uniform). Binary case w_i∈{w,1}, k entries w:

κ(g)=κ_A−(κ_A−κ_H)/(1+c g),   c=N/[k+(N−k)w],

κ_A,κ_H the arithmetic/harmonic curvatures respectively. This gives exact *one-pole susceptibility in the mobility parameter* for binary geometry. No real-time propagating pole or relaxation frequency is being inferred from this algebraic dependence.

The rate-motion correction is necessary: separately optimizing each static rate sector in its own harmonic phase gauge would have to dress each quantum rate hop with the corresponding difference of those gauges. Neglecting that term would incorrectly predict always-harmonic response even for very fast geometry.

For example N6,T1,k2,w=.15: κ_H=.0346153846, κ_A=.0716666667, κ(1)=.0604651163. N4,T2,k2,w=.2: .0138888889→.025, κ(1)=.0208333333. For N6,T2,k3,w=.25: .01→.015625, κ(1)=.0134615385. Eight mobility points per case (10^−5 to100) were explicitly solved using joint sparse graph Laplacian potentials; exact finite spectra at θ=.1 independently approach those curvatures. No gap assumption uniform in N, T or g is made. The all-inventory formula was independently verified in actual 288-, 1800- and 7200-dimensional clock/rate graphs with three and four distinct strengths, each at five mobilities; maximum analytic source residual 2.14e−15, every spectral small-phase ratio within .000108 of one. The full θ=0 control uses the exactly known uniform vector, and nonzero phase ED uses shift-invert (initial plain Lanczos returned an excited state once at zero; this was corrected and is not presented as ground data).

### Signed rate-strain response, not DeWitt

For fixed g set y_i=w_i+g, h=N/(Σ y_i^−1). The second variation

δ²h=(2h³/N²)(Σ δw_i/y_i²)^2−(2h²/N)Σ δw_i²/y_i³ ≤0

by Cauchy–Schwarz. Around a constant rate w0, the numerator of κ expands as

w0+mean(δw)−Var(δw)/(w0+g)+O(||δw||³).

There is thus a negative **static rate-strain** curvature (softening against disorder), suppressed by larger mobility g. The winding energy itself is nonnegative and its unique θ² quadratic coefficient is positive. This does not supply a negative canonical trace momentum, a signed DeWitt kinetic tensor or gravitational stress-energy conservation. At fixed inventory, all rearrangements have identical leading θ² cost, whether rates are static or mobile. Genuine arrangement-dependent forces are investigated next. The clock curvature also remains even in θ and alias-sensitive modulo2π, as in prior result; it is not a unique physical energy generator.

## 3. Geometry selection emerges at quartic order via exact two-particle dual

Hold a rate configuration fixed, allowing no rate hops (or examining its conditional clock spectrum). In each θ-sector distribute phase via its harmonic gauge a_i=1/[T w_i Σ w_j^−1]. L'_0 u=0 exactly: weighted phase w_i a_i constant and local minimum and maximum counts match. At θ=0 project onto u (unique ground), write E=e2 θ²+e4 θ^4+... and

e2=κ_H/2,
e4=−(1/24) Σ_i w_i a_i^4 E[χ_i] − ⟨v,L0^+ v⟩,
χ_i(s)=1[s_i≠s_(i−1)],
v=(Σ_i w_i a_i² χ_i/2−e2)u.

Derivation: because L'_0 u=0, first-order corrected vector vanishes, the order-two correction is −L0^+ v, and the order-four scalar term is the direct Taylor fourth derivative plus its negative mixing contribution. Odd terms vanish by θ→−θ conjugation. This expansion is pointwise at fixed finite graph and gap, not claimed uniform as N→∞. Fixed multiset makes leading e2 and direct quartic term independent of arrangement, but the susceptibility through L0^+ depends on spatial ordering. Thus a new microscopic permutation energy appears at fourth order.

We can evaluate it exactly by a polynomial-sized dual, despite exponential number of legal clock states. Let σ_j=2s_j−1 and pairs P={a<b}. χ_i=(1−σ_iσ_(i−1))/2. Thus v/u=Σ_P b_P σ_a σ_b, with b_{i−1,i}=−w_i a_i²/4, others0, then subtract coefficient mean using Σ_{a<b} σ_aσ_b=−N/2. Centered b ensures ⟨v,u⟩=0. The clock generator in the anchor-invariant subspace is the weighted simple exclusion Laplacian. Interchanging adjacent slope bits acts by interchanging pair labels, hence

L0 [Σ_P x_P σ_aσ_b] = Σ_P (L_dual x)_P σ_aσ_b,

with L_dual the **two-particle** weighted exclusion Laplacian, dimension C(N,2). Solve L_dual x=b, zero-mean gauge. For P,Q, Gram G_PQ=1 on equal pairs, −1/(N−1) on once-overlapping pairs and 3/[(N−1)(N−3)] on disjoint pairs. These balanced-spin expectations follow by expanding Σ σ=0 or sampling without replacement. Then ⟨v,L0^+v⟩=bᵀG x exactly (the zero-mean pair sum ensures centered potential). Thus the inverse of an exponential size clock graph is replaced with one ordinary polynomial sized graph solve. It is a physical spectral susceptibility of an exactly specified clock observable, not a claim that duality itself is new.

Enumeration: 284 translation-inequivalent binary rate patterns, N=6,8,10,12, selected weak inventory from two through half-filled, rates .2 or .7. All 48 small pattern cases also evaluated direct full half-filled Poisson equation and verified the dual intertwiner. 72 actual finite-θ spectral comparisons on extrema at N≤10 approach the predicted quartic coefficient. At N=64 using only 2016 pair coordinates, cluster vs alternating with half weak .2 has e4=−6.8103577e−7 versus −4.5608457e−7, with same e2 and direct term. Half-filled clusters preferred in enumerations N6/8/10/12 for both tested weak rates. This is not a universal clustering theorem: N6 with 2 weak rates .2 prefers opposite weak links (001001) e4=−.0002136783 rather than adjacent 000011 e4=−.0002036686; w=.7 instead prefers adjacent. Geometry selection depends on inventory and contrast. No general large-N minimizer asserted. The full numerical spectrum and exact coefficient derivation are distinct levels of certificate; matrix solves are numerical with residuals.

## 4. Actual mobile quantum rate states

Full quantum joint eigenvectors (not classical annealed averaging) for finite θ show genuine reciprocal clock-geometry entanglement and altered spatial rate distribution. N6,T1,k2,w=.15, g=.0001: at θ=2.4 expected adjacent weak pairs .021182 vs uniform .4, and reduced rate state entropy .82953 bits. This favors separation, consistent with the comparable strong-contrast static case, not universally attraction. N6,T2,k3,w=.25 at same g,θ instead has adjacency 1.22303 vs uniform 1.2 and .14911 bits, a weak clustering preference. In the full positive quantum joint graph θ=0 ground is uniform product, exact adjacency k(k−1)/(N−1), zero entanglement. Changing g affects full matter-winding energy and geometry state, not an independently stipulated static potential. Geometry moves via supplied local swaps preserving number, no external stop. No independent proof of a universal metric coupling or physical spin-two has been obtained. Taken together, the shifted harmonic exact curvature and quartic susceptibility show that even local-rate dynamical exchange can produce *opposite* signed static arrangement responses depending on state; reproducing the correct tensor Ward identities and inertia is still a separate task.

## Replay and boundaries

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py. This is a supplied local graph Hamiltonian in exact matter eigenphase sectors, not a derivation of realistic spatial quantum geometry. The sign of static softness and commuting legal-cut transport do not give a nonlinear HDA, or a massless spin-two excitation. All evidence is finite-graph, with exact analytic susceptibility formulas; numerical eigenspectral tests are not interval-certified. No hardware, CI or exhaustive parallel study.