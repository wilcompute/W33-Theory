# Native strong winding as a two-dimensional Chern number

The repaired native amplitude-zero Schur family $D(x,y,z)$, with $z=e^{ik_z}$ and periodic charged toron angles $x,y$, admits an exact dimensional reduction independent of 3D quadrature. Use the established toron gap at $r=2,m=1.5$. Write $D=D_*+[(z-1)p+(z^{-1}-1)b]J$, where $D_*=D(x,y,1)$, $J$ extracts the 64 z-seam coordinates, and $p,b$ contain only the corresponding columns of the z hops. Let $A=JD_*^{-1}p$ and $B=JD_*^{-1}b$.

Multiplication by $D_*^{-1}$ does not change the strong degree, since $D_*$ is pulled back from the two-torus and the odd winding is additive. A block unitriangular homotopy reduces the result to $M=I+(z-1)A+(z^{-1}-1)B$ on those 64 coordinates. The block pencil

$$
L(z)=\begin{pmatrix}zA+I-A-B&B\\ -I&zI\end{pmatrix}
$$

is equivalent to $M\oplus zI$ by left and right block unitriangular elimination; $zI$ adds no strong degree. Multiplication by $L(1)^{-1}$ now gives $I+(z-1)G$, where

$$
G=\begin{pmatrix} A&-B\\ A&I-B\end{pmatrix}.
$$

If $\lambda\ne0$ is an eigenvalue of $G$, its $z$-root is $1-1/\lambda$, whose modulus is less than one exactly when $\Re\lambda>1/2$. Thus the toron gap guarantees a line gap and the right Riesz projector $P$ is smooth in $x,y$. Homotope $G$ to $P$ by $(1-t)G+tP$: in each invariant sector its spectrum remains strictly in the appropriate half-plane. The idempotent can then be replaced by the orthogonal projector onto its image by linear interpolation; the two same-image projections obey $PQ=Q$, $QP=P$, so every interpolation remains idempotent.

For $U=I-P+zP$ the winding density becomes

$$
\operatorname{Tr}(U^{-1}\partial_{k_z}U[U^{-1}\partial_x U,U^{-1}\partial_y U])=i(2\cos k_z-2)\operatorname{Tr}(P[\partial_x P,\partial_y P]).
$$

In the orientation and odd-winding convention of the previous pass the strong index is therefore **exactly** $(2\pi i)^{-1}\int\operatorname{Tr}(P[\partial_x P,\partial_y P])dxdy$. The weak z determinant winding is $\operatorname{rank}P-64$.

## Numerical check and exact congruence

An ordered complex Schur factorization computes orthonormal frames for the right invariant subspace. Determinant-link plaquettes use the [Fukui–Hatsugai–Suzuki formula](https://arxiv.org/abs/cond-mat/0503172). Each charge $q=1,-4,2,-3,6$ gives **−1** on each of $6^2,12^2,24^2$, with ranks $65,60,66,61,70$. For every $24^2$ run the smallest overlap singular value is greater than .99144, and largest principal plaquette phase is less than .01094 rad. The worst sampled line-distance from eigenvalues to $\Re\lambda=1/2$ is greater than .326. These small-mesh, integer-valued calculations are a new cross-check, not by themselves a certificate that the continuous branch was sampled finely enough.

There is also an exact branch restriction from uniform magnetic translations (compare [Dana, Avron and Zak](https://phsites.technion.ac.il/avron/wp-content/uploads/sites/3/2018/03/Quantised_Hall_conductance_in_a_perfect_crystal.pdf)). For $g=\gcd(q,16)$, write $p=q/g$, $Q=16/g$, and evaluate the same uniform-flux pencil over a $1\times Q$ magnetic supercell. Chern numbers agree between supercells at rational field: a larger common supercell folds, taking the direct sum over all preimages of reciprocal momentum, which preserves the integral of the trace curvature. The rank per magnetic cell is $r=(64+q)/g$, since a common supercell multiplies ranks by its volume ratio. Here $64+q$ follows from the previously established weak z winding.

In this gauge $T_x f=e^{ix-2\pi i p y/Q}f$, and the forward shift $S=T_y$ obeys $S^Q=e^{i\theta_y}$ and $S T_x(x)S^{-1}=T_x(x-2\pi p/Q)$. The whole pencil inherits that covariance, since all seams and eliminations act on identical internal coordinates in each cell. Choose $a$ with $-p a\equiv1\pmod Q$. Choose an orthonormal frame $V$ on the strip $0\le x\le2\pi/Q$, periodic in $\theta_y$; the strip retracts to a circle, so such a frame exists. At the right edge $V(2\pi/Q)=S^aV(0)h(\theta_y)$. Repeating the strip across the torus gives the seam mismatch $e^{ia\theta_y}I_r h^Q$. Integrating the determinant connection over this rectangle gives $C=ar+Q\,\operatorname{wind}\det h$. Consequently $C\equiv-p^{-1}r\equiv-1\pmod Q$ in the inherited sign convention. This fixes the residue classes with moduli $(16,4,8,16,8)$. An analytic absolute bound or a certified continuum interpolation is still needed to choose the unique integer branch; no native-to-rectangular path is claimed.

Replay from this directory (prior sibling folders supply the native matrix definitions):
```
OPENBLAS_NUM_THREADS=1 PYTHONPATH=../strong_index_worldsheet_regge_range:../spin1_spectra_live_regge_native_winding python native_pencil_chern.py 1,-4,2,-3,6 6,12,24
```
