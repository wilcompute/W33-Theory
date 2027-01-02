# Exchange clocks and a conditional reconstruction of the gravitational action

Follow-up to [return_gravity](../return_gravity_20270101). Run python -B verify.py with Python 3, NumPy, SciPy and SymPy. The seven tests replay in a temporary tree against their JSON using three sibling source files. Only the static selection argument below is a new uniqueness claim within a specified model. It does not establish that the physical vacuum realizes the model.

## 1. Select the readout and the relative coefficient together

Start with complementary rates p=(1-u)/2, q=(1+u)/2 on -1<u<1. Set A=2p, B=2q. Use a reversible, local, isotropic spatial model in three dimensions. Its reference shape h is allowed to vary. Three is conditional on retaining the endpoint-usage log, not the whole six-address count. We do not insert Einstein field equations, a spherical target metric, an observed mass or an observed speed.

Here are the assumptions that do the work.

* Count just one sample of each color in the static score. The zero-derivative weight is D=AB=1-u². The score vanishes on a flat uniform configuration. At second derivative order, a local metric scalar linear in curvature contracts to R(h). Terms A ΔB or B ΔA integrate to the same mixed gradient up to a boundary. The resulting ansatz, after fixing the nonzero overall curvature normalization, is

      I = integral sqrt(h) [ D R(h) - b |grad u|²_h ],    b>0.

  This allows curvature to enter. A microscopic operational version uses the deficit in the number of accessible sites on a small geodesic shell and the excess neighboring disagreement probability (u_i-u_j)²/4. The score, continuum approximation and its stationarity are postulates. The two-draw rule forbids arbitrary functions of u in the gradient coefficient.
* The observed clock N is positive, decreasing, N(0)=1. The observed spatial metric is gamma=f(u)^4 h with f(0)=1. The unknown scalar f allows any isotropic scale change. Identical physical updates counted with different local multiplicities should contribute in proportion to that multiplicity, without a separate elastic penalty for the counting rate at fixed physical shape. Thus in physical variables the curvature coefficient must be N and the independent gradient of N must drop out up to a boundary. This local multiplier assumption is substantive. It is the static remnant of a freely specifiable lapse. It does not follow from an arbitrary SWAP network.
* Read out a finite classical controller driven by independent draws, with fixed transition probabilities conditional on those draws. Its accessible stationary law is unique or the controller stops with finite mean on the open interval. The stationary equations or absorbing fundamental matrix have polynomial entries before inversion. Expected additive rewards, mean waiting times and ratios of these quantities are rational in u wherever defined. We restrict to such readouts. Arbitrary nonlinear processing, coherent eigenphases and infinite controllers need not obey this restriction.

### Elimination without guessing either rate

Use the conformal curvature transformation, a geometric identity. Put y=f'/f, z=N'/N. In physical variables the curvature coefficient is D/f². The gradient coefficient times f², after integration by parts, is

    -b - 8 D' y + 8 D y².

