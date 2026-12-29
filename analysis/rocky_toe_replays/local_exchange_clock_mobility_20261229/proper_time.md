# Proper time as a local quantum readout: exact 1+1 identity and a finite-range higher-dimensional obstruction

Intake 12e68c4a (Life v0.7). Earlier repo native_state_update_laws and native regulator used Dirac walks; this is a separate **clock rate** test. Targeted search for proper time/Dirac automaton eikonal did not identify a duplicate. Dirac QCA prior art: https://arxiv.org/abs/1212.2839 and https://arxiv.org/abs/1306.1934 ; possible nonlinear boosts at finite step https://arxiv.org/abs/1310.6760 ; quantum time dilation for moving clocks https://arxiv.org/abs/1809.01517 . No general novelty claim for the Dirac walk.

## 1. Operational local clock at finite tick

Let W(k)=d(k)I−i n(k)·σ be a two-component SU(2) walk, real d,n, d²+|n|²=1. Define the four-component finite-range Dirac block
U_μ(k)=cos μ d I−i[cos μ τ_z⊗n·σ+sin μ β], β=τ_x⊗I.
The Clifford anticommutators imply exact unitary U and eigenphases ±Ω, cos Ω=cos μ d. On the positive Ω eigenspace P, PβP=(sin μ/sin Ω)P. This is independent of its twofold internal degeneracy. Define r=sin μ/sin Ω, v=−cos μ ∇d/sin Ω. r is the derivative of the eigenphase when a site-local kick exp(−iεβ) is inserted after each update, at ε=0; in contrast ∂_μΩ=d r because varying the original μ also changes hopping. Local phase calibration, not a definition by group velocity.

A controlled local kick on a quantum probe therefore gives an operational time readout. In N steps the exact linear response of the echo for a positive-band state is −i N r. Finite ε backaction and phase calibration are separate issues. In 1D choose d=cos k. Then
    |v|²+r²=1.
Thus exact special-relativistic clock dilation arises in this limited one-dimensional walk *at finite tick*, not merely at leading continuum order. It does not establish the full Lorentz transformation law. Individual band momentum values matter: a coherent equal superposition of +k and −k has zero center drift but local clock response r<1. A 64-tick actual unitary echo at k=.8, μ=.3, ε=10^−6 gave r=.395971169886 vs predicted .395970798950, visibility .9999999999998093, individual speeds ±.9182631030. It would be wrong to insert the packet's zero mean velocity into the classical time-dilation formula. The clock is an operationally measurable weak response, not an external scalar count assigned to every quantum state.

## 2. In three dimensions the same comparator exposes an exact mismatch

Take the symmetric finite-range split Weyl rule W=R_x(kx/2)R_y(ky/2)R_z(kz)R_y(ky/2)R_x(kx/2), R_i(a)=exp(−iaσ_i). Quaternion:
d=cx cy cz,
n=(sx cy cz, sy cz, sz).
Despite half shifts in this factorization the final W is a trigonometric polynomial in integer k periods; can use staggered half steps physically or the final finite-range symbol.

The clock and *group velocities* obey
    1−r²−|v|² = (cos²μ/sin²Ω) E(k),
    E(k)=1−d²−|∇d|².
For this W let p_i=sin²k_i. E exactly equals probability of at least two successes among three independent Bernoulli(p_i): sum over i<j p_i p_j(1−p_l)+p_1 p_2 p_3. It is zero on axes and positive in ordinary off-axis directions. Its leading term is sum_{i<j} k_i² k_j². The internal Clifford expectation vector has squared norm 1−r², but it is not the physical group velocity; its y,z directions differ by cos factors. Neither a vertical-only nor axis-only speed test can detect the mismatch.

### No exact all-direction equality within this analytic periodic block class

