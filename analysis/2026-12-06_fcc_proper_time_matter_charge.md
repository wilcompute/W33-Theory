# FCC matter energy from phase, lapse, and transport

The preceding five-probe calculation calibrated the gravitational response to supplied stresses. This calculation uses a propagating FCC scalar and directly compares its phase energy with its response to a homogeneous lapse. It also constructs its one-particle energy current and compares the forward current with independently assigned translation momentum. The tests use the existing order-three FCC common cone. [Gravitational calibration](2026-12-06_fcc_gravity_probe_normalization.md) · [Shared free cone](2026-11-30_fcc_shared_graviton_cone.md)

## The clock gives a separate condition on the metric vertex

Write \(u\) for the squared FCC time step and \(s(\mathbf p)\) for the nonnegative dimensionless spatial transfer symbol. The phase of one free step is \(\theta=2\arcsin(\sqrt{s}/2)\), on the branch with \(0<\theta<\pi\). Relative to the vacuum, a mode has inertial energy \(\hbar\theta/\Delta t\), where \(\Delta t\) is the assigned time per step at unit lapse. A homogeneous lapse \(N\) that changes elapsed proper time at fixed spatial geometry must give \(\theta_N=N\theta\) locally about \(N=1\) if it evolves by the same Hamiltonian. Its forward gravitational energy response is then \(\hbar\,\partial_N\theta_N/\Delta t\).

The bare proper-time insertion in the centered difference action gives \(K_N(w)=4\sin^2(w/2)/N-Ns\). The positive-frequency root satisfies \(\theta_N^{\rm bare}=2\arcsin(N\sqrt{s}/2)\) on the stable branch. Thus the dispersion matches at \(N=1\), while the energy response obeys

\[
\left.\frac{\partial_N\theta_N^{\rm bare}}{\theta}\right|_{N=1}
=\frac{2\tan(\theta/2)}{\theta}=1+\frac{\theta^2}{12}+O(\theta^4).
\]

