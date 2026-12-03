# Microscopic contacts, dressed FCC poles, and limits on exact local gravity

This pass extends the [five gravity spectral tests](2026-12-03_five_gravity_spectral_tests.md). Its strongest general result is an obstruction to an **exact** smooth FCC light cone from any finite analytic periodic free transfer, even after adjoining finitely many auxiliary fields. The computations below test five separate mechanisms that could otherwise be mistaken for a derivation of that dynamics.

## 1. Cubic and quartic contacts from the same length action

On each simplex the squared edge lengths determine the constant metric \(g\) by linear reconstruction. The affine scalar gradients contract with \(\sqrt{|\det g|}\,g^{-1}\). For two length variations \(h,j\), set \(E=g^{-1},\,a=Eh,\,b=Ej\). Dividing out the background volume density, the mixed derivative of the metric weight is
\[
 (ab+ba)E-\tfrac12[(\operatorname{tr}a)b+(\operatorname{tr}b)a]E
 +\left[\tfrac14\operatorname{tr}a\,\operatorname{tr}b-\tfrac12\operatorname{tr}(ab)\right]E.
\]
Its first derivative is \(\tfrac12(\operatorname{tr}a)E-aE\). The replay evaluates both on all 24 simplices of a Fourier cell. The cubic agrees with the repo's direct bare vertex, and the polarized mixed contact agrees with an independent finite difference of \(\sqrt{|\det g|}g^{-1}\) to \(2.6\times10^{-10}\). The bare source at the discarded collinear fixture has Ward norm \(0.00761615\) on the **smooth** scalar shell. The two derivatives come from one action. Its flat scalar Hessian is the original affine-simplex symbol, so this action does not select a conserved tensor residue for the subsequently modified dispersion. The quartic cannot repair a cubic Ward defect on a free shell by itself. [Hamber and Williams, scalar matter on simplices](https://arxiv.org/abs/hep-th/9308099)

## 2. A subtracted projected self-energy from the whole FCC pair band

At \(k=(0.98,0.58,0.43)\) the Ward-lift cubic supplies two strictly positive eigenvalues of the scalar-pair right-limit cut. The tensor screen is normalized by the free pole slope and projected away from the displacement directions at the actual pair energy. Use the identical-particle factor and both canonical scalar residues described in the previous spectral tests.

The ellipsoid chart integrates the lowest part of the pair continuum. It is exact on the interval used here. The global FCC bond bound requires any scalar outside its square-bond chart to have phase at least \(\sqrt{u/2}\), above that entire interval. The replay integrates the difference from the threshold density numerically and performs the constant threshold integral as a logarithm. The remaining integral uses increasingly fine Sobol quadrature over the full Brillouin zone.

