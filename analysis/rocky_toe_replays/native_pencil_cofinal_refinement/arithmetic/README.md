# A fixed characteristic-three stiffness can be clean on an infinite refinement tower

This is a quantifier test of the finite-field determinant obstruction, not a spin-2 model. An obstruction on **at least one** periodic lattice does not imply an obstruction on **every arbitrarily fine nested resolution family**. Here are two explicit fixed-range, integral examples with the same isotropic quadratic infrared symbol over the reals and no spurious rank loss on specified infinite nested towers in characteristic three.

Write `l_j=2-z_j-z_j^{-1}`, and let `e_a` be the elementary symmetric polynomials in the three `l_j`. On the real momentum torus each `l_j=4 sin²(k_j/2)` is nonnegative, with zero only at the corresponding homogeneous coordinate. On any field `l_j=-(z_j-1)^2/z_j`, with the same zero criterion.

## Cubic-symmetric, three channels, all side lengths 17^r

Let A be the matrix of multiplication by alpha in the integral basis (1,alpha,alpha²), where `p(alpha)=(alpha-4)^3-10(alpha-4)+1=0`. Use the matrix stiffness

`K = e_1 I + e_2 A + e_3 A²`.

This has support at most one unit in each coordinate, cubic signed-permutation symmetry, and `K(k)=|k|² I+O(|k|⁴)`. There are three distinct positive real roots of p, one in each of (0,1), (4,5), (7,8), by exact sign changes. The trace Gram form G of the number-field basis is symmetric positive definite with determinant 3973. GA and GA² are symmetric, and relative to the kinetic metric G each stiffness branch is `e_1+alpha_j e_2+alpha_j² e_3>0` away from zero. Thus the integral pair (G,GK) is an ordinary stable real oscillator model. G is also invertible mod 3.

Over F3, p reduces to the irreducible cubic `x³-x+1`. For side length N=17^r the root-of-unity splitting field has degree d=ord_N(3)=16·17^(r-1). Indeed 3^8=-1 mod 17, and 3^16=171 mod 289; binomial expansion raises the 17-adic valuation of `3^(16·17^j)-1` by exactly one at each step. Since gcd(d,3)=1, all three conjugates of alpha still have degree three over F_(3^d). Therefore a determinant zero would give `e_1+alpha_j e_2+alpha_j² e_3=0`, forcing e_1=e_2=e_3=0. The polynomial with roots l_1,l_2,l_3 is then t³, so all three l_j vanish. This is the only zero for every r, without enumerating higher grids.

The same stencil DOES fail off the tower: in F27, using the basis (1,a,a²) for a root of x³-x+1, the exact torus point `(a²,a+a²,2a)` has each coordinate of order 13 and annihilates one conjugate factor at N=13. The replay counts 132 nonhomogeneous zero points on the 13-grid for this single factor (not the union across conjugates).

## Two channels on all side lengths 13^r

Take the quadratic multiplication matrix A2 for `a=2+sqrt(2)`, and use `K2=e_1 I + (l_1²+l_2²) A2`. Its two real branches are positive and share the same unit quadratic cone. The constant integral trace Gram form has determinant 8. The stencil is nearest plus second-nearest axial; cubic-symmetry breaking in the correction starts at order four. Modulo 3 the multiplication field has degree two; the splitting field for N=13^r has odd degree `3·13^(r-1)` (3³=27 mod 169). Consequently the determinant zero would force `e_1=0` and `l_1²+l_2²=0`. Minus one is not a square in odd-degree extensions of F3, so l_1=l_2=0 and then l_3=0. This version has an explicit bad point at side length 8; the replay gives it in the basis (1,i), i²=-1.

Neither construction derives the two **helicity-2** modes, a gravitational constraint, a quantum Hilbert space over a finite field, or W33 selection of a preferred tower. These are engineered wave symbols and show why the all-sizes determinant no-go cannot by itself close the logically weaker cofinal-refinement route. In a physical model the test would be whether acceptable volume changes, rectangular lattices, twists, and interactions are compatible with such a restricted tower.

Replay: `python cofinal_stiffness.py` (SymPy). Field-order background: [Nöcker, Fact 7.13](https://digital.ub.uni-paderborn.de/hsmig/download/pdf/2481#page=106).
