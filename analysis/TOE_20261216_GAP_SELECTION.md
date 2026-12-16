# A conditional selection of E8 and the E6 mass direction

16 December 2026. This extends the [switch and cone calculation](TOE_20261216_BRAID_SELECTION.md). [Binary memory](TOE_20261216_CUBIC_MEMORY.md) and [dynamics and circuits](TOE_20261216_DEFECT_TESTS.md) contain the other results. All mass units below are relative. There are no fits to particle data.

## 1. Which root systems have finite angular differences?

Take an irreducible reduced simply laced crystallographic root system of rank at least three with squared root length two. Fix a root a and project every b with (a,b)=1 to w=b-a/2. Since a-b is also a root, the projections come in opposite pairs. Represent each line once by its unit vector v_i in the d-dimensional hyperplane perpendicular to a. Let x_i(n)=9(v_i,n)^2 for unit n in that hyperplane. The scale nine only sets units.

As an additional model choice, give these channels a four-dimensional Euclidean fermionic log determinant with a common normalization. Consider the difference between directions n and m at fixed length:

\[
 D_L(n,m)=\int_0^L t\,dt\sum_i\log\frac{t+x_i(n)}{t+x_i(m)} .
\]

Here t is squared dimensionless Euclidean momentum. At infinity the constant and inverse-t terms of the integrand are differences of sum x and minus half sum x squared. At zero even a zero eigenvalue gives an integrable t log t. Thus finite limits for **all** pairs without angular counterterms require and suffice for isotropic second and fourth moments. This criterion concerns the bare orientation differences of this one sector. Absolute vacuum energy is still divergent.

**Proposition.** Within the stated ADE comparison the criterion picks E8 alone.

If the fourth moment is isotropic, polarization gives the spherical fourth moment on all symmetric tensors. In particular the average of (v_i^T A v_i)^2 for any real symmetric A is ((tr A)^2+2 tr(A^2))/(d(d+2)). It vanishes only for A=0. Thus the projectors span Sym(d) and at least d(d+1)/2 lines are necessary.

| Parent | d | Projected lines | Required minimum |
|---|---:|---:|---:|
| A_l | l-1 | l-1 | l(l-1)/2 |
| D_l | l-1 | 2(l-2) | l(l-1)/2 |
| E6 | 5 | 10 | 15 |
| E7 | 6 | 16 | 21 |
| E8 | 7 | 28 | 28 |

