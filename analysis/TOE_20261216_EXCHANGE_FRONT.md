# From tree subdivisions to an exchange clock

16 December 2026. This pass uses [perfect-transfer rigidity](TOE_20261216_TRANSFER_RIGIDITY.md), [tree covariance](TOE_20261216_CYCLE_HOLONOMY.md), [the earlier subdivision](PASS5024_5027_readme.md) and [signed E8 brackets](2026-11-29_native_signed_E8_brackets.md). Below, hbar=1 unless displayed. All experiments are simulations.

## 1. One variational model for time, fluctuations and tree geometry

Let G be a connected loopless graph with cycle rank r. Subdivide every edge once. In any spanning tree of the new graph each midpoint needs at least one arm. The edges retaining both arms form a spanning tree T of G by connectivity and acyclicity. Each edge outside T has an independent choice of one arm. This is a bijection. Hence there are exactly tau(G) times 2^r lifts. More importantly, exchanging a single retained arm on a singly attached midpoint gives a natural graph on the lifts, a disjoint union of r-cubes. No vertex or ordering of the original edges is privileged by the exchange rule. Other tree exchanges could mix the components and are excluded in this model.

Exhaustive checks give 128 lifts for K4, 65536 for doubled K4 and 8000 for K5. The Levi subdivision has r=81. The 600-cell subdivision has r=601. A full single-excitation representation of all lifts costs exponentially many modes. The permutation-symmetric subspace in each component costs r+1 modes.

Let p(T,b) be a probability on lifts and h the number of right choices. The strictly convex variational free energy sum p log p minus u times mean h gives log partition function

\[
 K(u)=\log\tau(G)+r\log(1+e^u).
\]

The conditional distribution is independent Bernoulli, with success parameter q=logistic(u). Its susceptibility K''=r q(1-q) is the clock variance. At zero bias the distribution is binomial. This conclusion needs the multiplicities of the actual lifts. Maximizing entropy on just r+1 coarse states gives a different answer.

For the dynamical variational principle take the normalized complex ray with lift amplitudes proportional to z^h, where u=log|z|^2. Its logarithmic norm before normalization is the same K. The induced metric is r |dz|^2/(1+|z|^2)^2, with Gaussian curvature 4/r. Restrict the usual quantum action to these rays:

\[
 S=\int \left[\frac{i r}{2}\frac{\bar z\dot z-z\dot{\bar z}}{1+|z|^2}
 -Jr\frac{z+\bar z}{1+|z|^2}\right]dt .
\]

The energy is the expectation of J times the sum of arm flips. Variation gives i dz/dt=J(1-z^2), hence z=-i tan(Jt) from zero. This restriction is exact by factorization. The radial couplings are J sqrt((j+1)(r-j)), derived from counting flips. At T=pi/(2J) the state reaches the opposite pole. Width 2rJ gives WT=pi r. The same partition potential therefore supplies entropy, metric and the symplectic term of a speed-saturating dynamics. Exchange adjacency and J are inputs. Entropy alone cannot fix dynamics, since a diagonal generator in the same basis would give no transfer.

**Selection by bandwidth.** In one component allow static positive flip rates J_e. The width is twice their sum. Perfect arrival requires every J_e T to be an odd multiple of pi/2. Minimal WT forces the first odd multiple on every active edge. Over all trees every nonbridge is active somewhere. Uniform rates thus follow from simultaneous optimality. Bridges never require a rate.

**A fidelity trap.** At any time write f_e=sin(J_e t), P the cycle projector. For an equal input over original trees the coherent amplitude to the equal opposite state is

\[
 (-i)^r \det[I+P(\mathrm{diag}(f)-I)] .
\]

