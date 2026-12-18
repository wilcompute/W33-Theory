# Exchange ordering, the actual slope chamber and a two-scale failure

17 December 2026, base e0cdb5dd4. See [the code and nonlinear tests](TOE_20261217_WARD_CODE.md). Use Python, NumPy and SciPy, plus the existing scripts' dependencies including NetworkX. Each suffix below identifies a toe_20261217_ script and matching JSON. Windows handled the port and chamber experiments. The server handled induced gravity, code calculations and nonlinear dynamics.

## Can the bright band select tetrahedral qubit order?

The original one-particle exchange Hamiltonian is constant on its 80-dimensional kernel. A quadratic Hamiltonian with no bright-dark coupling cannot select any dark spinor. We therefore test a specified hybridization, not an inevitable consequence of hopping.

Use the eigenvalue-2 site eigenspace (dimension 24) and an orthonormal basis U from the [exchange model](TOE_20261217_TETRA_GRAVITY.md). At each of 40 sites project its four incident clique indicators by U transpose. At each of 40 cliques project its four site indicators. Polar-normalize the resulting four columns to form P_v. For each incidence take a unit spinor z, shared by both ends, and its symmetric square (z0^2,sqrt(2)z0 z1,z1^2). The four rows at each vertex form S_v. These are classical coupling parameters with a spin-one form factor. They are not four independent dark qubits stored in one doublet.

Consider a gapped fermionic block Hamiltonian with diagonal blocks +I and -I and off-diagonal hopping W. Filling the negative band gives a variable energy -tr sqrt(I+WW*) up to rectangular constants, by singular-value decomposition. Test either the concatenated blocks W=[P_v S_v]_v in one shared band or independent blocks in separate bands. The extra mediators, gap and filling are assumptions.

For independent bands each S_v has squared norm four. Concavity makes the minimum occur at S_v* S_v=(4/3)I. A tight four-vector frame in three dimensions has a one-dimensional complementary projector of constant diagonal 1/4. Hence every off-diagonal overlap has magnitude 1/3. For the symmetric squares this means squared spinor overlaps 1/3, giving the regular Bloch tetrahedron. Conversely the tetrahedron attains equality. This derives the local ordering preference from the trial hybridization.

For the shared band the target instead is WW*=(320/24)I. bright_order and port_phase illustrate how optimizing geometry before the coupling phases can mislead. At fixed initial phase convention the tetrahedron had energy excess .21516. Eight phase optimizations at fixed shape reached values of order 1e-6. port_exact obtains an exact phase convention from the left null vector of the four coherent rows. It gives S S*=(4I-J)/3 where J is all ones. The same matching colors work at every vertex.

There is an exact degeneracy. Both sums over v of P_v P_v* and P_v J P_v* equal (320/24)I. To verify analytically let B be site-clique incidence. Then BB*=A+4I, U*BB*U=6I and UU*=(A+4I-16J_40/40)/6. Before polar normalization the four-column Gram has constant diagonal and constant off-diagonal at every vertex of each type, by these formulas and the unique clique through adjacent sites. Its inverse square root is a linear combination of I and J. The sums of the unnormalized outer products are scalar since each column occurs four times. The sums of the outer products of column sums are scalar by the same incidence identity. Normalization preserves this property, and traces fix both constants.

Consequently both the tetrahedron and all identical rows (Gram J) minimize the collective energy. Numerical Frobenius residuals are 6.29e-14 and 6.34e-14. The aligned state costs 27.7206 more in the independent model. Any strictly positive admixture of the independent energy forces local tetrahedra at a joint global minimum since a common minimizer exists. A microscopic origin of that admixture and a consistent realization of the shared spinor variables remain open.

## Geometric computation in the nonsplit chamber

