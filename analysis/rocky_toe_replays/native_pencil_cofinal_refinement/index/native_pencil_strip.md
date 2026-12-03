# Native index: analytic integration error in two dimensions

The Laurent-pencil reduction in the preceding note permits a quantitative integration bound on a modest two-dimensional grid. In this supplement $D(x,y,z)$ is in the distributed-twist gauge (each x/y link carries its toron phase divided by 4), and $\tilde p,\tilde b$ are the original Schur z-hop matrices restricted to their nonzero columns by the row selector $J$. For $M=I+(z-1)A+(z^{-1}-1)B$ and $E=\partial_z L=\operatorname{diag}(A,I)$, block solution yields

$$
L(z)^{-1}E =
\begin{pmatrix}0&0\\0&z^{-1}I\end{pmatrix}
+\begin{pmatrix} I \\ z^{-1} I\end{pmatrix}
J D(x,y,z)^{-1}
\begin{pmatrix}\tilde p & -z^{-1}\tilde b\end{pmatrix}.
$$

Indeed $M^{-1}[A,B]=JD(z)^{-1}[\tilde p,\tilde b]$. The contour integral of $L^{-1}E$ around the unit circle is the right idempotent $P$ from the previous note, since $L^{-1}E=(I+(z-1)G)^{-1}G$ and the residues are the spectral projector. Thus $P(x,y)$ and its derivatives have clean holomorphic bounds without bounding the nonnormal eigenvector condition number. In numerical evaluation we use Schur plus five triangular Sylvester solves for the block diagonalization and the two derivatives; the z integral is not discretized.

Every x, y or z hop on the retained seam vertices sits on disjoint source and destination endpoints across the three families (verified from the native graph). The norm bound on each 2×2 spin hop is $V=2+40=42$, from $r=2$ and the exact harmonic row $J_e=80e_\mu$; those rows follow from the harmonic-period identity, verified directly in exact rational arithmetic from the recorded harmonic basis. In particular $\|[\tilde p,-z^{-1}\tilde b]\|\le V$ on the unit z circle. The real toron Schur gap $g_0$ is enclosed by midpoint SVD minus the maximum coordinate drift $\max(Vh_x/4,Vh_y/4,Vh_z)$ on each dyadic box, with half-widths $h$. Because the three families occupy disjoint sites, an x/y complex excursion with $|\Im x|,|\Im y|\le\delta$ changes $D$ in norm by at most $V(e^{\delta/4}-1)$. Thus $g=g_0-V(e^{\delta/4}-1)>0$ suffices for the estimates

$$
\|P\|\le 1+\sqrt2V/g,\qquad
\|\partial_xP\|,\|\partial_yP\|\le \frac{\sqrt2 V^2 e^{\delta/4}}{4g^2}.
$$

For the periodic normalized density $F=(2\pi/i)\operatorname{Tr}P[P_x,P_y]$ this gives the complex-strip majorant $M_F=4\pi r (1+\sqrt2 V/g)(\sqrt2V^2 e^{\delta/4}/(4g^2))^2$, rank $r=64+q$. The trace Chern form in distributed gauge differs from the periodic seam gauge by an exact form: the distribution gauge is diagonal with constant logarithmic derivatives, and across each \(2\pi\) seam the conjugation is constant, so the primitive from the gauge change is globally periodic.

In the distributed gauge, the magnetic shift operators in x and y obey $T_x T_y=e^{2\pi i q/16}T_yT_x$, conjugating the other x/y toron by the corresponding hop phase. Each shift operator depends on its own toron only by an overall scalar, hence the conjugations are toron-independent. The density therefore has period $2\pi/d$ in both x and y, with $d=4/\gcd(4,q)$. An actual $n\times n$ grid over the small torus is an effective $(dn)\times(dn)$ grid on the full torus. This is an exact pointwise property of the curvature density, not subtraction of two large fluxes.

Cauchy Fourier coefficient bounds give total trapezoid alias error at any offsets at most $4M_F\rho/(1-\rho)^2$, $\rho=e^{-dn\delta}$, since sampled nonzero modes have indices divisible by $dn$ in each direction. This controls the continuous integration error analytically, rather than comparing shifted meshes. The SVD, phases, and Schur/Sylvester linear algebra are still evaluated in double precision. The results are not a directed-roundoff certificate; in particular the positive Schur-margin numbers and quadrature values use ordinary floating-point arithmetic. The integrability and alias bounds apply in exact arithmetic given those gap inputs. No certificate here establishes a homotopy over arbitrary gauge fields.


## Results

Each row has numerical mean of −1 to within $10^{-12}$. The displayed gap floors are rounded down from the dyadic cover results.

| Charge | Gap floor | Gap probes | Actual grid | Effective grid | Analytic alias ceiling |
|---:|---:|---:|---:|---:|---:|
| 1 | 14.35326066 | 4095 | 7² | 28² | .001070 |
| −4 | 8.00055471 | 6889 | 46² | 46² | .038238 |
| 2 | 11.21263528 | 2527 | 16² | 32² | .034810 |
| −3 | 10.02033303 | 2303 | 9² | 36² | .036556 |
| 6 | 3.606145118 | 7119 | 53² | 106² | .217886 |

All alias ceilings are less than one half. In particular, with the stated numerical input, analytic truncation cannot move any native strong index into a different integer branch. The hardest charge used 2,809 two-dimensional evaluations rather than a three-dimensional sampling run. The outstanding precision issue is the floating-point input, not the continuum-to-grid integration error.

Reproduce with BLAS threads set to 1 and the native definition in PYTHONPATH (see the preceding note). Arguments are the charge, target effective grid size (rounded up to a multiple of $d$), and real gap floor; add a fourth argument to recertify the gap from that target floor. `python native_pencil_strip.py 6 106 3.1 cover` repeats both pieces for the hardest charge.