Define the projected inverse kernel at positive binding \(x\) below the pair edge to be
\[
 D(x)=xI-g^2\int_0^\infty
 \left[(x+\delta)^{-1}-(x_{\rm ref}+\delta)^{-1}\right]d\mu(\delta)
\]
with the bare tensor edge fixed, \(x_{\rm ref}=0.03\) and \(g=0.12\). The subtraction forces the self-energy to vanish at the reference below threshold. The positive matrix measure and the positive-definite edge density make \(D\) strictly increasing for \(0<x<x_{\rm ref}\), from negative definite sufficiently close to the edge to positive definite at the reference. Each eigenvalue crosses once, counted with multiplicity. The numerical bindings are about \(6.24\times10^{-7}\) and \(8.72\times10^{-7}\) in phase units. Refining the far integral from 512 to 1,024 points changes each result by less than 1%. This tests quadrature sensitivity in one sequence. The calculation keeps the positive-frequency two-scalar contribution and a prescribed subtraction and linear inverse kernel. A complete lattice graviton self-energy also requires the remaining signs and channels, seagull terms, and nonlinear Ward renormalization. [Matrix self-energies in Friedrichs–Lee models](https://doi.org/10.1140/epjp/s13360-022-02690-y)

## 3. A noncommuting test of the null corner term

For canonically normalized packet variables \(Q,P\), two different corner factors \(C,D\) enter the exact product commutator as
\[
 \frac{[Q\otimes C,P\otimes D]}{i}
 =\frac{[Q,P]}{2i}\otimes\{C,D\}+\frac{\{Q,P\}}{2i}\otimes[C,D].
\]
This identifies the term unavailable in the previous commuting-area test. In the new entangled two-oscillator comparator take \(C=2I+e^{-q_c^2/2}\) and \(D=e^{ihp_c^2/2}C e^{-ihp_c^2/2}\) with a genuine noncommuting corner evolution. The two terms are evaluated on the same state. A nonzero corner commutator is present, but the normalized shrinking-packet contact tends to its undressed value. More generally, a bounded dressing \(D-C=O(h^\alpha)\) with \(\alpha>0\) can only perturb the leading contact by \(O(h^\alpha)\) on tested families with bounded scaled symmetric packet covariance. The example does not compute the operator ordering or the constraint-induced corner dressing of the null-cone proposal. It gives a specific term and scaling condition that a cancellation must overcome. [Chandrasekaran, null-cone algebra](https://arxiv.org/html/2611.34924v2) · [Mogni, shrinking packets](https://arxiv.org/html/2611.40520v1)

## 4. Geometric Regge kinetic norm through two refinements

Replace the earlier unit squared-edge inertia with a positive metric norm \(\sum_\sigma V_\sigma\,\operatorname{tr}(G_\sigma^{-1}\dot G_\sigma G_\sigma^{-1}\dot G_\sigma)\). Use it as the kinetic term of a real-time quadratic comparator with the Regge Hessian as stiffness. On the geometric lift, each child pulls back the constant parent strain by a linear coordinate change. The trace is invariant and the volumes add. Therefore the lifted parent mass is exactly the old parent mass. Displacement of an interior vertex is orthogonal to constant inherited strain in this metric norm: the displacement vanishes on the parent boundary, so integration of its symmetrized gradient against a constant strain is zero.

The two-stage replay checks the mass pullback to \(7.0\times10^{-12}\) relative and checks orthogonality to numerically resolved displacement modes. The mixed mass with the genuine shape modes is nonzero. Once those modes are integrated out, the kinetic mixing enters at second order in the spectral variable and need not preserve any pole. For example the smallest positive coarse squared pole is \(0.0909003\), whereas at depth two the lowest positive pole is \(0.0215602\), with coarse metric residue trace \(0.0422\). This result uses a prescribed metric norm and the stationary Euclidean action. A full Lorentzian Regge lapse/shift reduction would determine a different physical kinetic operator. The concurrent live-angle refinement solves a separate issue by restoring stationarity of conforming refinements that split curved hinges. [Perfect Regge actions](https://arxiv.org/abs/0907.4323) · [Parallel live-angle action](rocky_toe_replays/spin1_spectra_live_regge_native_winding/regge_live_angle.md)

## 5. The spin-one electric spectral bound extends off RK

The [parallel RK bound](TOE_20261203_GAUGE_DYNAMICS_BRIDGE.md) uses detailed-balance dynamics. The same momentum scaling follows directly from a quantum double commutator, now for **any** real ground state of a spin-one ring Hamiltonian \(H=V(E)-J\sum_p(R_p+R_p^\dagger)\) with diagonal \(V\). Take \(F=V_{\rm lat}^{-1/2}\sum_x e^{iqx}E_y(x)\). Only \(xy\) rings contribute. Each has \([F,R_p]=\Delta_p F R_p\), where \(|\Delta_p F|^2=\hat q^2/V_{\rm lat}\), even at spin saturation where the move simply vanishes. Complex-conjugate momenta have the same spectral first moment in a real state, so the double-commutator sum rule gives
\[
 \langle F^\dagger(H-E_0)F\rangle
 = \frac{J\hat q^2}{2 V_{\rm lat}}
    \sum_{p\parallel xy}\langle R_p+R_p^\dagger\rangle
 \le J\hat q^2.
\]
Consequently the absolute transverse electric weight above \(v\hat q\) is at most \(J\hat q/v\) at every size, away from RK as well. If the equal-time structure factor tends to a nonzero constant, the fraction that can sit on a linear pole tends to zero. A Maxwell scaling \(S_T\propto\hat q\) remains compatible and needs a dynamical test. The finite-size controls use the parallel RK data, while the off-RK guided simulations report too few independent ancestors at the larger sizes to establish a linear pole. [Quantum-ice photon mechanism](https://arxiv.org/abs/cond-mat/0305401)

## Additional result: finite analytic periodic transfers cannot realize the exact FCC cone

The [earlier scalar-cone proof](2026-11-30_fcc_scalar_cone.md) uses one irrational ray for a scalar symbol at the repo's fixed speed. The characteristic-polynomial argument extends it to finite free transfers with auxiliary fields. Comparing two rays also removes dependence on the chosen speed.

Suppose a free transfer has finitely many coordinates per cell, and its matrix entries are analytic periodic functions of momentum. The characteristic polynomial \(P(k,\lambda)\) is monic of finite degree in \(\lambda\). Along an integer ray, an exact cone on an open interval requires \(P(k,e^{ick})=0\) there. Analytic continuation on the real line makes this identity valid for every real \(k\). At a fixed \(k\), periodicity now forces \(e^{ic(k+2\pi n)}\), \(n\in\mathbb Z\), all to be roots of the same polynomial. For irrational \(c\) there are infinitely many distinct roots, a contradiction.

For FCC, the exact-cone slopes on the \(e_1\) and \(e_1+e_2\) rays are \(\sqrt3/16\) and \(1/8\). Their ratio is \(2/\sqrt3\). A common nonzero speed rescaling cannot make both slopes rational. A finite number of analytic auxiliary coordinates cannot remove the obstruction. A rational slope on a single ray can evade it through an exchange of finitely many branches, as the explicit three-coordinate shift in the replay shows. The theorem covers analytic finite-band linear dynamics, including finite-range couplings. It allows approximate low-energy cones, nonanalytic periodic regulators, or a limiting system with an unbounded number of fields. It neither excludes emergent Lorentz invariance nor decides how that limit can be attained.

Replays and certificates are provided for the [simplex contacts](toe_20261203_simplex_scalar_contacts.py), [subtracted tensor self-energy](toe_20261203_fcc_subtracted_self_energy.py), [corner and spin-one bounds](toe_20261203_corner_and_spin1.py), and [Regge metric mass](toe_20261203_regge_metric_mass.py).

The parallel [Pass 12785](PASS12785_ROUND.md) adds an RK first-moment Monte Carlo at several momenta. The single-mode energy is a variational upper bound on the lowest accessible energy. Its apparent nonzero limit above the inferred transition does not supply a nonzero lower bound on the gap. The off-RK spectral-weight bound here and independent lower-energy spectral estimates address different parts of that question.
