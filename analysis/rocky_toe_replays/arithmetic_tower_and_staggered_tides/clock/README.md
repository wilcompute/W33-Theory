# The rotating clock passes side 289, but compact rational kicks have exact resonances

This pass continues the [rotating-axis compact U(1) clock](../../interacting_clock_and_causal_tides/clock/README.md) at the master snapshot `764496c8f5db7a1936fd02294b61116cd78e25da). The arithmetic and compact-unitary statements below use different representations of the same design; a finite-field quadratic certificate does not prove physical propagation.

## Exact characteristic-three result

With D=3, one period is the product of the three quadratic updates U3 U2 U1 (preferred axis 1, then 2, then 3). At each nonzero torus momentum use A_g=0 as a gauge slice on a nonzero gradient component d_g, and solve d* E=0 for E_g. The four independent coordinates are the two remaining A and E components. If i,j run over those axes, the effective electric matrix is
```
N_eff,ij = N_ii delta_ij + N_gg d_i d_j* / |d_g|²,
```
and the magnetic matrix is the principal submatrix of K. Within each stage N_eff K_eff=mL I exactly, so the upper-left block of the symplectic shear product is (1−delta² mL)I. The update step delta=1/260 reduces to −1 in F3.

The program represents F3 polynomials modulo Phi_n(X)=Σ_{j=0}^{16}X^{j n/17}. The multiplicative order of 3 modulo n is phi(n) at n=17 and 289, so these quotients are fields; the earlier [static tower proof](../../joint_spectra_and_compact_gauge_clock/extra/README.md) proves the order statement for all higher powers too. Here only the two stated levels are enumerated. On the 3D momentum exponents we quotient by:
- independent coordinate reflections, preserving each stage with the link reflection phases;
- cyclic axis rotations, conjugating the product by shifting the start of the period;
- Frobenius, preserving the ranks of U−I and U+I.

For inversion normalization, (z−1) Σ_{k=1}^{n−1}k z^k = n at z^n=1, z≠1. The code checks every inverse. Fraction-free row operations compute exact ranks in characteristic three. Representatives cover each triple once up to these equivalences:

| Side | Orbit representatives | Nonzero momentum triples | physical +1 | physical −1 |
|---:|---:|---:|---:|---:|
|17|31|4,912|0|0|
|289|7,502|24,137,568|0|0|

The first reproduces the prior exhaustive result without orbit reduction. For the larger side, the test covers the whole box, not a random sample. This does not prove rotating-clock cleanliness on higher 17-powers or real-time interacting stability.

## Exact compact effect: rational kicks freeze local magnetic operators

Each stage of the full compact quantum clock uses integer link flux E and a real quadratic electric kick exp(−i delta g² EᵀNE/2), followed or preceded by the magnetic cosine kick (the argument works for either order). Let W_s be any contractible Wilson loop, shifting E by its signed integral loop vector s. Let delta g²=2 pi a/p for integers a,p with p>0. Conjugation of W_s^p by the electric kick multiplies it, on electric basis E, by a phase determined by
```
(E+p s)^T N (E+p s) − E^T N E
= 2p E^T Ns + p² s^T Ns.
```
After multiplying by pi a/p the first term is a multiple of 2 pi. For a contractible loop, s^TNs is even: the ordinary sum of squared integer flux reduces modulo 2 to the total signed link sum, which is zero for a contractible loop; the added squared derivative terms reduce to sums of lattice differences, also zero. Thus W_s^p commutes with every electric stage as well as every magnetic stage, exactly and at any volume. No quadratic approximation or perturbative small-field expansion is taken. W_s^(2p) even commutes for arbitrary closed loops including odd winding length without the parity check.

At p=1 even the fundamental local plaquette observables are all frozen stroboscopically. In fact each electric stage is then a uniform link-angle shift by pi a, which leaves every contractible magnetic observable fixed. This is an exact revival of the electric *kick*, not a proof of confinement or of ordinary weak-coupling behavior. For large p the guaranteed operator probes the pth harmonic and does not imply a frozen small-field photon. The conservation laws do show why arithmetic rank and perturbative cone repair cannot establish a generic nonperturbative Floquet phase. Static Euclidean [nonconfinement results for a Villain U(1) action](https://doi.org/10.1103/PhysRevD.21.2291) do not cover this driven unitary.

### Frozen magnetism can coexist with exact quadratic heating

At p=1 write kappa=delta/g² and let V=sum of the three unscaled magnetic potentials. The uniform angle shifts leave V invariant. Starting at the exact gauge-invariant E=0 state (constant angular wavefunction), after t full periods the state is exactly exp(−i t kappa V) times that wavefunction. It follows without truncating the compact rotors that

```
sum_e <E_e²> = (t kappa)² integral_Haar (sum_e |partial_e V|²)
             = 150 L³ (t kappa)².
```

For periodic L≥5, different Fourier characters of the angles are orthogonal unless their loop vectors agree up to sign. There are three fundamental plaquettes per site with cosine coefficient 3 and flux-vector squared norm 4. There are six second-difference plaquettes per site with coefficient 1 and norm 32 (two link types give squared norms 20 and 12). Their Haar sin-squares each integrate to 1/2. The slope 150 per site follows exactly; the included enumeration independently verifies characters and norms at L=5,6,7. This is an explicit compact driven heating example, even while the magnetic distributions alone are unchanged. It is at the exact resonance, not a prediction for generic or weak-coupling drives.

A finite-volume near-resonance bound follows by telescoping stages. Keep the magnetic coefficient kappa fixed in the comparator and detune the electric angle by epsilon. On the exact resonant reference state exp(−iG) for any intermediate phase G, the detuned electric unitary differs in vector norm by at most |epsilon| ||EᵀNE exp(−iG)||/2. Acting on this reference state gives a multiplication term (grad G)ᵀN(grad G) plus i tr(N Hess G), up to the common phase. The bounded local loop sums give a bound C L³(|kappa| t + kappa² t²) at partial depth t, with C volume-independent. Hence the entire detuned state from E=0 differs by at most C' L³ |epsilon| (|kappa| t² + kappa² t³) through t periods. This controls a finite-time neighborhood for bounded measurements, not the unbounded electric second moment, long-time heating, or a thermodynamic resonance width.

Replay:
```sh
g++ -O3 -std=c++17 -DSIDE=17 tower_screen.cpp -o tower17 && ./tower17
g++ -O3 -std=c++17 -DSIDE=289 tower_screen.cpp -o tower289 && ./tower289
python resonance.py
```
