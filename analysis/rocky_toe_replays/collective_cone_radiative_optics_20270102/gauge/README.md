# Finite-spin magnetic Bianchi algebra and native quantum photon diagnostics

These are fixed-spin, fixed-coupling controls beyond the preceding joint weak-hopping/large-spin oscillator limit. The underlying quantum-link idea is established by [Chandrasekharan and Wiese, 1997](https://arxiv.org/abs/hep-lat/9609042); compare the preceding native spin-S packet in the repository. Finite quantum links are noncommuting, not classical link phases. Here that distinction yields two sharp local certificates which constrain any proposed microscopic identification of magnetic curvature.

## 1. Exact local obstruction to bare magnetic Bianchi identity

Take the actual nearest-axis cube embedded in the native doubled cubic graph: A on even vertices and B on odd vertices. Orient its six square faces outward. Every edge appears twice with opposite sign. For classical unitary U(1) link phases, the product of these six Wilson loops is I in any order. For physical spin-half links use U=S+, U†=S−, both norm one. On each edge the ordered product is instead |0><0| or |1><1|, depending on which incident face acts first. Therefore each of the 6! ordered face products is a rank-one diagonal projector on the twelve-link occupation basis. Reversing convention exchanges complementary bit patterns and does not change the result.

`cube_phase.py` enumerates exactly 720 permutations: there are 426 distinct patterns (the acyclic orientations of the dual octahedral graph). Multiplicities are 240×1, 144×2, 36×4, 6×8. The order-symmetrized Bianchi operator obeys, in every state and every external Gauss sector,

```
0 <= (1/720) sum_order W_order <= (1/90) I.
```

Thus even its *maximal* expectation is 0.01111, far from 1. This does not rule out an infrared gauge field, but bare microscopic Wilson loops cannot be identified with the commuting compact-angle holonomies obeying the usual algebraic Bianchi identity. No rescaling repairs the rank-one nature of individual orders. The statement is coupling- and volume-independent.

For general half-integer spin normalize U=S+/(S+1/2), its exact spectral norm. Each link's two possible factors are `1-(m±1/2)^2/(S+1/2)^2`. Moving each |m| toward 1/2 while preserving its sign cannot decrease either factor. With |m|=1/2 each product is `r^d`, where `r=1-1/(S+1/2)^2` and d is Hamming distance to the spin-half pattern. This reduces optimization to 4096 sign masks and 426 weighted order patterns. The exact maximal symmetrized values are 0.011111, 0.230131, 0.515347, 0.687939 at S=1/2,3/2,5/2,7/2; 0.998536 at S=63.5. The mean distance is exactly six for every pattern, giving leading defect `6/(S+1/2)^2` uniformly over those finitely many patterns. These are unrestricted local upper bounds, not claims that a chosen gauge vacuum attains them. Integer spins with spectral-normalized ladder can attain 1 on all-m=0 locally, but the operator still is not I on the full register.

## 2. An operational compact-angle measurement has an irreducible local monopole-label floor

On each spin-half link define the canonical covariant phase POVM `dM(θ)=|θ><θ|dθ/(2π)`, `|θ>=|0>+e^{iθ}|1>`. Its first Fourier moment is S+ or S− according to the sign convention. Measure all twelve links and compute five independent outward face principal angles in [−π,π]; the sixth is minus their sum modulo 2π. The usual principal-angle monopole *label* is nonzero iff the sum of the five lies outside [−π,π]. Because this measurement is operationally noisy at finite link dimension, its result is NOT an intrinsic monopole excitation number operator.

The induced positive effect M commutes with all vertex Gauss generators; any cube density matrix, including one entangled with exterior charges, decomposes into 2656 local divergence blocks (max dimension 9). In each block the difference of two integer occupations is a unique integral combination k of five face cycles. The Fourier coefficient of M is exactly the integral on u in [0,1]^5 of `(-1)^sum(k) exp(2πi k·u)` multiplied by the indicator `sum(u) not in [2,3]`. Uniform diagonal is 9/20. To evaluate the nonzero modes use inclusion-exclusion over the cube: the simplex cumulative transform has Laplace transform `1/s product_i (s−2πi k_i)^−1`. Repeated-pole expansion at integer thresholds yields a rational polynomial in 1/(2π) of degree at most five. The script evaluates the coefficients independently in floating point and exact fractions; encloses π by the alternating Machin arctan series; rounds to rational matrices with certified entrywise error; and uses exact rational LDL positivity for M−0.224I and 0.562I−M including rounding margins.

```
(224/1000) I < M < (562/1000) I
```

The exact certificate covers all 4096 occupation rows, all 2656 divergence blocks. Numerical extreme eigenvalues 0.2242741144 and 0.5616811327. Thus every quantum state has at least 22.4% nonzero **measured principal-angle monopole labels** for this specific local readout. This is a measurement-resolution obstruction rather than proof of physical monopole proliferation, confinement, or absence of emergent photons. At larger spin the phase POVM can become sharper; coarse/dressed magnetic observables rather than primitive readout are required to establish a physical Coulomb phase.

## 3. Fixed-spin pure induced ring, actual many-body spectrum on thin native quotients

`native_binary.py` implements the preceding nine local square stencils on L×1×1 *labelled* doubled-cubic periodic quotient. Collapsed stencils with repeated physical link are excluded; no extra winding plaquettes added. Gauss count three and all winding zero imposed. Hamiltonian `H=-K sum(W+W†)` with K=1 (the charge-generated leading coefficient 5t^4/(2Δ³)). This is pure kinetic, not the prior RK equal-superposition comparator. All connected components checked, with row-degree ground-energy bound for candidates; actual probe-seeded reorthogonalized Lanczos, direct f-sum, and conjugate-gradient static susceptibility agree. The two transverse Fourier probes are symmetry related. The result is a thin-tube test, not the large-volume 3D limit and not the full all-orders charged Hamiltonian.

| L | states | ground component | lowest substantial pole/K | pole fraction | static χK |
|---:|---:|---:|---:|---:|---:|
|2|41|41|2.928718|0.993598|0.186636|
|3|465|465|2.874098|0.906241|0.058422|
|4|6437|5021|2.560606|0.874435|0.047167|
|5|92773|92773|2.597811|0.750763|0.025366|

Here χ=2 sum w/E. The decreasing smallest k does not exhibit a sharp acoustic pole of finite static susceptibility on these sizes; no justified bulk extrapolation. Notice the fragmented L=4 sector, with all three components checked. The IR conclusion still must come from growing all three dimensions.

## 4. Full finite-coupling dynamics with quantum charge fluctuations

`charged_cube.py` uses one and two adjacent open native cubes with supplied boundary neutral count one at each vertex (external occupations fixed in this local comparator). Use actual S=1/2 elementary link flips `-t(S+ + S−)` accompanied by changes to endpoint charge, q=local deviation with proper bipartite signs. Cap |q|≤1, H0=Δ sum q², Δ=1. No ring replacement, inserted magnetic term, or flat-sector projection. The two-cube 20-link graph has 141,421 actual physical charge/occupation states. The local angle POVM commutes with divergence, so its expectation uses coherent off-diagonal reduced density inside each charge block. At t/Δ=.05,.1,.3,.6,1 the measured monopole-label probability per cube of the two-cube ground state is .283389,.285115,.314591,.377291,.394490; on the same states the surface average is .005989,.005813,.003589,.000841,.000453. At t/Δ=.1 neutral probability .949385, mean squared charge per vertex .0086016, while at t/Δ=1 they are .009403 and .394986. A transverse electric probe has harmonic mean spectral energy 0.00069444 at .1, 1.6540 at 1; the associated static susceptibilities 179.813 and .249427. The low-frequency scale and increasing real quantum charges are distinct from the finite-spin phase readout floor. Both cubes agree to numerical precision. These are fixed-strength open control graphs, not a thermodynamic photon/mirror/monopole theorem.

Replay: `python cube_phase.py; python native_binary.py; python charged_cube.py` (NumPy/SciPy; for numerical reproducibility use one BLAS thread if available). All three scripts were run successfully server-side; frozen JSON contains the complete reported checks. The exact certificates use only integer/rational arithmetic for the combinatorial and positivity claims. Numerical low-weight spectral poles may vary slightly with floating-point eigensolver convergence; the sum rules and primary observations are robust. No physical laboratory experiment or fixed-coupling 3D deconfinement theorem is claimed.
