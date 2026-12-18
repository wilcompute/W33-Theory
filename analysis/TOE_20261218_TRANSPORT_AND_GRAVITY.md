# From 27 minima to discrete and continuous transport

All program names use prefix toe_20261218_. Read TOE_20261218_RANK_FIVE_27.md first. The calculations define a real spectral bundle on a parameter domain. They do not establish a physical gauge action or Lorentzian spacetime.

## Exact discrete result

Write P_i=H_i/72 for the 27 orthogonal projectors in the fixed 15-dimensional incidence kernel. Their sum is nine times the identity there. schlafli_transport checks all pairs. On Schlaefli edges (six common mask entries), P_i P_j P_i=P_i/4. All five principal angles are 60 degrees. For the other pairs the projectors commute and share a two-plane, so direct polar transport is singular.

On edges use the isometry 2 P_j restricted to im P_i. This is the polar part of projection. In a principal two-plane, straight interpolation of the two projectors rotates the leading line along its shorter arc and has minimum spectral gap 1/2. Each principal plane has the same angle. Thus the polar map equals parallel transport for the real spectral connection along this interpolation.

Represent a site vector by the corresponding column of H_i. The code checks that the edge isometry sends the ten distinct vectors to the next ten by a permutation of their five underlying symbols. These ten vectors span the fiber. Hence every loop acts through S5. Triangles at one basepoint realize all ten transpositions, proving that the discrete holonomy is exactly S5. Its five-dimensional orthogonal representation here is the one on the span of the Petersen Gram vectors. A transposition has trace one and two negative eigenvalues.

For comparison transport.py tests the earlier 36-state Hessian bands and finds noncommuting products too. Singular overlaps are excluded there. Those floating tests are separate from the exact 27-state theorem.

## Continuous interpolation

Let A vary in the convex hull of P_i wherever the top five eigenvalues are separated from the rest. Use the universal projected connection on this real five-plane. At the midpoint of an edge the eigenvalues on the 15-space are 3/4, 1/4 and zero, each fivefold. Denote their projectors by Q+, Q- and Q0. Differentiating the spectral projection gives the curvature in directions X,Y

    Q+ [ X (4 Q- + 16 Q0/9) Y - Y (4 Q- + 16 Q0/9) X ] Q+.

A component outside the 15-space does not contribute. The common midpoint operator has no off-diagonal blocks here, so P_i can stand for P_i minus the midpoint. The script uses scaled integer projectors and a nonzero common multiple of the curvature. Its flattened skew matrices have rank ten modulo 1009, which is the upper bound in five dimensions.

To avoid a boundary assumption, move any fraction strictly between zero and one from the midpoint toward the equal mixture I/3. The 27 centered directions span dimension 20, so this point is in the relative interior. The eigenspaces stay fixed and the gaps scale uniformly. Curvature still spans so(5). By the curvature characterization of holonomy, the restricted holonomy is **SO(5)** in this gapped component. This result depends on allowing continuous mixtures. It does not follow from a finite graph alone. For background see [Ambrose and Singer, A theorem on holonomy](https://doi.org/10.1090/S0002-9947-1953-0063739-1).

## Two four-dimensional tests

cartan uses the 27 coefficients with their Euclidean metric. At the midpoint take the lower-left block of 3/2 times the spectral projector differential. Its Gram spectrum with multiplicities is

    81/4 (1), 9 (4), 40/9 (5), 25/9 (4), 0 (13).

Both four-dimensional eigenspaces produce six curvatures with Gram proportional to the exterior-square metric of the scaled block. The factors are 5/9 and 16/45. Each set together with first brackets has rank ten. Neither set has a common nonzero kernel vector on the five-plane. The equalities use rational arithmetic and the lower rank bounds use modular minors.

In a direct Euclidean de Sitter Cartan interpretation with a unit compensator n and coframe proportional to Dn, torsion is proportional to F n. The kernel checks rule out a torsion-free identification on these two cuts at this point. They leave other submanifolds, torsionful theories and different connections open. Compact SO(5) does not give a Lorentzian real form by itself.

metric independently tests the pullback of the Frobenius metric on spectral projectors. It starts 20 percent toward the barycenter, takes the first independent projected coordinate as the displacement direction and computes the second fundamental form from the differentiated invariant graph equation. The Gauss equation gives the Ricci operator. A central finite difference checks one second derivative. The Ricci eigenvalue spreads are below 4e-15 at the center. At displacement .05 they reach .03214 and .00533. These particular positive-definite metric ansatzes fail the vacuum Einstein test away from the center. The numerical values use dimensionless coordinates.

## Indefinite alternative

indefinite constructs the three global conformal generators with [H,A]=2A, [A,B]=-H, B the adjoint of A for an alternating-sign reciprocal-binomial metric. Integer checks cover highest weights 1 to 10. This evades the earlier positive trace constraint at the cost of negative norms. The ladder is irreducible. Restricting two copies to the diagonal singlet gives one state, with norm sign alternating with the highest weight for the chosen metric. This supplies no propagating positive gravitational sector.