This is a mismatch within a single matter species, with the clock held fixed. The normalized one-particle packet comparisons sum the mode phases and their lapse derivatives independently. They give ratios \(1.0004315,\ 1.0050598,\ 1.0061071\) for the chosen three packets; the bare maximum on the \(21^3\) character grid is \(0.79373\%\). These numbers concern a homogeneous response. They are not a measured violation of the equivalence principle in physical matter. [Lattice stress normalization context](https://arxiv.org/abs/1503.07042)

## Exact homogeneous repair and quantitative locality

Keeping the unit-lapse action unchanged, replace \(N^2s\) in \(NK_N\) by \(4\sin^2(N\theta/2)\). The required lapse vertex on shell is the bare one multiplied by

\[
F(s)=\frac{\theta\sin\theta}{s}
=\frac{\arcsin x}{x}\sqrt{1-x^2},\qquad x=\frac{\sqrt{s}}2.
\]

At the classical transfer level the centered finite-difference oscillator is a symmetric kick–drift–kick map \(M(N)\). Its unit-lapse map \(M_1\) is left unchanged. The corrected proper-time map is \(\cos(N\theta)I+\sin(N\theta)(M_1-\cos\theta I)/\sin\theta\). Its generator is a positive oscillator Hamiltonian matrix \(C(s)\operatorname{diag}(s(1-s/4),1)\) paired with the canonical symplectic matrix, where \(C(s)=\theta/\sin\theta=F(s)/(1-s/4)\). It composes at unequal lapses to roundoff in the replay. The bare maps at lapses \(0.27,0.81\) have a composition defect as large as \(0.0111\) in the chosen canonical units and need not commute. This test uses actual two-by-two transfer matrices as well as the phase of a single step. [Perfect reparametrized oscillator](https://arxiv.org/abs/1101.4775)

For a local approximation use the first \(m+1\) terms of \(F\). The equation \(2sF'(s)=1-F/(1-s/4)\) gives \(c_0=1,\ c_1=-1/12\) and \(c_n=c_{n-1}(n-1)/(2(2n+1))\) for \(n\ge2\). The bound on the relative homogeneous lapse error is \(|c_{m+1}|s_*^{m+1}/[(1-s_*/4)F(s_*)]\) when \(s\le s_*=3\pi^2/128\). Three correction terms after the constant give a uniform bound \(6.16\times10^{-7}\) and a measured maximum \(1.57\times10^{-8}\) across the grid. The generator factor \(C(s)=(\arcsin x)/(x\sqrt{1-x^2})\) has nonnegative series coefficients. For the order-three FCC symbol each \(n\)-th power reaches at most \(3n\) bond hops. The matrix element of \(C(S)\) at separation \(d\) is therefore bounded by \(C(1)s_*^{\lceil d/3\rceil}\). The exact construction is exponentially local at this stable regulator. A finite-stencil truncation of the vertex still requires a check of its nonuniform lapse algebra.

### Why a finite stencil cannot give the exact energy response

There is a necessary-condition proof that also allows temporal couplings and finitely many auxiliary fields. Restrict the spatial character to a line on which the propagating phase is nonconstant and its pole is simple on an open arc. For a translation-invariant quadratic action of finite spatial and temporal range on a fixed coordinate lattice, the pole condition is a Laurent polynomial in spatial character \(z\) and temporal character \(w\), after a rational quotient or elimination if necessary. At unit lapse it defines an algebraic curve. The derivative \(\partial_N w\) is meromorphic there by implicit differentiation, as is \((\partial_N w)/(iw)\). Exact forward energy matching would identify that meromorphic function with \(-i\log w\) on the open arc. On the compact normalization of the curve, nonconstant meromorphic \(w\) has a zero or pole. The differential \(dw/w\) has a nonzero residue there, whereas the differential of a meromorphic function has zero residue. This contradicts the proposed equality. The proof assumes a finite Laurent representation and a nonconstant simple propagating branch on a fixed lattice. Continuous-time evolution, infinite range with decay, and finite-order infrared matching remain available.

## Exact energy conservation is a separate test from symmetric inertial stress

In the one-particle sector of the positive phase branch write \(E(\mathbf p)=\theta(\mathbf p)/\sqrt u\) in dimensionless clock units. Fourier components of a Hermitian energy density can be supplied by the anticommutator of the one-particle Hamiltonian and the translation of momentum by \(\mathbf q\), divided by two. The adjoint component carries momentum \(-\mathbf q\). The matrix element is \(\rho=(E(\mathbf p+\mathbf q)+E(\mathbf p))/2\). The centered lattice continuity relation holds if

\[
J_i=\rho\frac{q_i}{2\sin(q_i/2)}
\int_0^1\!dt\,\partial_{p_i}E(\mathbf p+t\mathbf q).
\]

The exact identity \(2\sum_i\sin(q_i/2)J_i=(E(\mathbf p+\mathbf q)-E(\mathbf p))\rho\) follows from the fundamental theorem of calculus. The tested momentum transfers give residuals below \(4\times10^{-16}\). At zero transfer the Cartesian current is \(E\nabla_{\mathbf p_{\rm lab}}E\), with \(\mathbf p_{\rm lab}\) defined by the FCC frame. A symmetric stress tensor carrying the canonical translation momentum in the same frame would additionally require \(E\nabla_{\mathbf p_{\rm lab}}E=\mathbf p_{\rm lab}\), hence \(E^2=|\mathbf p_{\rm lab}|^2+\mathrm{const}\) on the open connected momentum patch. The improved lattice branch misses the forward condition by \(9.78\times10^{-4}\) at the largest tested scale and \(4.23\times10^{-9}\) at the smallest, with the expected approach to sixth-order relative scaling. The one-particle current is an explicit free construction. It does not provide a local interacting gravitational stress or a second Ward identity for the microscopic exchanges. [Protected-band normalization and Ward vertex](2026-12-01_fcc_smooth_exact_cone.md)

[Replay](toe_20261206_fcc_proper_time_lapse.py) · [Certificate](../data/toe_20261206_fcc_proper_time_lapse.json)
