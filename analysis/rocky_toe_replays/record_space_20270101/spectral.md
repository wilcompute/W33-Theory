# Tests using the exchange operator as the spectral probe

## Precise input and output

For the matching probabilities p_i in [the four-label walk](README.md), define the single-step unitary U as scattering by the quaternion reflection followed by a contrast shift. In a constant region put H=(U*−U)/(2 i h) and L=H^2. The scale h converts counter increments to a continuum comparison unit. Cayley-Hamilton and unitarity give

    L(k) = sum_i p_i sin^2(k_i)/h^2 times I.

This identity is exact at every wave number. It retains both eigenphase sectors and the extra high-frequency valleys. No single-species claim is intended. The normalized diagonal heat trace in the infinite constant lattice is a product of exp(−z_i) I_0(z_i) with z_i=t p_i/(2 h^2). The large t/h^2 behavior is (pi t/h^2)^(-3/2) divided by sqrt(p1 p2 p3). Lattice multiplicities affect the common constant. The exponent gives spatial spectral dimension three. The density relative to another homogeneous region is the ratio of the corresponding inverse square roots. direct.py evaluates this separately from the pulse test. Independent heat time is a spectral parameter, not another physical clock.

The cone fixes only a conformal class. We use common tick duration and unit lapse to compare volumes and time delays. The spectral density then agrees with the spatial volume of diag(1/p_i). Uniform classical equilibrium on counter addresses generally does not. At modulation .6 the volume ratio between extreme cells is approximately 1.216 while the dephased step remains doubly stochastic. Identifying raw available labels with physical volume would be incorrect. Low-frequency mode density is an alternative observable under this calibration.

## A memory rotor and an actual pulse

Take an internal cyclic counter incremented by the first balanced contrast. Set p1=(1+a cos(phase))/3 and p2=p3=(1-p1)/2. This is a chosen feedback rule. The rotor adds no geometrical neighbours beyond the count update. A slowly varying rotor gives a local cone in each large patch. With a=.6, integrating 1/sqrt(p1) over the half circuit from phase pi/2 to 3 pi/2 predicts 4661 ticks at 4096 states versus 3547 in the uniform control. pulse.py evolves the exact four amplitudes by scattering and shifting. At the predicted tick the circular centroid misses the target by .00210 of a full circuit, decreasing from .01769 at 512 states. A control with zero transmission at one label suppresses direct passage. On a periodic counter a reversed wave can also reach the far side the long way.

## Curvature response from the same unitary

Use a smooth modulation n(x)=n0 cos(e cos(q.x))+u sin(e cos(q.x)) where n0=(1,1,1)/sqrt(3), u is a perpendicular unit vector, and p_i=n_i^2. Here e denotes perturbation amplitude. At the constant background H(k)^2 is scalar. Let H1 and H2 be coefficients of e and e^2. Then L1={H,H1} and L2=H1^2+{H,H2}. The order-two coefficient of the heat trace is

    −t Tr exp(−t L) L2
    + (t^2/2) integral_0^1 Tr exp(−t(1−s)L) L1 exp(−tsL) L1 ds.

heat.py evaluates the divided difference on the Fourier shifts by q. The control is a spatially constant perturbation averaged over the drive phase. Its subtraction cancels the purely local H2 term. The finest grid omits high-energy modes when both ends are past a heat exponent of 42, using a conservative one-index margin for the tested momenta. direct.py independently diagonalizes small position-space matrices along the modulated direction with both transverse Fourier coordinates. All three differences agree to better than 3e-8 after division by heat time.

For comparison, the static spatial metric in tick units has log scale perturbations b_i=−sqrt(3) u_i. Its integrated scalar curvature divided by background volume at quadratic order is

    sum_i q_i^2 [(sum b−b_i)^2 − (sum b_j^2−b_i^2)] / 6.

This follows by expanding the integral of sqrt(g) R on a periodic diagonal metric. The spatial spin-Dirac square has heat coefficient −R/12 per component from the Lichnerowicz formula and the universal scalar curvature term. Background references include [Vassilevich](https://arxiv.org/abs/hep-th/0306138) and [the spectral action analysis](https://doi.org/10.1140/epjc/s10052-020-7805-1). These supply the benchmark. No curvature term was inserted into U.

| u proportional to | q | predicted | exchange extrapolation |
|---|---|---:|---:|
| (−2,1,1) | (1,0,0) | −.01388889 | −.01388949 |
| (0,1,−1) | (1,0,0) | .04166667 | .04166330 |
| (0,1,−1) | (0,1,0) | 0 | −.00000129 |
| (−2,1,1) | (1,1,0) | .01388889 | .01390158 |

The last column is twice the t=.1 result minus the t=.2 result at 2048 sites per direction, including valley normalization. It is a numerical consistency check on four static profiles. It does not establish convergence for general fields, gravitational dynamics, a coupling constant or the time-dependent term. The one-tick curvature test and eight-tick shape construction are different circuits.

## Counterexample to inference from classical labels alone

In phase_control.py conjugate each local C by exp(i e cos(x) D_j), where D_j is the diagonal contrast generator. The shift is held fixed. This is a different evolution from a basis change of the entire circuit. Every transition probability and the frozen cone are identical. The first derivative of the reflection acquires i[D_j,C]. Both Fourier sidebands are integrated explicitly. The omitted local second derivative cancels against the frozen reference, so only the subtracted response is used. At t=.1 the base test gives −.013935, the longitudinal phase gives +.980528 and the transverse phase gives −.012096. Two-time extrapolation gives approximately −1/72, 1−1/72 and −1/72 respectively. A longitudinal gradient acts like a scalar frequency shift in this probe. Additional phase data are needed before calling a measured heat coefficient pure curvature. This is a direct falsifier of unconditional reconstruction from transition probabilities.