The two clock requirements imply f²=D/N and 2y=D'/D-z. Eliminating f gives

    [ (1-u²) N'/N ]² = b/2 + (4-b/2) u².

This equality has to hold on an open interval. Its left side is the square of a rational function. The right polynomial cannot have simple complex roots. Its only candidate coefficients are b=0 and b=8. Zero violates positive stiffness and does not give a strictly decreasing analytic clock across the origin. Thus the decreasing branch and initial value force

    b=8,    N=A/B,    f=B,    gamma=B^4 h,    v=N/f²=A/B³=p/(4q³).

The static score is consequently integral sqrt(gamma) N R(gamma), modulo boundary. The previous packet used the half-curvature convention, hence its coefficients 1/2 and 4. This argument fixes their ratio and the readout in one step. It does not fix the overall coupling. No coincidence arity was used in the elimination. The output admits the earlier realization by comparing p events against joint q events at three independent references. A consecutive-run clock with reset instead has rate q³/(1+q+q²), checked by selector.py. Three references and a three-step reset are physically different.

If the initial degree-two curvature coefficient is allowed to be 1-r²u² for r>0, the same argument gives b=8r² and N=(1-ru)/(1+ru). Vanishing of the clock when p disappears then fixes r=1. If b may vary, the squared odds give an exact counterexample with b(u)=8+24/(1-u²). If the finite-state assumption is removed each b>0 gives an integrated decreasing solution with reciprocal reversal. The unconditional uniqueness claim would be false.

### Independent check and microscopic failure control

weights.py treats A,B as unnormalized local intensities. Under common rescaling by r(x), the candidate rates N=A/B and v=A/B^m give measured squared length (N/v)^2 h. Holding this invariant requires h to scale by r^{-2(m-1)}. The mixed gradient action at constant r then requires (d-2)(m-1)=2. The positive integer solutions for d>2 are (3,3) and (4,2). For h'=exp(2 sigma)h the compensating intensity weight is w=(d-2)/2. The independent coefficients after integration by parts are 2(d-1)-bw and bw²-(d-1)(d-2). Both vanish for b=4(d-1)/(d-2). This is the familiar conformal Laplacian in bilinear form. It supplies a second consistency route, not a microscopic explanation of the rescaling redundancy.

An ordinary isotropic geodesic step does not automatically give this operator. With radial volume Jacobian J the average of J^eta over an infinitesimal shell is 1-eta R epsilon²/(6d). For 2d times the unnormalized step deficit divided by epsilon² this yields -Δ+eta R/3. A Markov normalization gives no constant-field potential. Raw volume gives R/3. The required R/8 demands eta=3/8. The script checks the round three-sphere. This identifies an independent microscopic test. No selection of this weight by the actual exchange has been shown.

## 2. Moving clocks and wave propagation

With the static result, add canonical spatial metric momenta and a scalar probe. Assume a local quadratic ultralocal kinetic term, ordinary spatial shift generator, no extra constraints and no higher derivatives. Use the scalar constraint density

    a (pi_ij pi^ij - lambda pi²)/sqrt(gamma) - b0 sqrt(gamma) R
    + c P²/(2 sqrt(gamma)) + d0 sqrt(gamma) |grad phi|²/2.

For two successive local normal updates the lapse derivative terms contract pi_ij-lambda pi gamma_ij against Hess N-gamma ΔN. This leaves pi_ij+(2 lambda-1) pi gamma_ij. Integration by parts gives the ordinary momentum generator plus a trace-gradient anomaly. Requiring order changes to be just the same spatial relabeling on geometry and matter fixes lambda=1/2 and a b0=c d0. The probe and two transverse trace-free branches then have the same continuum speed. These are standard continuum consistency conditions, not a derivation of local update independence. The earlier [parallel cone requirement](../curved_superconnection_robust_histories_20270102/outside/CONE_MATCH.md) still constrains actual microscopic speeds.

dynamics.py checks the contraction, evolves the two polarizations on a staggered wave symbol, and tests a naive centered bracket. Its one-axis product-rule defect falls from .1822 to .001003 over a sixteenfold refinement. It is nonzero at finite spacing. Neither an exact finite nonlinear constraint algebra nor a microscopic proper-time symmetry has been established.

## 3. Resolve the signed body row with random local range

The incoming [Life 0.229 obstruction](../collective_cone_radiative_optics_20270102/gravity/LAPSE_DEFECT.md) rules out every compact common smearing. Let x,y,z be forward lattice shifts, U=x+y+z, V=x^-1+y^-1+z^-1 and D=xyz. The signed anchored body kernel is

    B = [(6-U)+D(6-V)]/4.

Define F=3/(6-U) and G=3/(6-V). At each step stop with probability 1/2 or move along a uniformly chosen positive axis for F and negative axis for G. Compose the walks for the common smearing W=FG. Then

    B W = 3 (G + D F)/4.

Thus the entire three-dimensional body row becomes nonnegative, as do the already positive other rows. The normalized body sampler is a fair mixture of the two walks anchored at opposite corners. This retains the common smearing, not the original unsmeared row. The common Fourier multiplier is 9/|6-U|², between 1/9 and 1 with equality at the all-pi and zero modes. Its inverse is compact and signed. For comparison the previous q=2/3 product kernel had minimum .000064. Both new walks together use two random moves on average. The probability of more than ten moves is 13/4096. The support is unbounded. stopping.py checks the identity symbolically and on six periodic sizes. On live data the one-tick-per-hop delay symbol does not satisfy this same instantaneous cancellation. Storing a frozen time slice or modeling the delays is necessary.

## 4. Triplet defect and orientation

At the [previous closing](../return_gravity_20270101/closing.py) the projected first derivatives give five anticommuting matrices for the three momenta, the original t displacement and an independent tilt adding and subtracting u(1,1,-2)/sqrt(6) before normalization. The tilt is a new exchange parameter independent of the clock variable. Linearization gives opposite spatial chiralities. The normalized Clifford error is about 1.6e-9. charge.py uses the actual rank-two negative low subspace of (W†-W)/(2i), projects from pole frames, and computes the first-column degree of the equatorial transition matrix over a triangulated three-sphere. The two radii .01 and .06 and meshes of 3072 and 24576 tetrahedra all give -1 in this orientation for 13 regular test directions. This is numerical evidence for a unit local second Chern charge. It has no global gap certificate on the entire sphere or the Brillouin zone.

defect.py uses the unitary itself on even-even and odd-odd spatial slices. Periodic sine textures of the two controls create four alternating cores. The four near-zero full chords decrease from .003567 at width 14 to .00009525 at 30. The next chord at 30 exceeds .0928. In a core-localized basis the diagonal of i W† dW/dk_z is about ±.7345 at 30. Reversing the winding at 22 reverses all four signs. These are localized velocity expectations in a nearly degenerate subspace, not a demonstration of isolated exactly chiral bands. The periodic sample has zero net direction. The texture is prescribed and the finite sizes also change its gradients.

## 5. Is hierarchy selection stable under shared flux?

flux.py keeps the earlier five-species shared ring. Order of models in the JSON is uniform, positive, shortest return, sea, unrestricted orthogonal. Hopping is .5 times the overlap prescription. Sweep an extra electric penalty k times sum E² above its minimum. The first scan point is the prior perturbative estimate. The scans use sector-mean masses. The limits and comparison bounds use all 180 branch tuples in three planes.

Integer links have a single lowest-flux configuration. Half-integer links have 67 with E=±1/2. Their mutual normalized ladder amplitude is identically one. Thus the projected strong-penalty Hamiltonian for every half-integer spin is the same half-spin ring after removing the constant. The positive versus uniform limiting energy difference is -.099763. The integer case favors the unrestricted orthogonal control. At the native perturbative point the mean-mass trials for spins 1 and 3/2 both favor uniform.

There is a finite sufficient threshold, not just a limit. If the low block has ground e, the high block is bounded below by e+k delta-h with delta=1 or 2 for integer or half-integer and h=5(v_i+v_j), v=3ab componentwise. The onsite ground with the staggered background is available at minimal flux, and the hopping norm is at most h by the sum of single-species edge norms. All exits from the low space have the same outer ladder factor, bounded by one. Divide the computed squared block norm by this factor squared to obtain z independent of cutoff. For k delta>h the full energy lies between e-z/(k delta-h) and e by Schur comparison. Averaging gives the sufficient thresholds in flux.json. At k>36 the positive trial beats all four competitors for all half-integer spins in this fixed benchmark (spin 1/2 directly). The numerical margins are floating-point eigenvalues. No unrestricted variational minimum, spontaneously large k or physical vacuum follows.

## Sources and limitations

Parallel intake through 152f83830 includes the 13209 reservation, Life 0.229, its sharp projected lapse bound and the photon replay note. Standard background includes the [Yamabe operator](https://arxiv.org/abs/0810.4879), [canonical evolution](https://arxiv.org/abs/gr-qc/9807041) and [topological defects](https://arxiv.org/abs/1006.0690). These do not establish the packet-specific results. The largest open question is why the actual exchange should make the local clock a pure multiplier and impose the same ordering algebra on all matter and geometry.
