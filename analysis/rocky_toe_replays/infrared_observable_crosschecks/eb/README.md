# Does a magnetic probe independently sharpen the photon line?

Finite-volume test of the supplied cubic compact spin-one Hamiltonian $H=g\sum_l E_l^2-A$, not a W33 construction. Here $A=\sum_p(U_p+U_p^\dagger)$ with unit allowed plaquette-shift amplitudes. Use the full active zero-flux component at $L=2$: 146,327 configurations and 2,472,288 nonzero directed exchanges. The uncoupled frozen configurations do not contribute to the vectors used here. Use momentum $(\pi,0,0)$, $\widehat q=2$, and both transverse polarizations, with agreement checked at $10^{-9}$ for the operator Gram matrices and orthogonality checked between polarizations.

## An exact redundancy

For a transverse Fourier electric probe $E_y(q)$, the diagonal electric term of $H$ commutes with it. Each $xy$ plaquette flip changes one $y$-link on each $x$ face by opposite amounts. The spatial Fourier difference is $e^{iq}-1$, which equals $i\widehat q e^{iq/2}$. Thus the bare transverse Fourier plaquette current is, up to a phase, $[H,E_y(q)]/\widehat q$ with the plaquette Fourier coordinate placed at its center. The same holds for the second polarization. The replay additionally checks the exact integer difference on every legal move at $L=2$. Multiplying the physical Hermitian current by a phase allows real vectors for this comparison. Acting on the ground state, the phase-adjusted bare magnetic vector is exactly $B|0\rangle=(H-E_0)E|0\rangle/\widehat q$. It supplies the **same support** and the same spectral weights multiplied by $(\omega/\widehat q)^2$. In particular a joint electric/bare-magnetic block measures derivative moments of one underlying spectral measure. A shared peak in these two operators is not independent evidence for a Maxwell mode. A combination $aE+bB$ simply multiplies the original vector spectral amplitudes by the linear energy filter $a+b\omega/\widehat q$.

## A genuinely different magnetic operator

Dress each directed plaquette current by the sum of the squares of the out-of-plane electric fields on the forward and backward links at its four corners. Those eight spectator links commute with the shift, and the dressing respects the plaquette orientation, translation, and the interchange of polarizations. This operator is distinct from any linear combination of the bare electric probe and bare magnetic current on the ground state. The numerical check reports the component of its normalized state outside the two-vector span.

Use a sparse ground solve and reorthogonalized block Krylov with numerical deflation to check the first supported Ritz peak. For each listed probe subspace, solve the Rayleigh problem. Also solve the Euclidean generalized eigenproblem after the same differenced filter as the prior pass ($h_0=.3,h=.7$) using the projected Krylov spectrum. These are finite-volume numerical checks, not rigorous eigenvalue enclosures. The tabulated gaps are dimensionless in ring-exchange units.

At $g=.02$:

| Probe(s) | Rayleigh energy spread | Fraction in first supported Ritz line |
|---|---:|---:|
| Electric | .506740 | .985648 |
| Electric and bare magnetic | .187986 | .999012 |
| Electric and dressed magnetic | .501842 | .986435 |
| All three | .187932 | .999019 |

A longer Krylov run (23 rather than 18 blocks) reproduces every displayed digit at $g=.02$ and reduces the first-peak residual to $1.1\times10^{-9}$. The common line is at $\omega=2.990823613$, with a full-state residual around $7.1\times10^{-8}$. For the Euclidean filter the all-three optimized vector gives .999455 in the first supported line, against .986294 for the electric probe alone. The dressed vector by itself has only .780723 in the line. Qualitatively similar results occur at $g=.25$ and $g=1$ (see raw output). The apparent advantage of the two-channel test is primarily the **commutator**, not independent magnetic information. This particular local extra operator buys little beyond it. Do not infer masslessness, continuum dispersion, or a successful larger-volume estimator from one $L=2$ momentum.

The stronger larger-size test is to monitor the operator orthogonal to both bare probes, not use duplicate temporal moments as independent evidence. For a loop-built alternative, a larger off-diagonal loop insertion would need new path estimators with separated insertion times and noise/mixing benchmarking. Variational/GEVP context: [Blossier et al.](https://arxiv.org/abs/0902.1265); quantum link construction: [Chandrasekharan and Wiese](https://arxiv.org/abs/hep-lat/9609042).

## Reproduce

From this directory, using the repo's [spin-one comparator source directory](../../spin1_spectra_live_regge_native_winding/) on the include path:

```sh
g++ -O3 -std=c++17 -I../../spin1_spectra_live_regge_native_winding eb_enumerate.cpp -o eb_enum
./eb_enum > eb_rows
OPENBLAS_NUM_THREADS=1 python eb_probe.py eb_rows
```

Set `EB_KRYLOV_BLOCKS=23` and append `.02` to the Python command for the longer Krylov cross-check. Requires C++17 and Python with NumPy/SciPy. The generated state dump is not included.
