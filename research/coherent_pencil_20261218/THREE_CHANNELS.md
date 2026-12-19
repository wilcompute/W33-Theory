# Two qutrits, threefold cancellation and a representation obstruction

The [gauge calculation](GAUGE_WAVE.md) is separate. Run the named Python scripts in this directory and redirect stdout to the matching JSON. fusion.py writes its JSON directly and needs mmgroup and GAP. These are models and finite tests. The hardware and microscopic Hamiltonians are inputs.

## An encoded geometric gate

Each [pairing code](LOOP_AND_TENSOR.md) uses four four-level blocks. On any one block every matrix unit compresses to its trace times logical identity divided by four. bus_logic.py checks all matrix units. A sum of cross-register two-block terms thus projects to a scalar. With strictly invariant codes at every instant these terms cannot entangle. Intermediate leakage, mediation or larger interactions can escape this restriction.

Assume a common harmonic mode with switchable conditional displacements driven by a pair projector in either register. Each projector has rank one on the code. Local qutrit rotations and opposite drives give the difference of two orthogonal projectors $L=\mathrm{diag}(-1,0,1)$. This extra coupling is assumed. The oscillator method is related to [qubus gates](https://arxiv.org/abs/1208.5238).

Let X and Y denote L on the two registers. A sequence of displacements by $rX,irY,-rX,-irY$ closes the bus and gives $\exp(2ir^2XY)$ by the Weyl multiplication law. For $r^2=\pi/3$ this is qutrit controlled phase. Acting on two uniform states gives a maximally entangled pair. The signed area sets the gate. It is geometric and sensitive to area errors.

### Three-loop control

Use three successive rectangles with $r^2=\pi/9$, cyclically rolling the labels on both registers between rectangles. The inner product of two cyclic label sequences is 2 for equal labels and −1 otherwise. Thus the phase is a global factor times $\exp(2\pi i\,\delta_{ab}/3)$. Since $\delta_{ab}=1-(a-b)^2$ modulo three, local phases and a label inversion give controlled phase.

Under a small constant detuning each pulse j is rotated through $j\delta$. Each rectangle closes at zero detuning. Its first displacement derivative is linear in its two labels, so the three derivatives sum to zero. The phase derivative within a rectangle is $-2r^2(a^2+b^2)$, and inter-rectangle phase corrections start at second order. The sum of squared labels is two per arm, leaving only a global first-order phase. Numerical tests remove this global phase.

| Detuning per pulse | Simple residual displacement | Cyclic residual | Simple relative phase error | Cyclic relative phase error |
|---|---:|---:|---:|---:|
|0.01|0.02909|0.001330|0.04157|0.000460|
|0.001|0.002896|0.00001336|0.004186|0.00000454|

The oscillator truncation check compares columns for initial number states 0,1,2 with cutoffs 16,32,48. No photon loss, pulse duration error or imperfect local rotation is included.

## Repairing the Tao source

parity_source.py uses the pattern weights of [the six-photon source](TAO_SOURCE.md). A count-dependent tapping policy maximizes usable output by backward recursion. With d recorded, n=6−d and no previous losses, a tap of power t assigns the next value at d+j weight $\binom nj(t\eta)^j[(1-t)s]^{n-j}$. Here s is survival each round. Reaching four succeeds, overshooting or running out of rounds fails. A separate forward calculation tracks all losses and false positives including unmonitored losses in the vacuum filters. The policy is numerically optimized, without a global optimality claim.

With exactly six inputs and four true or undercounted detections, at most two photons can remain. Odd parity in both arms therefore guarantees one in each, and a lost photon cannot pass. The checks must measure only total arm parity and preserve superpositions over rails. An ancillary controlled $(-1)^{N_{\rm arm}}$ followed by an X readout would implement this in the ideal model. This is an added nondemolition resource, beyond passive optics. See [repeated parity measurements in a microwave cavity](https://arxiv.org/abs/1311.2534) for context.

At 95% detector efficiency, .998 survival and 100 rounds, approximately 21.67% of trials have a good pair. Raw conditional fidelity is 70.57%. With independent 1% parity readout flips it becomes 99.66%. Three independent readings per arm and majority vote give 99.990% at 21.66% acceptance. These assume zero additional backaction or loss during parity checks. Dark counts, distinguishability and phase noise can leave corrupt two-photon states undetected. The model does not establish fault tolerance.

## Monster complement

fusion.py finds two explicit pairs conjugate in the Mathieu group by GAP, verifies the conjugators on all 24 points and checks their Mathieu encodings with mmgroup. The restricted character of the [2579-dimensional complement](LOOP_AND_TENSOR.md) at nonidentity equals that of the K-fixed space because removing regular summands changes only the identity trace. On cycle type $2^{12}$ the traces are 275 and −13. On $1^4 2^2 4^4$ they are 51 and 19. Characters must be constant on conjugate elements. Hence no extension along this support embedding to M24 or to a Conway group containing that coordinate M24 is possible. This concerns the quotient representation, not the full Monster. See [ATLAS](https://brauer.maths.qmul.ac.uk/Atlas/v3/permrep/M24G1-p24B0).

The complex Clifford algebra on 24 generators requires module dimension a multiple of 4096. Even a compatible ordinary half-spin constituent of dimension 2048 fails. Every coordinate permutation fixes a vector, so the difference of half-spin traces vanishes. Their absolute trace is $\sqrt{\det(I+g)}/2$, zero on even-length cycles and otherwise $2^{c(g)/2}/2$ with c the cycle count. The absolute nonidentity sum is 256. For any ordinary spin lift, each irreducible of degree d would therefore occur with multiplicity at least $(2048-256)d/192$. Two six-dimensional irreducibles are absent in the complement. This excludes the ordinary half-spin route independently of lift signs. Other embeddings or projective actions require separate analysis.

## CP ordering and the three-channel experiment

cp_chain.py uses the fitted shapes in data/toe_pass13001_threshold_{12,3}_0.6.json under split_c2_flux. It projects the quantized angular oscillator of flux_rotor.py at kinetic coefficient .0002. With $R=\cos a\cos b$, $C=f\sin a\sin b$, set $D=R^2+C^2+2RC\cos t$ and $Q=RC\sin t/\sqrt D$. The proposed nearest-neighbor energy is $-K Q_i Q_{i+1}$. Q is odd, so in the local parity doublet it is off diagonal with matrix element m. The projected model is the transverse-field Ising chain with field half the splitting and coupling $K m^2$. Its exact infinite-chain threshold is $K_c=(E_1-E_0)/(2m^2)$ and normalized spontaneous order is $[1-(K_c/K)^2]^{1/8}$ above threshold, from [Pfeuty](https://www.math.ucdavis.edu/~bxn/pfeuty1970.pdf).

| Branch | Effective local angle | Critical K | Normalized order at K=.005 | Four-site opposite correlation, 2 vs 6 states per site |
|---|---:|---:|---:|---:|
|12|92.788°|.001025|.99465|.98885 vs .98939|
|3|92.618°|.001592|.98672|.97095 vs .97154|

These are normalized order parameters in the selected broken phase. Finite parity eigenstates still have zero odd mean. A small four-site truncation test does not prove infinite-volume ordering for the untruncated model. The shapes, kinetic scale and coupling are inputs. Neither sign is preferred.

threefold.py tests a separate static mechanism for competing forces. Give three channels angles $t+2\pi j/3$. The means of D and its square become constant by cancellation of the first two harmonics. The first residual in the mean of the cube has peak-to-peak size $(2RC)^3/2$. A common background force proportional to either D or its square therefore cannot tilt the angle. Simply averaging the desired flux potential as well destroys most of its contrast. Instead give a mobile excitation the three diagonal energies $-Q_j^2$ with equal hopping −h between distinct channels. This matrix is equivariant under cyclic shifts and conjugation. The minimizing branch is reported in the 60°–120° fundamental interval. Large hopping moves it toward the boundary.

At h=.0001 the minima are about 93.595° and 93.406°, within .05° of the fitted-shape flux optima. In the zero-hopping tagged control an uncompensated +.01 D moves the angles to 102.592° and 102.930°. Balanced channels remove this shift. Weights (1/3+.01,1/3−.005,1/3−.005) leave shifts near .14°. For h=.001 the mobile minima move by several degrees. The mechanism requires equivalent background channels and weak hopping, and it permits higher harmonics. The static three-channel and projected-chain calculations are separate. No simultaneous microscopic derivation or new fit to experimental data is claimed.

### Joint test and a discriminating window

mobile_chain.py combines a quantized mobile selector with the chain, in the adiabatic oscillator approximation. Restrict to the cyclic invariant sector on three sheets, so sheet j carries the shifted wavefunction $\psi(t+2\pi j/3)/\sqrt3$. This is an assumed symmetry sector. The script verifies the intertwining equation in the full three-sheet discretization. In the reduced sector the local Hamiltonian is
$$-\kappa\partial_t^2-Q(t)^2-h(T_{2\pi/3}+T_{-2\pi/3}),$$
where T translates the angle. Balanced background terms through D squared contribute only constants. The chain couples the Q observables relative to the active sheet.

At K=.005 the first projected-chain transition in the tested small hopping bracket occurs near $1.228\times10^{-5}$ on branch 12 and $8.820\times10^{-6}$ on branch 3. At $h=10^{-5}$ the local angles are 92.801° and 92.627°, yet the projected critical couplings are .004258 and .005459. Thus the two fitted geometries fall on opposite sides of ordering in this example. The four-site normalized correlations change by less than .0006 between two and six states per site at this hopping. Increasing the angular grid from 192 to 384 shifts the hopping boundaries by less than .011%. For h=.001 the isolated doublet fails and the projection should not be trusted. The window is a sensitivity test, not a preference from experiment. Neither K nor h has been independently determined.
