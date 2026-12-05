# Off-resonant compact clock with magnetic defects on an open cube

This is real-time, nonperturbative evolution of a finite gauge-invariant rotor regulator. It tests the [rotating compact clock](../../arithmetic_tower_and_staggered_tides/clock/README.md) beyond the Gaussian approximation, but is deliberately a single open cube. It is not a thermodynamic photon, propagating monopole pair, bulk confinement or deconfinement, or proof of a limiting speed.

## Construction

The 12 directed links and eight gauge vertices have five independent cycles. An integer spanning-tree map gives the exact divergence-free electric flux E=Ck. In the conjugate angular representation the six oriented plaquettes are linear combinations of five chord angles; outward-oriented combinations sum to zero before compact branch reduction. The sum of their principal angles divided by 2 pi is the integer magnetic defect observable m, in the sense of [DeGrand–Toussaint](https://doi.org/10.1103/PhysRevD.22.2478). The open boundary allows the cube's charge to change; no claim is made about conserved total magnetic charge in a periodic lattice.

Each stage rotates the anisotropic electric form and its corresponding magnetic potentials. The second difference is zero-extended outside the open cube; on a tangential plaquette row of length one, the high difference produces Wilson characters of F, −2F and F, with no replacement by a quadratic expansion. The chord angles are put on an odd n-point grid and centered integer k is used for the electric diagonal. Alternating FFTs then implement each finite matrix unitary to rounding error, with exact Gauss reduction. The finite angular regulator uses chord rather than independent link cutoffs; convergence in n is tested numerically but need not hold at late times. The uniform initial angular wavefunction is the exact electric vacuum. Two separate localized initial angular packets have the same shape, centered at flat flux or at equal outward principal angles pi/3 (one magnetic defect). They are not ground states.

Apply equal and opposite local kicks exp(±i .15 sin F_bottom) and subtract the later expectation of sin F_top, dividing by .30. The response distinguishes transfer from common background drift. This is a finite-amplitude central difference, not an exact linear susceptibility at all couplings. Defect probabilities are measured in the positive-kick preparations. These are bounded local gauge-invariant observables; E² is separately reported as a cutoff diagnostic.

## Verified behavior

At electric revival delta g²=2 pi, both preparations' angular distributions and the opposite-face response are frozen to roundoff, while the electric vacuum heats. The exact unregulated cube coefficient is 780 (t delta/g²)² for total E²: in a full period its magnetic potential has coefficient 7 on each of the six fundamental plaquettes and 2 on each doubled plaquette. Their electric-shift squared lengths are 4 and 16, respectively, and the Haar sin-square average is 1/2. At t=96 the prediction is 3.9845927e−5 (directly computed from the displayed formula), matching the grid readouts to the printed precision. This uses angular orthogonality, not a measurement of a continuum heating rate.

Two different off-resonant tests both break the frozen behavior. At g²=1 and t=48, n=11 gives opposite-face responses +.0096262 (initially flat) and +.0089465 (initially a defect), with defect probabilities .35790 and .55070 (from approximately .00012 and .99947). At g²=.5 and t=48, n=13 gives opposite signs, +.0357711 and −.0223184, with defect probabilities .24596 and .53701. At the same coupling/time n=11 gives +.0357368 and −.0223116 (the responses agree within 0.10%), and defect probabilities .24547 and .53686. Even a small detuning from exact revival (g²−520 pi=.25, only an electric phase change of .000962 per stage unit) produces a strong finite-time difference: at t=16, n=11 cross responses are −.08221 and −.01721, and the initially flat packet's defect probability rises to .09748. The n=7 and n=11 grids agree qualitatively but not at percent-level precision, especially for defect-prepared and late quantities. This is evidence for state-dependent transfer on the compact finite control, not confinement, a pole, or even a uniform cutoff-independent limit for each long-time number.

Replay with NumPy and SciPy, e.g.:
```sh
OPENBLAS_NUM_THREADS=1 python cube.py 7 120
OPENBLAS_NUM_THREADS=1 python cube.py 11 96
OPENBLAS_NUM_THREADS=1 python cube.py 11 48 .5
OPENBLAS_NUM_THREADS=1 python cube.py 13 96 .5 1
```
