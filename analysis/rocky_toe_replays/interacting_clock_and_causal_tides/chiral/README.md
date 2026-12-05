# Explicit finite-range native regulator reduction

This constructs and certifies a local gapped interpolation on the **actual amplitude-zero \(r=2,m=1.5\) native bulk**, not just an auxiliary lattice. Per conserved charge and \(4\times4\) magnetic cell, 4,736 of 5,120 orbitals can be made strictly atomic, with 384 carrying the nontrivial band data. Its range in the three spatial Bloch directions never exceeds that of the starting native kernel; a conservative construction adds temporal reach of 123 cell translations. It works simultaneously for charges \(1,-4,2,-3,6\). The result is a reduction on one side of the common-supercell bridge, not a completed matching of the active native and rectangular symbols.

## Finite path

Write the native Hermitian kernel, in boundary/interior order, as \(H=\begin{pmatrix}E&B\\B^\dagger&C\end{pmatrix}\). The six boundary sites carry all spatial seams. The 74 remaining sites per subcell form the identical interior block \(C(t)=C_{\rm static}(-.5-\cos t)+\sin t\,A\). The time matrix \(A=i\Gamma_5\gamma_t\) is an onsite involution anticommuting with the static kernel. The mixed block \(B\) is independent of torons. The same Gaussian-rational hopping data as the directed native Schur calculation, checked by residual factorizations at seventeen mass values and the norm-one derivative in mass, give a strict interior gap above \(7/4\) on the full mass interval \([-1.5,.5]\). They also give \(\|C(t)\|\le21\), \(\|B\|<30\), and \(\|BC(0)^{-1}\|<8.3\).

At \(t=0\), the previous directed Schur gap is \(>5\) for all five charges; this is the minimum including the [improved +6 certificate](../../forward_link_clock_and_scale/chiral/README.md). The full inverse bound from block elimination is \(1/g_C+(1+\|BC^{-1}\|^2)/g_{\rm Schur}\). It gives a gap \(g_0>.06873122\) at \(t=0\). At \(t=\pi\), the Wilson real part after multiplying by \(\Gamma_5\) is at least \(1/2\). If \(v=1-\cos t\), comparison to the static endpoints and exact anticommutation give
\[
\sigma_{\min}(H(t))^2\ \ge\ v(2-v)+\max(0,g_0-v,1/2-(2-v))^2 .
\]
The minimum is at least \(g_0^2\): near an endpoint the right hand side is affine and increasing away from that endpoint, and in the middle \(v(2-v)\) is concave and bounded below by its endpoint values. Thus the full gap is uniform in all four torons.

Choose the Chebyshev residual polynomial
\[
r_n(x)=\frac{T_n((M^2+g_C^2-2x)/(M^2-g_C^2))}
{T_n((M^2+g_C^2)/(M^2-g_C^2))},\qquad
P(C)=\frac{I-r_n(C^2)}{C}.
\]
The quotient is a polynomial because \(r_n(0)=1\). Its degree in \(C\) is \(2n-1\), with residual at most \(\delta=2((M-g_C)/(M+g_C))^n\). For \(0\le u\le1\) take
\[
H_u=
\begin{pmatrix}
E-(2u-u^2)BP(C)B^\dagger & (1-u)B\\
(1-u)B^\dagger & C
\end{pmatrix}.
\]
Its Schur complement differs from the original \(S=E-BC^{-1}B^\dagger\) by \((2u-u^2)B(C^{-1}-P(C))B^\dagger\). Since \(S^{-1}\) is the compression of \(H^{-1}\), its unperturbed gap is at least \(g_0\). For \(n=62\), the perturbation has norm at most .032665785, the active gap is above .03606543, and the full path gap is above .0001222979. Time range is at most 123. Nothing depends on a single spatial slice.

At \(u=1\) the interior is completely detached. Move its mass to \(+.5\) in the same protected interval while decreasing the time sine to zero. Then contract the static Wilson+Dirac piece, keeping the \(+.5\Gamma_5\) onsite term; the restricted Wilson Laplacian is positive and the Dirac part anti-Hermitian after removing \(\Gamma_5\). Finally scale \(+.5\Gamma_5\) to \(\Gamma_5\). This produces momentum-independent atomic spectators without closing the gap. The active block remains a strictly finite polynomial approximation, not an exact rational Schur block with hidden infinite time range.

An alternate exact triangular congruence path with polynomial off-diagonal block \(-uBP(C)\) gives a quadratic active-block error, but also a residual off-diagonal to remove. The replay bounds it at Chebyshev order 45, time range 179, and gap above .00020837. This is a different range/margin tradeoff, not a necessity bound.

## Reproduce

```sh
PYTHONPATH=../../infrared_observable_crosschecks/roundoff:../../spin1_spectra_live_regge_native_winding OPENBLAS_NUM_THREADS=1 python native_atomize.py
```

The gap estimates are sufficient and not an optimization. The free fixed-toron path does not prove compatible fine-cell gauge coupling or preservation of an interacting measure. It gives a much smaller exact-topology target for the next interpolation and a starting point for applying the previous weak relative-fluctuation bound. See [Hernández, Jansen and Lüscher](https://arxiv.org/abs/hep-lat/9808010) for the primary small-plaquette overlap comparison.
