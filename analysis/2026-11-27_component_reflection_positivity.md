# The local component determinant fails the graph gluing positivity test

The local boson–Grassmann ratio gives positive weights for individual graphs. It fails the reflection-positivity test in which two reflected graph halves are glued along the same boundary. This failure occurs even with **simple regular graphs of exactly equal volume and degree, all of them exactly flat covers**. For the determinant it holds for every strictly suppressing mass ratio \(0<\epsilon<\delta\), not just in the small-mass limit.

## A two-state test within the flat graph family

Use four marked boundary vertices \(u_1,u_2,v_1,v_2\). In half A, join \(u_i\) to \(v_i\) by two disjoint paths, each of length \(\ell\ge2\). In half B, join \(u_1\) to \(v_2\) and \(u_2\) to \(v_1\) by paths of the same length. Orient all half-paths from the \(u\)'s to the \(v\)'s. In the reflected half reverse this orientation so the glued graph has a well-defined cyclic direction. All interiors are disjoint and only equally labeled boundary vertices are identified. Equal matchings give \(C_{2\ell}\sqcup C_{2\ell}\), while unequal matchings give \(C_{4\ell}\). Both are simple degree-two graphs on \(4\ell\) vertices.

Taking the Cartesian product with any fixed connected transverse torus \(H\) preserves the gluing construction and gives two equally sized flat tori on the diagonal, one flat torus on the off-diagonal, all with equal full volume and equal degree. Transverse links on the boundary are identified once. This tests the boundary space in which both matchings are allowed. It is a graph connection-matrix test of reflection positivity. [Lovász–Schrijver on graph connection matrices](https://homepages.cwi.nl/~lex/files/semig6c.pdf)

For a weight \(W\), the two diagonal entries of the gluing matrix coincide. Reflection positivity requires \(W(C_{4\ell}\mathbin{\square}H)\le W(C_{2\ell}\mathbin{\square}H)^2\), by the eigenvector \((1,-1)\). The ideal component weight \(q^{\#\mathrm{components}}\) gives the opposite inequality for \(0<q<1\): the diagonal is \(q^2\) and the off-diagonal is \(q\). Failure for noninteger random-cluster weights is established. The application here isolates the same issue in equal-volume flat covers and extends it to the actual determinant at all positive masses. [Biskup’s random-cluster reflection-positivity counterexample](https://www.math.ucla.edu/~biskup/PDFs/private/1998-2001/Biskup-JSP98.pdf)

## Exact sign for the auxiliary determinant

For an eigenvalue \(\lambda\) of the transverse Laplacian, let \(\theta_\mu=\operatorname{arcosh}(1+\mu/2)\). The cycle formula \(\det(L_{C_l}+\mu I)=e^{l\theta_\mu}(1-e^{-l\theta_\mu})^2\) applies with \(\mu=\lambda+\epsilon\) or \(\lambda+\delta\). In the off-diagonal to diagonal weight ratio the extensive exponential factors cancel. The remaining ratio is

\[
\frac{Z(C_{4\ell}\mathbin{\square}H)}{Z(C_{2\ell}\mathbin{\square}H)^2}
=\prod_{\lambda\in\operatorname{spec}L_H}
\left[\frac{\coth(\ell\theta_{\lambda+\epsilon})}
{\coth(\ell\theta_{\lambda+\delta})}\right]^2 >1.
\]

Every factor is strictly greater than one because \(\coth\) decreases on positive arguments. Dividing the gluing matrix by its common diagonal leaves a negative eigenvalue \(1-\text{ratio}\). The sign is strict for all finite path lengths and every \(0<\epsilon<\delta\). Equality holds when the masses agree. At fixed positive masses the violation can become exponentially small in path length, consistent with the disappearance of the component penalty in that limit.

## How much must an additional weight change this test?

If all four weights are changed by factors in \([e^{-\eta},e^\eta]\), the off-diagonal divided by the geometric mean of the diagonals can fall by at most \(e^{-2\eta}\). Positivity therefore requires \(\eta\ge\tfrac12\log(\text{ratio})\). For the ideal \(q\) weight, this is \(\tfrac12\log(1/q)\). A factor that separates into a factor on each half multiplies the matrix by a positive diagonal congruence and cannot repair it at all. In the previous uniformly controlled small-mass limit, the log-ratio differs from \(\log(1/q)\) by a vanishing amount. Thus restoring this boundary positivity while keeping that limit requires a correction of diverging log size on these configurations as \(q\to0\).

This is a necessary positivity failure for the stated graph boundary space and weight. It does not rule out a physical Hilbert space with different admissible boundaries, or extra couplings between the geometry and the boundary whose weights do not approximate this component rule. It also does not infer a Lorentzian spacetime from the gluing construction.

The verifier builds both path matchings explicitly, checks their spectra independently of the cycle formula, and evaluates the normalized negative eigenvalue for graph ranks one through four and several mass pairs. Run `python analysis/toe_20261127_component_reflection_positivity.py`.
