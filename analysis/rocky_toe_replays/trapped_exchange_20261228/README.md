# What can early entanglement tell us about geometry?

The most direct link to the parallel work is an inverse experiment. In a family of quiet spin networks, longitudinal fields let us read out the weighted graph Laplacian from one-site impurities. This measures a spatial quadratic form. Its connection to gravitational dynamics still needs a separate argument. See [gravity](GRAVITY.md) for the nonlinear brackets, capacity and collapse tests.

Run `python verify.py` here with Python 3, NumPy and SymPy. On Linux add `--full` for eight compiled evolutions with g++ C++17. Run `python independent.py` separately for the iterated mass solve. Values in JSON are computed, dimensionless and subject to floating point tolerances. No observational data are used.

## Reading the other line of work

* [13115](../../PASS13115_ROUND.md) and [13116](../../PASS13116_ROUND.md) concern identifiability from spectral weights, with genericity and locality qualifications. A unique product state for given weights would still leave the choice of weights open. A finite blank register also limits irreversible-looking records. Our probes use fresh preparations.
* [13117](../../PASS13117_ROUND.md) explains near ties using a product-state tangent. [13118](../../PASS13118_ROUND.md) counts constraints for generic independent links. A reversible history encoding and the finite pantry experiments there address how records can accumulate. They do not determine the couplings.
* [13119](../../PASS13119_ROUND.md) correctly separates identical links from independent ones. [13120](../../PASS13120_ROUND.md) withdraws selection by the quietest uniform state and embeds random choices in a static history. A history with a clock and prepared dice has input weights. Our test conditions on a chosen state and uses the response of its records. It does not select that state or its clock.

## A two-colour correction to a possible extrapolation

For spinor (1,z), the transition vector to the orthogonal spinor is proportional to
$u(z)=(1-z^2,i(1+z^2),-2z)$. Quiet means all double flips vanish. On any bipartite graph with two real symmetric exchange matrices A and B, assign spinors z and w by colour. Only two equations remain, $u(z)^T A u(w)=u(z)^T B u(w)=0$. Each has bidegree (2,2) on the product of projective lines. Proper intersection gives **eight ordered solutions with multiplicity** by the intersection pairing. Every complex root is a physical spinor, including infinity. Generic distinctness and lack of uniform roots follow from the exact square-free resultant and diagonal gcd example in `two_laws.py`. The example also excludes a third specific tensor in this two-colour ansatz. Neither this argument nor the numerical uniform scan rules out more general patterns. Directed nonsymmetric couplings need a consistent orientation from one colour to the other.

For just one symmetric tensor, one equation remains in two variables. This explains continuous families on the square and cube in 13120. Nonzero edge rescaling preserves the equations.

## A graph inferred from records

Use Pauli matrices and a simple graph. Choose equatorial product spinors $(1,e^{iφ_i})/√2$ and Hamiltonian

$$H=Σ_{i<j} a_{ij}(X_i X_j+Y_i Y_j+\cos(φ_j-φ_i)Z_i Z_j)+Σ_i h_i Z_i.$$

The anisotropy is fixed during each evolution. Define oriented currents $J_{ij}=a_{ij}\sin(φ_j-φ_i)$, divergence $D_i=Σ_jJ_{ij}$, and $L$ the Laplacian with weights $J_{ij}^2$. For records use $R=Σ_i(1-\mathrm{tr}\,ρ_i^2)$, which fixes all normalization factors. Then

$$\mathrm{Var}(H)=D^TD+h^Th,\qquad C(h)=\lim_{t→0} R(t)/t^4=4(D^TLD+h^TLh).$$

**Proof.** At the initial point the double-flip numerator is $a[-2(z_i^2+z_j^2)+4\cos(φ_j-φ_i)z_i z_j]$, zero on every bond. Single flips have amplitudes $h_i-iD_i$ in the basis with orthogonal ket $(1,-z_i)/√2$, giving the variance. The product trajectory matching the singles has $\dot z_i/z_i=2(D_i+i h_i)$. In a rotating product frame following this trajectory, single flips from the vacuum cancel by construction. The derivative of the double-flip matrix element has modulus $2|J_{ij}|\,|(D_i-D_j)+i(h_i-h_j)|$ by differentiating the numerator and dividing by 4. Derivatives of normalizations and phases multiply zero. Integrating gives half this modulus times $t^2$ in the double-flip amplitude. No higher flips are sourced at this order. Each double excitation contributes twice its probability at each of two sites to leading linear entropy. Summing proves the claim.