chamber_galerkin and chamber_moments now use the actual six Kähler coordinates from chamber_charges, not equal hyperplane polarizations. Recover the invariant Picard basis and line labels from explore_pass12882a_balanced_tianyau_bundles. On each cubic surface represent the chamber as a positive combination of H and two twisted cubic classes H plus or minus an invariant root. For each twisted cubic class D locate a three-line divisor in 2H-D and use the three quadrics through it. After removing the fixed divisor these give the blowdown map. The pullback Fubini-Study forms computed away from the base curves are independent of the local scalar used to remove that divisor.

Sample 18000 points by the previous mixed Crofton routine. Fit five damped corrections to the volume equation using projective moment products and check positivity on the sample. The last 4500 points are excluded from the least-squares fits, although the positivity safeguard checks all points. Their mean absolute relative volume error fell from .29021 to .26052. This is a coarse chamber metric.

Use all three actual line classes in the extension flag. Fit the contraction of each curvature to its training mean, weighted by the approximate volume. The higher trial space includes invariant real and imaginary products of off-diagonal moment functions. These are trial columns, not necessarily linearly independent.

| RMS fluctuation | Line 1 | Line 2 | Line 3 |
|---|---:|---:|---:|
| Before | 1.938 | 2.726 | 1.119 |
| 8 columns | 1.376 | 2.067 | 1.034 |
| 36 columns | 1.324 | 1.988 | .990 |
| 190 columns | 1.211 | 1.807 | .908 |

The estimated means (.0190,.0077,-.0268) are too noisy even to infer the small slope signs. Use the exact intersection slopes instead. Fitting the mean is necessary for a line metric and does not impose zero curvature on each factor. In the chamber the full connection must include the off-diagonal extension. In the convention where the degree loss for a holomorphic subbundle is the integrated squared second fundamental form divided by 2 pi, the two flag losses are epsilon and 2 epsilon. Thus if b_ij are the corresponding nonnegative integrated block norms in those units, b12+b13=epsilon and b23+b13=2 epsilon. A diagonal approximation alone cannot solve the bundle equation. No physical three-family Yukawas follow from the present fit.

## Can the winding scale generate both constants?

induced_circle uses the 24 matter-only stationary examples in [the previous scan](TOE_20261217_TREE_AND_METRIC.md). Separate the zero-winding local terms and retain only the finite circle contribution. Compare [Kehagias, Partouche and de Vaulchier](https://arxiv.org/abs/1912.09939). This restricted calculation assumes minimal real scalars, periodic neutral Dirac fields and a fixed twist pi. No graviton loop, local Einstein term, bare cosmological term or nonminimal scalar coupling is included.

Let x=2 pi m R, r the fermion mass ratio, N the Dirac count. Write F_j for the sum of exp(-nx)/n^j times (1+nx) for j=3 or (1+nx+(nx)^2/3) for j=5. The one-loop vacuum energy and reduced Planck coefficient have the forms B/R^4 and C/R^2. With the Euclidean Einstein term -M^2 R_curv/2,

    B = 3 [13 zeta(5)-80 F5(x)+4N F5(rx)]/(64 pi^6)
    C = [(-4 zeta(3)+80 F3(x))/6+N F3(rx)/3]/(16 pi^4).

The curvature weights are 1/6 for a real minimal scalar and -4(1/6-1/4)=1/3 for a Dirac fermion including statistics. The charged sum is 32-48(3/4)=-4 at winding power three. The script independently integrates the first proper-time winding. At the old density-calibrated radii, the finite contribution gives reduced Planck masses only .448 to 2.108 meV.

More importantly, an entirely induced Einstein term changes the radius extremum equation. In Planck units the potential is B/C^2. Its log slope at the old extrema ranges from 12.12 to 21.79. Re-solving B'C-2BC'=0 for positive C on .08<=x<=20 gives 24 positive local minima in the sample. Their B/C^2 values range from 1.1565 to 74.47 against a fiducial 7.16e-121. The common dimensionful scale cancels. Varying it cannot fix this mismatch. These extrema test the potential only. A healthy radion kinetic term and a controlled curvature expansion have not been established at such large energies. This rules out the proposed numerical matching for those examples, not induced gravity in general.
