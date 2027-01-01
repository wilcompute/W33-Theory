# Two action tests

## Completing the null-star flip

Start with [the angular move](../reflection_constraint_records_20270101/coxeter.md), in vertex order O,A,B,C,D,E with O=0, A through D the standard basis, E=A+B+C-D and G=I-11^T. O+D+E=A+B+C. Add the simplex opposite O to the two old ones. It has no O apex. This gives a full spacetime 3-to-3 move, without claiming to preserve the strict all-null-star matter weights.

On each simplex let P map vertex values to the constant affine gradient, w the absolute coordinate determinant, omitting the common sqrt(abs(det G))/24. Call the sum of w P^T G^-1 P on each side A0,B0. Let V=sum w and Pbar=sum w P / V. Define K=V Pbar^T G^-1 Pbar.

1. Pbar agrees across the flip by integrating each derivative over the polytope. Internal faces cancel and the boundary interpolants coincide. This works for arbitrary deformations preserving the circuit signs. In fact V L(Pbar u) is invariant for any common local function L.
2. Each side minus K is a sum of centered gradient quadratic forms. Every centered gradient kills the five-dimensional space of affine data. Thus each difference is a multiple of r r^T for the affine dependence r. Even the length stress is fixed by r. Signed squared edge intervals have Jacobian rank 14 here. The unique stress up to scale is r_i r_j by summing the incident weighted edge vectors. This is a flat embedding condition.
3. The sign vector c=(1,-1,-1,-1,1,1) is a null vector of Pbar even on deformation. Each tetrahedral boundary facet omits one vertex of each sign and thus has zero average sign. The constant is the only other independent null vector by affine reproduction. In general r differs from c. The verifier checks a nonuniform deformation with Pbar r nonzero.
4. In the regular case r=c and exact arithmetic gives

       B0-A0 = (8/3) c c^T
       K = A0+(2/3)c c^T = B0-2c c^T = (3 A0+B0)/4
       spectrum(K) = (-3,0,0,1,3,3).

Thus the cell sum has one flip-sensitive scalar mode. Removing its signed gradient variance gives a common action exact on affine fields. On a single patch c dot momentum generates a shift preserving this action. A gradient on the face-sharing simplex opposite O responds to the same shift, so patch invariance does not automatically glue. The signed variance need not be positive in Lorentz signature. This is a scalar discretization with a supplied metric. It establishes neither a spin-two equation nor the hypersurface deformation algebra. Compare [Dittrich and Steinhaus](https://arxiv.org/abs/1110.6866).

## Same-bundle subtraction

Following [graded heat](../relational_exchange_dynamics_20270101/gradedheat.md), take a closed Euclidean four-manifold. Compare the rough one-form Laplacian A to the Hodge one B=A+Ric. Use the same positive infrared mass shift where necessary. Set

    F(L)=Tr log(1-exp(-tL)),     Gamma=(F(A)-F(B))/2.

This is an assumed relative determinant. Equal bundle rank cancels the leading volume term. On any Ricci-flat geometry the operators agree identically with matched regulators. For a Laplace operator with additive potential U the first correction is tr(R/6-U), so the heat trace difference at heat time u starts with integral R / (16 pi^2 u). Expanding the logarithm and summing 1/k^2 yields

    Gamma ~ - integral R / (192 t),    G_ind = 12 t / pi

in Euclidean Einstein conventions and natural units for one pair. Here t has units of length squared. Reversing the subtraction reverses the sign. No microscopic coupling fixes this ordering, t, copies, other fields or a bare cosmological term. See [Vassilevich](https://arxiv.org/abs/hep-th/0306138).

The independent spectral check uses a unit round S4, no zero one-forms. Exact and transverse B branches at n>=1 have eigenvalues n(n+3) and (n+1)(n+2), multiplicities (n+1)(n+2)(2n+3)/6 and n(n+3)(2n+3)/2. A=B-3. Integral R=32 pi^2. The first column of loops approaches -pi^2/6. Raising the spectral cutoff from 60 to 90 in t n^2 checks truncation.

For each mode and winding k draw a Poisson count of mean exp(-kt A)/k and weight it by -(1-exp(-3kt))/2. It estimates Gamma. Compared to independent counts the variance changes from -(F(A)+F(B))/4 to -(F(A)-2F(B)+F(B+3))/4. These are columns two and three. The shared estimator has only (3/2) log(1/t) leading growth from the second difference. This requires a shared eigenbasis and constant shift here. It is a numerical sampling result and supplies no Lorentzian cosmological noise law.

Column four tests normalized centered Gaussians with covariance ratio q=(1-exp(-tA))/(1-exp(-tB)). Their relative entropy sums (q-1-log q)/2, with zero linear response at equality. It too grows logarithmically in this example. A normalized distinguishability cost alone loses the first-order curvature term that the signed normalizer retained.