With no fields, zero quartic coefficient forces D constant on each component of nonzero current. Its sum there vanishes by antisymmetry, so D vanishes and the state is an eigenstate. There is no intermediate sixth-order case in this family. For a six-cycle of pitch π/3 and unit couplings, cutting a single bond changes C from zero to 9/2. Changing instead a single ZZ coefficient by 1/5 gives quadratic coefficient 4/25. See `records.py` for full matrix evolution and six disordered controls. The stationary current condition has prior art in [Gerken et al.](https://arxiv.org/abs/2310.13158) and [arXiv:2612.27165](https://arxiv.org/abs/2612.27165). The response calculation here needs no priority assumption.

**Inverse experiment.** With unit field vectors,

$$J_{ij}^2=[C(e_i)+C(e_j)-C(0)-C(e_i+e_j)]/8.$$

No Hamiltonian fit, edge controls or balance assumption enter this inversion. In `tomography.py`, a five-site sparse example gives maximum absolute error about 1.01e-8 over ten pairs, two absent. We average opposite fields (global spin flip times conjugation reverses time and h), then extrapolate at 0.001 and 0.0005. An independent edge-control variant perturbs a balanced current by x. The even response divided by 4 after subtracting $Σ_e x_e^2(B^TBx)_e^2$ is $x^TB^TLBx$ for incidence B. Polarization and a pseudoinverse recover L since B spans the zero-sum space on a connected graph.

Limits include unknown signs, invisible zero-current bonds, assumed calibration and very small signals. A uniform field shift is invisible to C. Division by $t^4$ amplifies noise. The simulated errors are numerical and say nothing about experimental precision.

## From conductance to volume

An embedded diffusive limit with energy $∫ K^{ij}∂_i h∂_j h\,d^dx$ would identify $K=√{\det g}\,g^{-1}$ if it is a metric Dirichlet energy. Thus $√{\det g}=(\det K)^{1/(d-2)}$ for d>2. In d=2 the scale drops out and pure metric form requires determinant one. A graph alone supplies neither coordinates nor the continuum limit.

A **different** input is a normalized step covariance $D=g^{-1}$. Here the volume density is $(\det D)^{-1/2}$. For independent identically distributed displacements X with finite second moments, the squared parallelepiped spanned by $X_i-X_0$ for i=1 through d has mean $(d+1)!\det D$. Expand the square of the determinant of the independent rows (1,X). Each permutation paired with the second gives the determinant of their second moment matrix, whose Schur complement is D. Complementary minors of this same moment matrix give the adjugate of D. This handles drift and arbitrary positive definite covariances. Singular D gives no inverse. `geometry.py` checks rational examples in dimensions 1–5 and ordered classical shears with scaling (determinants 11/4 and 7/2 for mixtures with identity). This does not define joint measurements of incompatible quantum observables.

## Exceptional frame control

In the complex 27 use $N=\det A+\det B+\det C-\mathrm{tr}(ABC)$. Act by $(UAV^†,VBW^†,WCU^†)$ with three SU(3) matrices, preserving both norm and N. The seed F stacks (M,2M,3M)/√14, where $M=Σ_i x_i(0.8 E_{i+1,i+2}-0.6 E_{i+2,i+1})$ cyclically. It is isometric and $N(Fx)=18(0.8^3-0.6^3)x_1x_2x_3/14^{3/2}$ by the traceless cube identity. No spectator block is added.

Take three real rotations in U and one imaginary traceless diagonal in V. For tangents J compute $H=(1-FF^†)J$, $Q_{ab}=H_a^† H_b$. The real trace metric divided by three has minimum eigenvalue 0.22544. Curvatures $Q_{ab}-Q_{ba}$ have scalar complex commutant numerically. Yet acting on the pulled-back cubic gives a nonzero derivative at (1,2,3). So ambient invariance does not give a parallel cubic for this projected connection. The metric is positive definite here. Neither Lorentz signature nor coupled field equations follow from this orbit test.
