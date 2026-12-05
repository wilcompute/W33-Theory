# Fixed-detuning magnetic residue and bandwidth from Gaussian domination

This extends the [dressed Maxwell/plaquette-spin control](https://github.com/wilcompute/W33-Theory/blob/204d535d4ed43708d1215ae1f962368ea322f5f0/analysis/rocky_toe_replays/pascal_surfaces_and_fluctuating_modes/defects/README.md) and its [order-detuning-squared width test](https://github.com/wilcompute/W33-Theory/blob/20a60882a80f5c1a63e752d07543846073f9f4e3/analysis/rocky_toe_replays/rank_four_pascal_and_coherent_probes/spectrum/README.md). This result is nonperturbative in **nonnegative** detuning h. It does not infer a sharp pole at fixed h.

Work on a finite periodic lattice in transverse coordinates with harmonic zero modes removed. In the dressed frame the Hamiltonian is
\[
H=H_{\rm free}+\frac{\Delta}{2}\sum_p(1-Z_p)
    -h\sum_p e^{-igB_pY_p}Z_pe^{igB_pY_p},\quad
H_{\rm free}=(E^2+B^2)/2,\quad \Delta>0,\quad h\ge0.
\]
Let q be a real unit transverse Fourier coordinate, of free frequency omega, and B(q)=omega q its magnetic amplitude. Let rho_q be its positive-excitation spectral measure at zero temperature. Denote its moments by m_j. The previous kinetic and force Hessian identities give m_1=1/2 and 2m_3≤omega²(1+4hg²).

## Gaussian domination, including time-dependent sources

Choose the Y basis at every plaquette and rephase so Z flips the two basis labels with positive amplitude. Expand the thermal trace around the free oscillator in imaginary time with the spin flip operators. A gap flip contributes Delta/2. A detuning flip contributes h times a coordinate multiplication by exp(±2igB_p), for the sign determined by the spin before its flip. The constant in the gap drops out of ratios. Every term has a nonnegative scalar coefficient, and the trace sums only spin paths that close. Integrating the oscillator gives a free periodic Gaussian expectation of a phase exp(iQ), where Q is a real linear combination of sampled magnetic coordinates. The integral is exp(−Var(Q)/2)≥0, with no sign cancellation. A real linear imaginary-time source J in the same Gaussian coordinates changes this factor to
\[
 e^{\langle J,C_{\beta,0}J\rangle/2}e^{-\operatorname{Var}(Q)/2}
 e^{i\operatorname{Cov}(J\cdot A,Q)}.
\]
Here \(C_{\beta,0}\) is the free periodic thermal covariance. The triangle inequality proves
\[
Z_\beta[J]/Z_\beta[0]\le \exp(\langle J,C_{\beta,0}J\rangle/2).
\]
Equivalently use a time-ordered source and a Trotter Gaussian trace; real sources of finite norm are integrable by the Gaussian moment bound, and the spin Dyson series converges by boundedness on every finite box. The termwise argument is for h≥0, not negative h. The first derivative at J=0 vanishes and the quadratic inequality bounds all Euclidean connected two-point functions as quadratic forms.

For clarity, the finite-volume ground is unique: Fourier-transform the real oscillator coordinates to momentum space while keeping the spin Y basis. Each detuning phase becomes a real translation, the delta flips connect all spin states, and the free oscillator heat kernel is strictly positive. The resulting positivity-improving semigroup and compact resolvent give a unique ground. Thus taking beta→infinity and Fourier transforming the imaginary-time covariance gives, for real nu,
\[
 2\int_0^\infty\frac{E}{E^2+\nu^2}\,d\rho_q(E)
 \le\frac{1}{\omega^2+\nu^2}.
\]
In particular \(2m_{-1}\le1/\omega^2\). This is a bound on the exact interacting covariance, not a Gaussian ansatz for the interacting ground.

## Two-sided low-frequency band and magnetic weight

Define the probability measure \(d\mu=2E\,d\rho_q(E)\), put x=E/omega, and set delta=4hg². The previous upper moment and the new inverse moment imply
\[
\mathbb E_\mu x^2\le1+\delta,\qquad
\mathbb E_\mu x^{-2}\le1,\qquad
\mathbb E_\mu(x-1/x)^2\le\delta.
\]
For confidence 1−eta (0<eta<1), set \(a=\sqrt{\delta/\eta}\) and \(x_\pm=(\sqrt{4+a^2}\pm a)/2\). Markov's inequality confines at least 1−eta of the energy-weighted measure to \([\omega x_-,\omega x_+]\). This interval has a positive lower speed and width exactly \(a\omega\). For h=0 interpret the window as the free line. For its non-energy-weighted magnetic spectral residue, and for the total, respectively,
\[
 \rho_B([\omega x_-,\omega x_+])\ge \frac{1-\eta}{2x_+}\omega,\qquad
 \rho_B((0,\infty))\le\frac{\omega}{2}.
\]
The first follows from 1/x≥1/x_+ in the band; the second follows by Cauchy–Schwarz and the bound on \(\mathbb E_\mu x^{-2}\). Therefore a finite fraction of the natural magnetic weight scale omega is guaranteed, uniformly as the minimum spatial momentum tends to zero. In particular the response cannot put most of its oscillator strength at anomalously slow frequencies. At fixed h the absolute band shrinks with omega, but the relative width bound does not vanish. For example any continuous scaled probability law on \([1,\sqrt{1+\delta}]\) satisfies all the Euclidean covariance inequalities and the upper second moment; hence these constraints alone cannot force a delta-function line. Uniform control of interactions inside the band remains necessary.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python verify_fixed_detuning.py` with NumPy/SciPy. It diagonalizes nine one-mode/one-spin cutoffs in the same Y basis and checks the four Euclidean ratios, moment bounds, and the unweighted magnetic residue inequality. This is a sign and normalization check; the Gaussian argument, not the cutoff, establishes the lattice inequality. The statement neither addresses negative detuning nor asserts a sharp interacting photon in the thermodynamic limit.
