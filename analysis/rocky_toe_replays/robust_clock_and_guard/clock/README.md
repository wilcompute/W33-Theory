# Clock disorder can become an erasure; a neutral output port can still dephase data

This extends the [marked autonomous carrier](../../autonomous_carriers_and_refined_code/autonomous/README.md). It complements the [parallel toroidal dynamics](https://github.com/wilcompute/W33-Theory/commit/f61caf3f52e777cf31512f494df8e18f34fde663), which studies geometry amplitudes and coherent handle intertwiners, not stochastic output capture. The same two issues recur: clock-motion errors need not be logical errors, but only if the motion cannot distinguish the logical state.

## Arbitrary scalar clock errors: exact conditional work

Let U_t be the intended gauge-preserving work primitive on the t-th clock hop, and W_t=U_(t-1)...U_0 its prefix. Define D=sum_t |t><t| tensor W_t. For a scalar hopping Hamiltonian H_c on a single marked path, arbitrary position-only diagonal energies or nearest-neighbor hopping errors (including time dependence) preserve

```
H_phys(t) = D [H_c(t) tensor I] D^dagger.
```

The identity holds even for input entangled with a spectator. Observing position t gives a scalar amplitude times W_t. At the final port the conditional logical gate is exact, with state-independent arrival probability. At an earlier port one can undo W_t after learning its position, if one has coherent access to that prefix inverse. This is not a claim that the original open-loop pi time is reliable: 256 static draws with bonds ±20% and onsite shifts uniformly ±.4 in Omega=1 units gave closed-clock pi arrival probabilities from .5782 to .9494, median .8214. The finite-dimensional factorization of every block was checked independently. Static spin-chain disorder has known effects on unconditional arrival ([Zwick et al.](https://doi.org/10.1103/PhysRevA.84.022311)); the useful distinction here is its action on the gauge-controlled *work*.

## Stop on arrival, without reading the data

An ideal neutral sink at the final physical port has jump sqrt(kappa)|done><L| tensor I, with no further evolution of done. Extend D onto done with W_L. The entire scalar-clock Lindblad problem still factors, so the eventual stopped channel is exactly W_L if the sink captures all probability. For time-independent Hermitian tridiagonal H_c with every edge nonzero, A=-iH_c-kappa P_L/2 has every eigenvalue strictly in the left half-plane: a candidate eigenvector with zero real part would vanish at L and the tridiagonal recurrence would force all its entries to vanish. Therefore capture probability tends to one for every such finite disordered clock. No uniform time bound across arbitrarily weak bonds is claimed.

The exact clean-port mean time for the original eight positions at Omega=1 is
```
E[T] = 8/kappa + (33569/44100) kappa.
```
The exact rational replay constructs the integrated-survival Lyapunov matrix with terms only in 1/kappa, 1 and kappa, and checks its equation symbolically. The optimum is kappa=3.2418662, mean 4.9354289 (closed nominal transfer time pi). Too little absorption waits; too much inhibits arrival. At kappa=4 the 256 disordered clocks have median mean 6.439, maximum 18.229 in the tested sample; median survival at time 24 is .02829. These are example latency distributions, not a certified hardware bound. The reservoir and clock ports are supplied, not selected by the geometry.

## A gauge-preserving counterexample with exact dephasing

Make the onsite potential at L depend on the already-written neutral record b, with value delta_b. This perturbation is gauge invariant but not scalar on the work space. All records still arrive with probability one. After tracing the arrival-time mode, the record off-diagonal b,c is multiplied by

```
gamma_bc = kappa / (kappa + i (delta_b-delta_c)).
```

Proof: set A_b=-i(H_c+delta_b P_L)-kappa P_L/2. The temporal overlap is the start-port diagonal of the matrix integral exp(A_c^dagger t) kappa P_L exp(A_b t) dt. Its Sylvester equation has the exact scalar solution gamma_bc I, because A_c^dagger+A_b=-(kappa+i(delta_b-delta_c))P_L. All A_b are stable by the same Jacobi proof. Thus a terminal detuning difference equal to the sink rate reduces coherence to 1/sqrt(2), independent of the other bond values. A deterministic phase correction cannot restore the lost modulus. This is a failure mode even when every arrival is detected; it does not rule out a more elaborate time-resolved coherent receiver. Scalar disorder can be converted to lateness/erasures, but gauge symmetry alone does not make disorder scalar.

Replay: `OPENBLAS_NUM_THREADS=1 python robust.py` and `python clean_exact.py`. The former checks prefix blocks and the full cross-record Sylvester identity on many random clocks; the latter verifies the clean formula over exact rationals.
