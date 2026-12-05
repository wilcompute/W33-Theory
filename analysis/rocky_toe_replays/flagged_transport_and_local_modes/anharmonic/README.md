# Local anharmonicity splits the exact geometry–flux doublet in either direction

The [local dart oscillator model](../../guarded_sum_and_dart_oscillators/dart_oscillator_vacuum.md) found exactly the same harmonic spectrum for the lowest nonflat geometry and the cheapest opposite-flux pair in a flat geometry. The affected 18 darts are respectively an untwisted 18-cycle, or three 6-cycles at twists 0,+2pi/3,−2pi/3. The other 24 darts are unchanged, so they cancel even when identical local interactions are added to both models. Here the geometry and flux sectors are held fixed and we change the oscillator interactions; there is no transition calculation in this note.

## Strictly local, gauge-invariant perturbations suffice

Add lambda times the sum of one-dart radial potentials F(|z_j|²) with z_j=x_j+i y_j for the two real coordinates of that dart. The harmonic single-coordinate variance on a ring is
```
v(l,w) = (1/(2l)) sum_k [1−2 epsilon cos(2 pi (k+w/3)/l)]^(-1/2).
```
Write x=v(6,0), y=v(6,1)=v(6,-1), v_g=v(18,0)=(x+2y)/3. The equality is the exact harmonic spectrum identity. The expansion of (1−2epsilon cos theta)^(-1/2) has nonnegative Fourier coefficients, strictly positive at frequency six, hence x>y at every 0<epsilon<1/2. Each Gaussian dart has |z|² distributed as 2v times a unit-mean exponential random variable. Write g(v)=E[F(2v X)], so the right derivative of the flux-minus-geometry energy difference is
```
6 [g(x)+2g(y)−3g((x+2y)/3)].
```
For integrable strictly convex F this is positive by Jensen. For strictly concave F it is negative. Both signs occur with positive, stable local perturbations; the order is not protected by the harmonic spectral identity.

- **Quartic stiffness**, F(s)=s²: g(v)=8v², giving exactly +32(x−y)². The low-coupling onset is (480249/131072) epsilon^12 + O(epsilon^14), because the leading variance difference is (693/2048) epsilon^6.
- **Saturating stiffness**, F(s)=1−exp(−s): g(v)=1−1/(1+2v), and the slope is exactly −48(x−y)²/[(1+2x)(1+2y)(3+2x+4y)]. The unstable negative quartic is not needed.

## Guaranteed finite interval, not only a formal diagram

Let H(lambda)=H0+lambda W for either positive interaction. With W expectation a and variance B in its harmonic ground state, and omega=sqrt(1−2epsilon), the variational upper bound is E0+lambda a. The first excited energy is at least E0+omega by positivity, so Temple's lower bound is E0+lambda a−lambda² B/(omega−lambda a), when lambda a<omega. Apply the lower bound to the sector with higher first derivative and the upper bound to the other sector. If the positive derivative difference is d, exact ordering follows for
```
0 < lambda < d omega/(B+d a).
```
This estimate is deliberately conservative and only guarantees ordering in a small interval. For the flux-sector quartic W, a<=36/omega² and B<=6480/omega⁴ on the 18 differing darts, by Gaussian exponential moments and Cauchy–Schwarz for covariances. Together with the binomial lower bound d>=(480249/131072) epsilon^12 this gives an entirely explicit sufficient positive interval. For the bounded concave perturbation in the higher-slope geometry sector, a<=18 and B<=81 give a corresponding bound.

In the Gaussian replay, C_ij=<z_i z_j*> is the Hermitian K^-1/2 on each ring. The exact component-wise Wick covariance for the two local quartics is 16 C_ii C_jj |C_ij|² +4 |C_ij|^4. This yields the printed *numerical* Temple estimate as well as the rigorous conservative formula. At epsilon=.35 the derivatives are +1.09548e-4 (quartic) and −5.66489e-6 (saturating). It is the local intensity distribution, not just the normal-mode frequencies, that distinguishes the nearly degenerate sectors.

Replay: `OPENBLAS_NUM_THREADS=1 python split.py`. The code reconstructs complex stiffness matrices and independently checks the spectral identity and both slope expressions. This is a static perturbation of the chosen oscillator Hamiltonian; it does not determine the microscopic interaction of W33.

## A local spectral probe resolves every harmonic impostor in this census

The companion [complete Heawood inverse-spectrum census](../extra/README.md) finds seven collision pairs and one triple. Independently reading its exact profiles, `resolve_profiles.py` checks that each collision class, sorted from largest genus to smallest, is a single chain of elementary expansions: replace one untwisted ring of length 3l by three rings of length l with twists 0,+,−. Each expansion leaves the harmonic spectrum unchanged and strictly increases the onsite-quartic slope by (16l/3)[v(l,0)−v(l,1)]² for every stable nonzero epsilon. Thus **harmonic spectrum plus one quartic derivative distinguishes all 86 unsigned face/flux profiles in the complete Heawood census**, without preparing a separate zero-flux reference. It does not distinguish the full rotation mask or flux signs within a profile.
