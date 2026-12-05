# Real-time frequency-selective pulses on exact small spin-link systems

This executes the [prior pulse concept](../../arithmetic_tower_and_staggered_tides/photon/pulse.md) as actual time evolution of finite lattice gauge Hamiltonians, rather than only multiplying hypothetical spectra by filters. It uses the supplied [parallel exact Maxwell benchmark](https://github.com/wilcompute/W33-Theory/blob/6a4c9e9bfb76ce5c78dc83585f728e18b887e358/analysis/toe_20261204_exact_maxwell.py), not the different large L6 simulation Hamiltonian; no L6 ensemble, Euclidean-filtered starting state, or previously fitted speed is used or inferred. These are finite spectra of discrete levels and a successful pulse here is not evidence for a thermodynamic pole.

## Physical drives and exact spectral check

The continuous-time Hamiltonian is H=(U/2)sum E² - J sum(P+P†) with U=1/3 and J=1, each normalized quantum-link step carrying the usual spin ladder factor. Enumerate the whole neutral integer Gauss sector using an incidence spanning tree (plus exact zero total electric winding in periodic 2D L2). The three systems are 2D periodic spin 1 (19 states), spin 2 (85), and the open three-dimensional spin-2 cube (767). The electric source E_f uses a lowest nonzero positive face-curl Laplacian vector, q=sqrt(eigenvalue)=2, not the periodic L6 wavevector. The bare magnetic/current source is exactly B=i[H,E_f] on these sectors. A flux-weighted gauge-invariant plaquette derivative gives B2; remove its projection onto B|0> to form the independent dressed magnetic probe G. At spin 1 it is a strict null for this construction, not an additional photon probe. At spin 2 it is nonzero.

Drive the full Schrödinger equation with H(t)=H+lambda f(t) cos(omega t) O, O=E_f or G. The positive real envelope has average one over T; it is a rectangle or the convolution of six equal-duration normalized boxes, scaled to total duration T. Integrate with complex DOP853 in the original physical electric basis, not by propagating a fitted spectral density. Derive the independent first-order benchmark directly at each eigenenergy omega_j: it weights the exact |<j|O|0>|² by |F(omega_j−omega)+F(omega_j+omega)|² with 
```
F(d) = exp(i d T/2) sinc(d T/(2m))^m;
m=1 or 6.
```
The second term is the counter-rotating component of the actual real drive. Put W=sum_j>0 |<j|O|0>|², area a=lambda T sqrt(W), record normalized yield 4 P_exc/a². This is not a probability and may slightly exceed one because of the real drive's two components. A tight-tolerance re-evolution and half-area run check integration and the approach to first order. No Hilbert-space truncation beyond the supplied physical spin cap is made.

## Results at qT=128, area .06

| System and carrier | Rectangle yield | Six-box yield |
|---|---:|---:|
| Open 3D spin-2, E_f / electric resonance | 1.004890 | not run |
| Same E_f, carrier detuned by +.28 | .00235397 | not run |
| Open 3D spin-2, G / electric resonance | .00329520 | .00313129 |
| Open 3D spin-2, G / own strongest line | .4720499 | .4718530 |
| Periodic 2D spin-2, G / electric resonance | .00043079 | .00040072 |
| Periodic 2D spin-2, G / own strongest line | .4448220 | .4602531 |

The 3D electric resonance is 1.97395596. Its exact electric fraction is .99750291, while only .00313127 of the independent dressed magnetic probe's weight is at that frequency; the strongest dressed line is 4.39282384. A drive of B would inherit the same electric transition algebraically and cannot establish an independent magnetic pole. In the dressed high-energy region the six-box window only helps if it suppresses detuned levels without widening the main lobe across a neighbor; the two-dimensional extra yield demonstrates that tradeoff.

## A dark-probe crosscheck

Design a Hermitian probe G_dark=G−b B, calibrating b from the projection onto the entire electric-resonance eigenspace, not an individual choice of basis in a degeneracy. The real b uses the magnetic/current quadrature because its matrix elements have the matching imaginary phase. The remaining line norm is below 4e−31 of the total in both spin-2 runs; that is an algebraic cancellation up to eigensolver precision, not a physical absence of other transitions. At the 3D electric carrier, the qT=128 rectangle gives a residual 1.403e−4 normalized yield, but six boxes reduce that to about 1.284e−8 in the actual driven evolution. The independent first-order yield for six boxes is only 3.62e−16. Halving area twice reduces normalized yield by 4.00015 and 4.00006, consistent with a quadratic-in-area excitation amplitude giving a fourth-power transition probability. Thus the residual is a higher-order drive response at these strengths, not linear pulse leakage. At G's own carrier the dark probe still gives .4778. This validates the practical distinction between finite-duration leakage, weak higher-order drive, and missing one-quantum residue. It does not imply that the low-energy mode is absent from every magnetic operator.

To translate to the L6 pole/continuum question, use the same model and source calibration as its Euclidean samples, scale duration and volume together, and retain an independently calibrated magnetic channel. The old three hypothetical curves only demonstrate a design separation; this run executes that design on exact controls with known finite levels, not on the unknown L6 spectrum.

Replay, from this directory:
```sh
OPENBLAS_NUM_THREADS=1 python realtime_pulse.py ../../../toe_20261204_exact_maxwell.py
```
The archived run output is in `pulse.txt`. The source dependency is the unchanged file from the pinned link above.