The probability of arrival anywhere in the opposite tree layer uses f squared instead. Both identities follow by the complementary-minor expansion. At t=pi/2 and rates one or three every tree arrives perfectly. Yet 1886 of 4096 doubled-K4 assignments have exactly zero coherent overlap. Only two give unit magnitude. For K4 the counts are 30 and two out of 64. Relative signs must be constant within each cyclic block by the tree exchange argument. Compensating tree phases would require additional decoding. This is coherent phase error, not irreversible loss. [Exact enumerator](toe_20261216_lift_action.py) and [histograms](toe_20261216_lift_action.json).

## 2. The cone and its physical limitation

An individual arm choice is a complex two-state system. For a nonnegative intensity matrix X=tI+x sigma_x+y sigma_y+z sigma_z, positivity is t>=sqrt(x^2+y^2+z^2). Every pure intensity lies on the rank-one boundary. The determinant is the unique homogeneous real quadratic vanishing there up to scale. The enumerator substitutes (1+u^2+v^2,2u,2v,1-u^2-v^2) and finds rank nine in ten coefficients. The resulting signature is (1,3). Congruence by SL(2,C) preserves this form. The normalized section is a sphere. The intensity cone and the positive projective metric are distinct objects.

A first-order symbol linear in four commuting momenta, taking values in these Hermitian matrices, pulls back the same cone if invertible. Its adjugate yields a scalar wave symbol. However identifying intensities with momenta or spacetime displacements is extra. Two equally allowed symbols omega I plus v k dot sigma for v=1 and v=2 immediately give inequivalent propagation speeds in shared units. Neither locality in three spatial dimensions nor equal velocities follows from positivity. This is independent of the previously supplied [Eisenhart lift](PASS11778_11785_COMPACT_VACUUM_CURVATURE_LORENTZIAN_LIFT.md). See also [positive two-by-two matrices and cones](https://www.cst.cam.ac.uk/techreports/UCAM-CL-TR-595.pdf).

## 3. A sparse exceptional switch

[Adjoint construction](toe_20261216_adjoint_switch.py) and [root signs and optical links](toe_20261216_adjoint_switch.json). Use 240 roots in the sum-zero hyperplane in nine coordinates, stored times three. The first seven adjacent differences and the first positive triple form an integral lattice basis with Gram determinant one. Use the lower Gram triangle with unit diagonal for the parity cocycle. For root sums use its sign, for opposites use minus the corresponding Cartan vector, and use the ordinary Cartan action. Every distinct root triple is scanned, skipping triples where all inner brackets vanish. 1247120 candidates enter the exact signed sum. Triples with Cartan elements follow by weight addition and commuting Cartan actions. This adapts an earlier repository sign method to the A8 basis.

For each root a write M_a=ad(E_a) in an orthonormal Cartan frame. The program verifies M_a transpose equals -M_{-a}. Thus the Hermitian generators M_a-M_{-a} and i(M_a+M_{-a}) are passive one-excitation hopping matrices. In the adjoint representation, traceless SU(9) controls and one real triple switch suffice. A Cartan commutator gives its other quadrature, then root addition gives 74,110,200,240 roots and all Cartans. Complexification has dimension 248 and the skew generators give the compact real form. The exported data specify all 6720 unordered non-opposite root sums and a concrete switch. The standard grading is described in [the Vinberg discussion](https://publications.mfo.de/bitstream/handle/mfo/3888/OWR_2021_38.pdf).

Align the first Cartan axis with a. The switch uses 56 disjoint unit links and two links of magnitude sqrt(2) joining a and -a through that Cartan axis. The latter chain has spectral width four and distance two. Each pair has width two and distance one. Both reach perfect transfer at pi/2. All other modes are stationary. The root permutation is the Weyl reflection up to phases, tested on all 240 columns. The spectrum is -2,-1,0,1,2 with multiplicities 1,56,134,56,1.

This is a 248-mode Hamiltonian design. To use a nine-dimensional unitary as a control one must implement its induced action on the 80+84+84 blocks. Acting only on nine modes cannot provide a nontrivial E8 representation, since a nonzero representation of the simple Lie algebra would inject 248 dimensions into at most 81. No hardware was fabricated.

## 4. Reversible internal control

Let s_a be the root reflection. Use the reversible instruction

\[
 R(a,b,c,\ldots)=(s_a b,c,\ldots,a).
\]

The last label recovers a and reflecting the first label again recovers b. The current first label determines which of 240 reflections acts. The identity s_a s_b c = s_{s_a b} s_a c was verified on 13,824,000 ordered triples. It implies the braid equation for the local pair map (a,b) to (s_a b,a). The rotating tape additionally shifts the remaining registers. This rule uses unsigned permutations. The signed optical switch needs phase compensation or an explicit signed controller. A controlled reflection is itself an added operation.

On the lift cube couple each forward bit flip to R and each backward flip to its inverse. The block diagonal transformation applying R^h at weight h conjugates ordinary cube adjacency into this time-independent Hamiltonian. Consequently the opposite output is exactly (-i)^r R^r on arbitrary inputs, including inputs entangled with a spectator. No gate list is supplied. The initial tape, update rule and termination by cube distance are supplied. The past is recoverable from the current tape and step count, with no claim of an independent copy of each intermediate quantum state.

[Machine](toe_20261216_exchange_machine.py) and [results](toe_20261216_exchange_machine.json) test a 104-state orbit and a four-bit cube as a 1664-mode one-photon graph. Three reference sectors give joint error below 5e-15. The experiment uses one orbit, not all 240^4 states. A single photon in a passive network realizes the compiled matrix, with mode count proportional to the represented configuration space. The permutation alone is not universal quantum computation.

[Period test](toe_20261216_root_period.py) and [48 deterministic six-root samples](toe_20261216_root_period.json) give seed, rank, Gram period, return order, full period and polynomial. The Gram update is closed by the reflection formula. Once the Gram matrix returns, the two ordered frames differ by a unique orthogonal map on their span. Equivariance implies each further Gram period applies that same map. Thus full period equals Gram period times return order. For seed (168,86,54,158,232,4), Gram period 4548 and order ten give 45480. On the six-dimensional span the polynomial is (x+1)^2 times the tenth cyclotomic polynomial. Three extra zero roots in the file come from extending by zero on the orthogonal complement. This is a sample maximum.

## 5. Perfect and high-fidelity transfer have different speed constants

Take finite time-independent Hermitian H with spectral width W and input and target projectors A,B with B H^j A=0 for 0<=j<d. Write tau=WT/(2 hbar). This also covers bounded self-adjoint operators by functional calculus. For every a>0,

\[
 \|B e^{-iHT/\hbar}A\| \le
 \min(1,2\exp(\tau\sinh a-da)/(1-e^{-a})).
\]

Rescale the spectrum to [-1,1] and expand the exponential in Chebyshev polynomials. The terms of degree below d vanish. The Fourier coefficients of exp(-i tau cos theta) are bounded by exp(tau sinh a-ja) by shifting the integration contour by a. Summing both tails proves the bound. For tau/d=f<1 choose a=arcosh(1/f). The exponent is d(tanh a-a)<0. The result is in operator norm, unchanged by reference tensoring. Thus any sequence with success bounded away from zero requires liminf WT/(hbar d)>=2. The argument assumes spectral width and separation for the actual full Hamiltonian. It applies to interacting many-body Hamiltonians satisfying those conditions, with no general system-size-independent estimate for W.

**Attainment with fidelity tending to one.** Let L grow faster than d^(1/3) and slower than d. Put D=d+L-1. Use a cycle of 4D sites with H minus half adjacency, W=2. Begin with a normalized length-L envelope sin^4(pi j/(L+1)), j=1 through L, zero elsewhere, and carrier momentum pi/2. Target its translate by D sites up to global phase. The support distance is exactly d. At T=D the dispersion in carrier coordinates is sin q. Parseval and |q-sin q|<=|q|^3/6 give

\[
 \|\psi(T)-\psi_{\rm target}\|\le
 D\pi^3\|\Delta^3 f\|_2/48=O(D/L^3).
\]

Here |q|<=pi |1-exp(iq)|/2 on the principal interval. The zero-extended sin^4 profile has bounded third derivative. Three integrated finite differences cost O(L^-3) per sample before normalization, and its norm is order sqrt(L). Hence the error vanishes and WT/d tends to two. The constant is sharp for this separation model. In contrast exact transfer requires at least pi by the earlier moment theorem. No contradiction arises because even tiny nonzero errors relax the exact moment identities. This is a limit over growing systems. Fixed point ports, packet preparation and readout have separate costs. See [Osborne and Linden](https://arxiv.org/abs/quant-ph/0312141) for wavepacket transmission in spin systems. We make no literature-priority claim.

[Packet solver](toe_20261216_packet_front.py) and [data](toe_20261216_packet_front.json). At d=65536 and L=1024 the 266236-site ring gives WT/d=2.03121948 and squared overlap 0.99998508. The shorter L=323 profile reaches 2.00982666 at 0.98592439. The first sequence uses L proportional to d^(1/3) as a fixed-error comparison, the second uses 4 sqrt(d). These are FFT results, with separate analytic bounds.

**Noise.** A Gaussian error delta with standard deviation sigma in the common dimensionless cube angle gives average opposite probability E cos(delta)^(2r). Expanding in Fourier modes gives the exact binomial sum in the solver. At r=601 and sigma=0.01 this is 0.944825. Reducing sigma to 0.01/sqrt(r) gives 0.999900. At sigma=c/sqrt(r) the limit is 1/sqrt(1+2c^2) by dominated convergence. This tests common timing jitter. Arbitrary open channels can simply reset into a target and violate the closed-system hypotheses. No universal noisy field-theory bound follows.

## Replay

From analysis run Python with NumPy, SciPy and SymPy, assertions enabled. The adjoint switch module must be present for both root experiments. Each script writes the adjacent JSON. Floating residuals vary by implementation.

```sh
python toe_20261216_adjoint_switch.py
python toe_20261216_exchange_machine.py
python toe_20261216_root_period.py
python toe_20261216_lift_action.py
python toe_20261216_packet_front.py
```

## 6. Optical braid obstruction and correction

The ideal label map in section 4 requires calibration. Write the pulse phase as i^p(a,b). The three-site reflection test must compare amplitudes as well as permutations. On a root b orthogonal to a the exponent is zero. On either antipodal chain endpoint it is two. On unit links it is plus or minus one according to the bracket sign. The explicit 248-mode exponential checks this rule on every input of the exported switch. Comparing the two braid words gives discrepancy modulo four

\[
 p(a,c)+p(s_a b,s_a c)-p(b,c)-p(a,s_b c).
\]

Among 13824000 triples the counts at exponents 0,1,2,3 are 10705920,1505280,107520,1505280. Thus the bare optical exchange fails on 3118080 triples. A single basis rephasing conjugates both words and cannot repair this.

There is also an obstruction to any pair-dependent sign-only correction. Modulo two p equals the root inner product, so orthogonality of reflections reduces the discrepancy to (a,b)(b,c) modulo two. For each b exactly 112 choices of each neighbor yield odd inner product. Thus 240 times 112 squared = 3010560 triples remain odd under every sign trim. This predicts the count before simulation.

A sufficient additional resource is a controlled diagonal quarter-turn phase before the pulse, with exponent minus p. It cancels the bare phase on all ordered pairs and the full braid identity then passes. This is a programmed correction, not a phase automatically supplied by E8. The calibrated map is a permutation and these checks do not demonstrate topological fault tolerance. Run [toe_20261216_braid_phase.py](toe_20261216_braid_phase.py) for the [correction row and exhaustive results](toe_20261216_braid_phase.json).
