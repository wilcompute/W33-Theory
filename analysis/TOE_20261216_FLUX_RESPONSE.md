# Three chiral copies and the family determinant in a restricted flux model

16 December 2026. See [the marked frame](TOE_20261216_EXCHANGE_CARRIER.md), [family tests](TOE_20261216_FAMILY_AND_FACTORY.md) and [the six-site and gravity calculations](TOE_20261216_GOLDEN_WARD.md). This is an internal gauge-field calculation. The final consistency test rules out interpreting this background alone as a heterotic vacuum.

## Finite search with a global bound

Take the square complex three-torus, z=x+i y with unit periods and J=sum dx_i wedge dy_i. Restrict a split SU(3) background to three integral first Chern forms c_M=sum M_ij dx_i wedge dy_j. Symmetric M gives type (1,1). Vanishing trace is the primitive, zero-slope condition. Require A+B+C=0 and trivial determinant line, with no added flat twists. Assume each matrix nonsingular, without fixing its determinant, sign or family count.

Two additional selection hypotheses are imposed.

* Isotropic quadratic flux stress, A²+B²+C² proportional to I. This constrains internal directional anisotropy only.
* Saturation of the rank-two integer span of A,B in symmetric integral matrices. Equivalently require gcd one for the 2 by 2 minors of the two vectorized matrices. Since C=-A-B this is independent of pair choice. It prevents a proper multiple of a primitive two-dimensional lattice. It is an extra assumption distinct from zero slope.

Minimize E=tr(A²+B²+C²) on this class. [Search](toe_20261216_flux_minimum.py) exhibits E=18 solutions, so it suffices to enumerate through 18. A traceless integral symmetric nonsingular matrix has even squared norm at least four. At norm two only a diagonal pair ±1 or one symmetric off-diagonal pair is possible, both singular. Thus each matrix need have norm squared at most ten, so the six independent entries lie in [-3,3]. The script checks the determinant by an integer polynomial and uses exact matrix tests. The search covers 278 single matrices and 478 unordered sum-zero triples before imposing isotropy. Among those, exactly 18 pass isotropy and all have energy 18.

| Determinants | Lattice index | Unordered triples |
|---|---:|---:|
| (-1,-1,-1) | 1 | 8 |
| (1,1,1) | 1 | 8 |
| (-2,-2,-2) | 3 | 1 |
| (2,2,2) | 3 | 1 |

Thus in the stated model **the minimum with saturation has index of magnitude three and a common chirality**. Sign reversal exchanges the two possibilities. Dropping saturation also permits six. These counts precede quotienting by coordinate symmetries. [Example and census](toe_20261216_flux_minimum.json).

## What the index means