If μ is a fixed nonzero nonmaximal rest angle, equality at every k in an open low-energy region forces |∇d|²=1−d² there. Assume d analytic, d(0)=1, Hessian −I (unit isotropic cone). The only local analytic solution is d0=cos sqrt(k·k): if their Taylor expansions first differ in a homogeneous polynomial P_l (l≥3), the difference of eikonal identities has first coefficient −2 k·∇P_l+2P_l=−2(l−1)P_l; contradiction. Radial cos extends analytically everywhere. In d≥2 it cannot be periodic: let b be a nonzero period, choose small q orthogonal to b; periodicity demands d0(b+q)=d0(q) even though at b the tangential Hessian vanishes whereas at zero it is −I. The same argument with a fixed positive metric is obtained by a linear coordinate transformation. This excludes exact finite-spacing rate/velocity Einstein identity for analytic periodic d in this specific block and local β clock, not all discrete models or emergent Lorentz symmetry. In dimension one the cosine is periodic and the identity is possible.

### Classical positive path weights cannot even match the quartic target

If d(k)=E cos(k·P) for a positive mixture of finite displacements with isotropic second moment E PP^T=c²I, exact quartic relativistic d=cos(c|k|) requires E(P·u)^4=c⁴ for every unit u. Jensen forces (P·u)^2=c² almost surely in every direction, impossible for c>0 in d≥2. More quantitatively the spherical averaged fourth moment is 3E|P|^4/[d(d+2)]≥3d c⁴/(d+2); d=3 is at least 9/5 of the required coefficient. Coherent amplitudes are not positive probability mixtures, so quantum cancellation can improve accuracy.

## 3. Integer composite cancellation, without assuming fractional lattice shifts

For the symmetric Weyl rule W2(k), log W2=−i σ·k + O(k³) odd in k. Use the palindromic integer coefficient sequence
(1,1,1,1,−2,1,1,1,1).
Its sum=6, cube sum=0. Symmetry removes even order errors; to third order all leading logs commute, so after rescaling q=6k the composite W4(k)=W2(k)^4 W2(−2k) W2(k)^4 has log W4=−i σ·q + O(q^5). W4 remains exactly unitary and finite-range. Its scalar d4(q) differs from cos|q| only at order q^6; therefore its eikonal defect is sixth rather than fourth order. It does NOT vanish identically; indeed it can change sign.

Replay direction (1,2,3)/sqrt14:
| |q| | simple | improved |
|---|---|---|
| 0.4 | .0060163522 | −.00000144103 |
| 0.2 | .0003938722 | −2.38628e−8 |
| 0.1 | .00002490372 | −3.78268e−10 |
| 0.05 | .00000156099 | −5.93167e−12 |

Observed absolute error exponents 3.97199, 5.96499. 300 random momenta compared exact projected clock, local quasi-energy finite difference and Bernoulli identity; max scalar residual 3.89e−16, axes clock residual 3.92e−15. The E improvement coefficient is not a fitted number. If implementing an integer longer step by its constituent elementary translations, the absolute coefficient budget is 10 for net advance 6: improved dispersion comes at 0.6 of the simple rule's leading speed per scaled transport-step budget. This is a precise cost comparator, not a physical maximum speed (other local gate timings/parallelism can differ). The palindrome and μ are supplied, not autonomous. An exact relativistic clock at finite three-dimensional spacing still fails; a controlled continuum clock is plausible and a stringent condition for the TOE.

Replay: python proper_time.py (NumPy/SciPy). Logs in proper_time.txt. No hardware verification or universal physical clock claimed.

### Optimal clock/transport tradeoff for bounded integer compensations

For any signed integer palindrome with net positive coefficient and sum of cubes zero, put P=sum positive coefficients and N=sum magnitudes of negative coefficients. With |c_j|≤m, positive cubes sum at least P, negative cubes sum at most m²N. Thus P≤m²N and normalized advance per absolute transport budget satisfies
    (P−N)/(P+N) ≤ (m²−1)/(m²+1).
This is sharp: take m³ positive unit steps and one negative step of size m, mirrored symmetrically for even m; for odd m duplicate the multisets and use two adjacent negative steps at the center. All palindromes tested m=2..5 reach equality and have sixth-order defect consistent with the cubic cancellation. The absolute budget grows at least cubically for this equality construction, trading finer Lorentz-like behavior against more elementary updates. It does not prove optimality across arbitrary matrix-valued cellular automata.