The A and D counts follow by taking a=e1-e2 in their coordinate models. The exceptional counts follow by enumeration in the A8 frame and Weyl transitivity. For E8 the 28 unit lines have squared overlaps 1/9 off diagonal. This familiar equiangular system reaches the real absolute bound, see [Greaves et al.](https://arxiv.org/abs/1403.2155). Its projector Gram matrix is (8I+J)/9. The projectors sum to 4I. The associated frame operator has eigenvalue 4 on the scalar and 8/9 on the traceless subspace. Consequently

\[
 \sum_i x_i=36,\qquad \sum_i x_i^2=108 .
\]

[Exact frame tests](toe_20261216_gap_potential.py) compare the fourth frame potential with 3/(d(d+2)). E6 gives 1/9 against 3/35, E7 gives 2/27 against 1/16 and E8 gives 1/21 on both sides. [Data](toe_20261216_gap_potential.json).

## 2. A single constrained variational problem

One possible effective model is to minimize the sum of the following nonnegative terms, or impose the first three as hard constraints. Use positive coefficients. Take the same root system for all operations.

* Sum squared differences of the two transport products on every elementary braid and commuting square. Vanishing is the path-consistency condition on an optimal permutation clock.
* Average tr[(A(n)^2-I)^2]/m over spatial directions for the normalized principal symbol. Vanishing forces one Clifford cone in the retained doublet sector.
* Require existence of all the angular determinant differences above. Equivalently penalize the angular variance of both divergent coefficients and require zero variance.
* Within the admissible parents minimize the negative finite log determinant relative to a fixed direction. The choice of sign is physical input, as are the rank domain, dimensionality, representation and regulator prescription.

An exact E8 witness satisfying the first two is given by the previous signed switch and root doublets. The first two conditions alone do not force E8. The third does the parent selection. The fourth selects a symmetry-breaking orbit. This is a constrained effective potential, not a derivation of a fundamental action. Allowing rank two admits a one-dimensional angular comparison. Other representations, cancellation by other fields, bosonic signs, or finite angular counterterms can alter the conclusion.

## 3. Two optimizations select exactly the same directions

At n=v_j the squared spectrum is one 9 and twenty-seven 1s. For any t>0, interpolate log(t+x) by the quadratic matching its value and slope at 1 and value at 9. Its Hermite remainder has sign (x-1)^2(x-9) because the third derivative is positive. It is nonpositive over [0,9], with equality only at 1 and 9. The sum of the quadratic is independent of n by section 1. This proves pointwise determinant maximization at the axes, for every t and every positive radial measure with finite differences. Equality forces one 9, hence n is on that line.

For the maximin problem, if all x_i are at least 1 then every (x_i-1)(9-x_i) is nonnegative. Their sum is identically zero. Equality again requires one 9 and twenty-seven 1s. Therefore the largest achievable minimum squared gap is 1, or 7/9 of the mean. Reversing an axis swaps signs of eigenvalues without changing singular values.

The dimensionless integrated cost above the minima is

\[
 D_\infty(v_j,n)=\tfrac12\left(81\log9-\sum_i x_i^2\log x_i\right)
\]

with zero terms defined by continuity. The first two moments cancel the endpoint divergences in the antiderivative. Along any unit tangent great circle at an axis, the second derivative of the fixed-t cost before the radial weight is 1152/((t+1)^2(t+9)). Indeed x_j''=-18, the other second derivatives sum to 18, and the squared first derivatives sum to 144. The integrated angular Hessian is isotropic with eigenvalue 162 log 9 minus 144, approximately 211.95038 in this normalization. The solver checks the integral numerically including a direction with zero gaps. The first entries of the numerical table have roundoff at zero.

## 4. Chirality, a symmetric fermion mass and the cubic

Keep the interpretation of the root doublet as the two spin components of a Weyl field. The 56 multiplicity labels are the roots with (a,b)=1. A second copy of an identical Clifford triple still has -iXYZ=I. Neither a basis change nor a simultaneous inner rotation of the three axes reverses this sign. The lifted sheet by itself gives no opposite complex-linear Weyl block.

For Grassmann fields a spin contraction with the antisymmetric two-component tensor requires a **symmetric** flavor matrix. The E7-invariant form J on the 56 is skew. Its entries here are the bracket coefficients for b+c=a. For an adjoint direction H in the represented Lie algebra, H^T J+JH=0, hence JH is symmetric. We restrict to a real compact adjoint order parameter, using a Hermitian Cartan generator after suppressing the common imaginary unit. A compact conjugation brings it to the Cartan. Since J is unitary the singular values are the absolute Cartan weights. An arbitrary complex mass matrix is outside this restriction.

At the optimum take the generator with eigenvalues 2(b,c)-1 on the 56 labels c for a chosen b. The squared spectrum doubles the line counts. The centralizing roots number 72, yielding E6 plus a Cartan U(1). Compare the known [branching tables](https://www.iitg.ac.in/cet/gian/2017/ppoulose/gian_ksb/Slansky_GT.pdf). The light channels transform as 27 and its conjugate and the two heavier channels are singlets. This is a representation-level mass ratio of three. It is not a prediction for named particles. The previous [compact mass test](w33_20261019_round12_compactE7_chiral_mass.py) treated the SU2 as another internal factor, a different spin assignment.

[Integer calculation](toe_20261216_extremal_gap.py) checks all 240 root choices and 28 axes each, grouping them into 1120 unoriented A2 subsystems. Every light 27 passes the Schlafli identity and has 45 cubic supports. The reference J commutes in the symplectic sense with all 126 E7 roots. Its mass preserves precisely the 72 centralizer roots. In a particle-hole doubled basis with p=(1,2,3) the squared 224-dimensional Hamiltonian gives 15 on 216 components and 23 on eight. Particle-hole doubling is a redundancy of the pairing description. [Certificate](toe_20261216_extremal_gap.json).