For a constant nondegenerate line curvature on this flat complex torus the Euler characteristic is integral c_M^3/6=det M with the complex orientation. The Dolbeault harmonic modes live in degree equal to the number of negative eigenvalues. One way to see this is to diagonalize the local covariant oscillator algebra. The zero-energy occupation on each axis is fixed by the sign of its curvature. The index then fixes the degeneracy. See [magnetized torus wavefunctions](https://arxiv.org/abs/0904.0910) and [heterotic line bundle model building](https://arxiv.org/abs/1202.1757).

Choose the negative determinant branch. Each summand has one negative eigenvalue and contributes one H^1, while the inverse has two negative eigenvalues and contributes no H^1. With the usual E8 branching and a ten-dimensional chiral fermion convention assigning H^1(V) to 27s, this gives three 27s and zero independent conjugate 27s from this sector. The other sign reverses chirality. The conjugate H^2 modes are the dual partners, not additional independent left-handed families. This is different from deleting one half of an unoriented root set by hand. It still requires the compactification, fermion and orientation choices. The split structure group is Abelian inside SU(3), so extra Cartan gauge factors and other matter require analysis.

Each minimizing saturated triple commutes pairwise. Each matrix has characteristic polynomial t³-3t+1 on the chosen branch. The map M to M²-2I cycles the three matrices. Their eigenvalues are twice the cosines at 2,4,8 times pi/9. This is the real ninth-cyclotomic field appearing elsewhere in [the paper](../papers/forty_points/sec04_time.tex) and [the Galois note](../papers/fitting_galois_depth_note.tex). The arithmetic follows from the energy minimum here. No mixing matrix is inferred.

## The commutator factor from charged modes

For the family A2 in the stored memory frame, enumerate the actual 240 E8 roots by the two Dynkin labels. Give a weight w its internal magnetic matrix w_1 A + w_2 B + w_3 C. A common shift of w does not matter. In the charged internal Dirac kernel the multiplicity is the absolute determinant times the number of roots of that family weight.

* Each of the six signed fundamental weights has 27 roots and internal degeneracy one.
* Each of the six differences e_i-e_j has one root and internal degeneracy nine, since |det(A-B)| and its cyclic partners equal nine. These are family adjoint modes.

Hence there are 216 charged complex kernel directions before any reality or chirality reduction. This number counts the specified complex operator. The [spectral calculation](toe_20261216_charged_response.py) retains both signs and excludes neutral directions. For a traceless diagonal family probe X with entries x_i and tr X²=1, take the absolute determinant of ad X on that kernel. This is a response to a constant commuting generator. Its value is exactly

\[
 \mathcal D(X)=|x_1x_2x_3|^{54}
 \left(\prod_{i<j}(x_i-x_j)^2\right)^9 .
\]

The exponent nine is fixed by the root-sector index, with no auxiliary copies in this observable. The variables here are signed traceless Cartan entries. The previous toy model used positive trace-one eigenvalues. Its fitted or chosen exponents should not be transferred to this different domain.

Set y=(x_1 x_2 x_3)^2. The cubic with these roots is t³-t/2-det X, whose discriminant is 1/2-27y. Thus the full objective is y^27 (1/2-27y)^9. It vanishes at both endpoints and has strictly concave logarithm inside. Its maximum is

\[
 y=1/72,\qquad \Delta^2=1/8 .
\]

The flux already realizes this spectral shape. Let W=A-B. It has tr W²=18 and det W=±9, so its eigenvalues divided by sqrt(18) maximize the determinant. Moreover W²=3(4I-C²), so up to reordering the optimal squared probe entries are the eigenvalues of (2I-M)/6 for one member M of the triple. [Numerical values](toe_20261216_charged_response.json) are .0779852, .2754506, .6465642. The internal coordinate matrices and the family Cartan act on different spaces. Only the spectra are compared. There is no canonical assignment of internal eigenvectors to families in this argument.

This supplies the Vandermonde factor as a genuine kernel determinant, not a derivation of a four-dimensional potential. An unbroken charge generator is not automatically a fermion mass operator. Integrating physical fields would have to justify its sign, nonzero modes, regulator, chiral pairing and normalization. The ratios are not particle masses.

## Global failure test

For the negative branch c1(V)=0 and integral c3(V)=-6. Also

\[
 \int J\,c_2(V)=-\tfrac12\sum_M\int J\,c_M^2
 =\tfrac12\sum_M \mathrm{tr}(M^2)=9 .
\]

The torus tangent bundle has c2 zero. Therefore c2(T)-c2(V) pairs to minus nine with J and cannot be an effective five-brane class. A conventional additional zero-slope supersymmetric hidden bundle with nonnegative J-degree of c2 cannot cure the deficit. See [the heterotic Bianchi identity](https://arxiv.org/abs/hep-th/0001133). A different global realization is required. The index and response are results about the trial gauge background, not a consistent compactification.

Run the flux search before the charged-response script. The latter also uses the previous marked-frames JSON. All five new Python files in this pass were checked on the workstation and server using NumPy and SymPy. The QASM export was parsed separately in Qiskit on Windows.
