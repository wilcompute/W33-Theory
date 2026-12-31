# Quantum shape records: constructive quadratic repair and nonlinear leakage

This extends the fixed CP6+winding-ray obstruction in gravity.md, without
claiming that a Gaussian continuum comparator is the native information
system. Introduce six ordinary unbounded canonical coordinates and a positive
pure Gaussian covariance V. In the homogeneous frozen-coefficient DeWitt
kinetic K=p^T H p/2 (signature (5,1)), the unitary exp(-it K) supplies the
exact shear S=[I,tH;0,I]. Its means and covariance both evolve:
d'=Sd, V'=SVS^T. S preserves the canonical form J and purity VJV=J/4.
For equal-covariance displaced rays the squared overlap is
exp[-(d1-d2)^T V^-1(d1-d2)/4], unchanged under this simultaneous update.
So carrying covariance, rather than insisting that the winding tape and
CP ray have fixed shapes, repairs the quadratic comparator. This is
ordinary metaplectic evolution; it supplies unbounded coordinates and
does not establish the native constraint surface or positive gravitational
Hamiltonian. See Heller, Time-dependent approach to semiclassical dynamics,
JCP 62 (1975), 1544; doi:10.1063/1.430620.

## A new necessary shape level for nonlinear updates

For a Gaussian probability density with scalar quadrature variance
sigma^2, the Hilbert-space tangent to smooth pure Gaussian rays consists
of a polynomial of degree <=2 multiplying the Gaussian wave function.
At a centered state, a commuting cubic phase generator x^3 has orthogonal
residual x^3-3 sigma^2 x, whose norm squared is 6 sigma^6. The best smooth
Gaussian tracking near t=0 therefore has squared fidelity
1-6 sigma^6 t^2+o(t^2) under exp(-it x^3). Projection onto the linear phase
attains the leading coefficient. At sigma=1, t=.0002 the measured
infidelity/t² is 5.99998850. This is a local tangent result, not a
nonperturbative variational global optimizer.

The structurally relevant cubic kinetic term (q p²+p² q)/2 in canonical
units has amplitude -sqrt(3)/2 onto the third number state from vacuum;
all Gaussian tangent vectors occupy only levels 0,1,2. Hence the
unavoidable leading normal leakage coefficient is 3/4 for this term.
The calculation tests the polynomial action on Schwartz vectors; does
not require choosing a global self-adjoint extension of qp² or assert a
specific nonlinear Einstein quantization.

Even adding finitely many fixed polynomial phase moments generally does
not give an exact closed polynomial Lie algebra. For formal Weyl symbols
with [q,p]=i, the leading symbol of [q^a p^b,p³]/i is
3a q^(a-1)p^(b+2); with q³ it is -3b q^(a+2)p^(b-1).
Starting from q³, alternate as needed to retain nonzero coefficient,
giving successive degrees 4,5,... indefinitely. Quantum lower-degree
corrections cannot cancel the leading symbol. This agrees with the
continuous-variable polynomial-control mechanism of Lloyd and Braunstein
(arXiv:quant-ph/9810082). An increasing shape hierarchy, an exact
infinite-dimensional representation, or a controlled truncation is
needed for this comparator; not a no-go for all finite-dimensional
quantum-gravity approximations.

150 random positive pure Gaussian covariances, quadrature shear
symplectic/purity residual 1.15e-15, squared-overlap residual 5.56e-17;
seven cubic phase quadratures; exact third-number-state action and
15 successive degree checks. Run: OPENBLAS_NUM_THREADS=1 python shape.py.
