# Discrete order, the matrix obstruction, mobile defects and a chain lift

Files below have prefix toe_20261217_ and adjacent JSON. The order and bundle tests use earlier e6_frame and arrow_pair outputs. The models in different sections are separate. Their scales have not been identified.

## A frame potential with exactly 36 vacua

Let y_i be the normalized deformation vectors in R^20. They sum to zero, have frame operator 1.8 I and have distinct-site overlaps -1/5 or 1/10. Take a unit order parameter n with kinetic density |dn|^2/2. As a model choice use the potential

    V(n) = sum_i (s_i+1/5)^2 (s_i-1/10)^2 (1-s_i),    s_i = dot(n,y_i).

Every summand is nonnegative. Each y_i is a zero. At any other zero all 36 overlaps would have magnitude at most 1/5, contradicting sum s_i^2=1.8 > 36/25. Hence there are exactly 36 minima. This construction selects a set, leaving its members degenerate. It is an effective model on the sphere, without a positivity constraint on the corresponding deformed Gram matrix away from the vacua.

order_action computes the tangent Hessian at all minima, obtaining 1.458 (5), 1.4904 (9) and 1.5552 (5). For arcs to neighbors of overlap -0.2 and 0.1 the numerical path integrals of sqrt(2V) are approximately 0.68582 and 0.58511. They estimate trial upper bounds on wall tensions in these units. The optimization over paths remains open.

A connected orthogonal symmetry must fix every isolated minimum and therefore the entire span. Independently action_symmetry differentiates the frame moments of degrees two through five. On the 20-dimensional score subspace the skew matrices formed from 20 independent columns of the integer score Gram give a basis of 190 generators. Evaluating their derivatives at integer points gives ranks 0,190,190,190 modulo 101 and 1009. Even the cubic frame moment alone has no infinitesimal rotation symmetry. A continuous E6 gauge action would need further structure.

## A finite adjoint obstruction

For a self-adjoint H and raising matrix A set E=[H,A]-A and D=[A,A*]+2H. Here star is Hermitian adjoint. Trace cyclicity gives the exact real Frobenius identity

    <H,D> - <E,A> = ||A||^2 + 2 ||H||^2.

Thus the two Witt relations admit only the trivial finite-dimensional realization with this star. Cauchy-Schwarz even bounds the combined defect norm below by the combined generator norm. This argument does not apply to infinite dimension or an indefinite metric.

edge_witt replaces hard truncation by a cyclic sine derivative. Matrix Jacobi holds and on the five central input modes the (2,-1) bracket error decreases from 2.771 at size 17 to 0.01567 at 257. Over all columns the peak grows from 10.34 to 159.39. Two extra low modes appear near the edge. Closing the full matrix algebra does not solve nonlinear gravitational constraints. See also [matrix regularization of diffeomorphisms](https://arxiv.org/abs/1904.00308).

## Scalar charge mobility

For the scalar tensor check the Laurent entries vanish to second order at the identity. A finite-support error has zero total charge and first moments over F_p. Thus moving a test charge by a displacement requires every component divisible by p on the infinite lattice. Conversely the six leading quadratics span all quadratics. In the tetrahedral coordinates these are the entries of dd^T - (d.d)I up to a unit, with invertible linear part for d and trace reversal invertible in three dimensions at odd p. The common zero set over the algebraic closure contains only the identity by C* C=2s^2 and C=a*dd^T at s=0 (star inverts translations). In the local ring Nakayama gives the square of the maximal ideal. Away from that point both ideals are the unit ideal, proving global equality. In particular z_j^p-1=(z_j-1)^p is attainable for every odd prime. No other displacement is.

hop constructs explicit finite Laurent witnesses for p=3,5,7 with 41,64,85 nonzero component shifts respectively. These are upper bounds on weight. It uses the non-inverted convention and absorbs invertible component factors. On a torus, affine first moments survive only for p dividing L.

spectroscopy adds unit-amplitude p-step hopping and nearest-neighbor leakage epsilon for a probe with a compensating background. Dispersion is twice the axis sum of 1-cos(pk) + epsilon (1-cos(k)). The zero-mode multiplicity at zero leakage is gcd(L,p)^3. At p=3,L=9 it drops from 27 to one at epsilon=.001 with a new gap .003. This is a simulator test of an assumed Hamiltonian, independent of the bare logical count. It predicts no measured particle mass.

## From quotient vanishing to a polynomial syzygy

jet_primitive fixes the previous alpha and treats all six compatible beta columns at once. Multiply the invariant jet lifts by the entries of alpha and solve E12 p_i = rhs_i for each channel. The uncorrected sum of b_i p_i has rank one across the family. Solve for its coefficients in the four columns b_i K12 and subtract the corresponding K12 corrections. The stored four blocks of 91 by 6 coefficients now satisfy both the prescribed jets and sum b_i p_i = 0 exactly over the cyclotomic field. The stacked corrected solution has rank six.

This is a primitive in the polynomial jet calculation. Transfer to a smooth 13 connection component, stability, the nonsplit Hermitian Yang-Mills solution and harmonic matter normalization remain unresolved. No physical Yukawa values follow from the arbitrary jet basis. Compare the [physical normalization calculation](https://arxiv.org/abs/2402.01615).
