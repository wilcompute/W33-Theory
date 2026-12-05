# A weakly fluctuating U(1) extension of a fixed-background bulk bridge

The directed strong-index calculations at pinned master `f1405a37161b433f5c1762d553893c4d4a8197c0` test the amplitude-zero native endpoint. The existing [fixed toron argument](../../strong_index_worldsheet_regge_range/bulk_bridge_implication.md) obtains existence of a finite hopping stencil if the two endpoints have equal charge-resolved K class in a common magnetic supercell. Here is a separate quantitative result: **any such certified stencil extends to local, gauge-covariant, uniformly gapped dynamics for a nonzero neighborhood of the reference curvature**. It does not require every fluctuating link to be close to the reference in a single gauge, does not restrict Wilson loops, and does not degrade with the number of cells. It does not yet give a small native-to-rectangular stencil.

## Algebraic certificate

In the common supercell, let $H_s(k)=\sum_m H_{s,m}e^{i m\cdot k}$ be Hermitian, finite Laurent and continuous in $s$, with spectral gap $g>0$ about zero uniformly over $(s,k)$. The magnetic reference and orbitals inside a cell are absorbed into the matrices. Introduce an extra U(1) link on every **supercell** edge, acting on each charge block as a scalar. Cell gauge transformations act by one charge-weighted phase on all the orbitals of that cell. Write $T_i$ for its unitary covariant translation in direction $i$, and assume every represented relative plaquette holonomy $W_p$ satisfies $|W_p-1|\le\epsilon$. The same assumption bounds the commutator for all sign choices $T_i^{\pm1}, T_j^{\pm1}$. Define $L(e^{i m\cdot k})=T^m=\prod_iT_i^{m_i}$ in that order.

1. A single adjacent interchange of signed letters costs at most $\epsilon$ in operator norm. Sorting $T^mT^n$ costs at most $|m|_1|n|_1$ such interchanges, so for matrix polynomials $F,G$,
   $$
   \|L(F)L(G)-L(FG)\|\le\epsilon M_1(F)M_1(G),
   \qquad M_j(F)=\sum_m |m|_1^j\|F_m\|.
   $$
   For $M_0$ the factor at $m=0$ is one.
2. Set $K_s=(L(H_s)+L(H_s)^\dagger)/2$. Since $(T^m)^\dagger$ reverses order, $\|K_s-L(H_s)\|\le\epsilon A(H_s)/2$, where $A(H)=\sum_m\|H_m\|\sum_{i<j}|m_i m_j|$. This term vanishes on axial taps.
3. For a Laurent approximate inverse $B_s$, let $\eta_s=M_0(I-B_sH_s)$. Then
   $$
   \|I-L(B_s)K_s\|\le
   \eta_s+\epsilon [ M_1(B_s)M_1(H_s)+M_0(B_s) A(H_s)/2 ].
   $$
   If the right side $r_s<1$, then $\|K_s v\|\ge(1-r_s)\|v\|/M_0(B_s)$. Hermiticity turns this bound into an open spectral gap, including on infinite lattices. Both the bridge and the estimate are gauge covariant and local. Arbitrary charge blocks work separately; take the weakest bound.

A finite inverse certificate always exists if the fixed-background stencil exists. Let $M\ge\sup_{s,k}\|H_s(k)\|$, $Q_s=I-H_s^2/M^2$, and $B_s=(H_s/M^2)\sum_{j=0}^{n-1}Q_s^j$. Then $I-B_sH_s=Q_s^n$ exactly. If $H$ has coordinate range $R$, its residual has at most $(4nR+1)^d$ Fourier coefficients. Each is bounded by $(1-g^2/M^2)^n$ from the Fourier integral, so $\sup_s\eta_s\to0$. Polynomial growth in the number of coefficients cannot defeat this exponential decay. This supplies a finite procedure and a positive allowable curvature defect, although its worst-case bounds can be very conservative.

The runtime domain is relative fluctuations of supercell links, not arbitrary changes to native intracell loops. If endpoint couplings are prescribed for a finer fluctuating gauge field, use an internal tree to define one root gauge frame in each cell and path transports for the physical orbitals. Intercell relative transports chosen by the endpoint prescriptions can differ from the ordered paths; their differences are finite Wilson loops. To retain the exact two physical endpoints, add the weighted endpoint corrections $(1-s)(H_0^{\rm physical}-K_0)+s(H_1^{\rm physical}-K_1)$, but only after bounding their operator norms by an explicit fine-cell estimate smaller than the certified gap. No such native fine-cell bound is claimed here. These tests also do not prove an interacting fermion measure or an effective matter spectrum.

## Executable check

`python gauged_bridge_bound.py` uses exact rational convolution for an independent two-band square-lattice Wilson control with gap one at zero plaquette defect. It follows a nonconstant path (constant onsite rotation and a scalar shift of magnitude at most 1/32) and verifies one Laurent approximate inverse uniformly. Twelve geometric terms give residual Wiener bound .204043, approximate inverse norm at most 8.969866, and moment $M_1(B)\le21.676937$. For any represented charge defect below .00594698 the test is gapped; at defect .0001 the rigorous algebraic lower bound is .05652020. This is a control illustrating a certificate format, not a substitution for the 4D W33 stencil.

Primary comparisons: [Hernández–Jansen–Lüscher](https://arxiv.org/abs/hep-lat/9808010) bound the standard overlap kernel from its plaquettes. [Cornean et al.](https://arxiv.org/abs/1809.05883) give magnetic spectral stability results. Here the coefficient test transfers a certificate for an arbitrary finite Laurent interpolation to noncommuting relative link translations.

## New native result: ten directed transverse winding counts

The fixed-background prerequisite can now be checked more tightly. For the uniform amplitude-zero native kernel at m=1.5, r=2, both x and y determinant windings vanish for all five charged sectors. At z=time=0, move the transverse toron entirely onto its seam. The perturbation touches sixteen column coordinates; the determinant lemma reduces the normalized determinant to a 16×16 Laurent pencil. Hence its determinant has Fourier support in [-16,16]. Directed residuals control the charged Schur solve and LU determinant at 64 roots of unity. Exact discrete Fourier sampling then bounds the absolute error in each coefficient of det−1 by the worst sample disk radius. Multiplying by 33 gives a full-circle disk about +1 of radius less than .048794 in all ten cases, so the winding vanishes without a root solver. The prior full-family positive gap allows arbitrary fixed complementary torons in computing the weak classes. This closes the x/time and y/time gates for the same uniform model used for the strong certificates, not for arbitrary profiles. The z/time gate does not use this disk test.

Run from this directory with the following imports on the path (the pinned source for each dependency is unchanged):
```sh
PYTHONPATH=../../infrared_observable_crosschecks/roundoff:../../spin1_spectra_live_regge_native_winding OPENBLAS_NUM_THREADS=1 python weak_transverse.py
```
