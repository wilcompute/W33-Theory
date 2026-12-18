# Radiation instability in a path of interacting metrics

17 December 2026, following [shell cosmology](TOE_20261217_SHELL_COSMOLOGY.md). Run the toe_20261217_ scripts named below from analysis with Python, NumPy, SciPy, SymPy and mpmath. Run scalar_wave before gauge_check. Each writes a like-named JSON. The [other investigations](TOE_20261217_EXCHANGE_TESTS.md) include a laboratory fit.

The central result is a failure of the proposed linear cosmology. The two massive modes can be healthy on proportional de Sitter vacua and still have negative squared scalar speeds in a radiation background. Related concerns in bimetric theories are discussed by [Könnig](https://arxiv.org/abs/1503.07436). See also [path and star trigravity](https://arxiv.org/abs/1604.04285) and [proportional multimetric perturbations](https://arxiv.org/abs/1604.04354).

## Proportional test (helicity)

Use the notation of the previous report. Set mu=1 and use pure constant anchor energy. With a=(1,r,ru), link ratios x=(r,u), the kinetic weights for fractional tensor fluctuations are N_i a_i^2. Link stiffnesses are k_i a_i^4 x_i (3-2x_i). These follow by expanding e2(I-S) on opposite traceless logarithmic shears. Thus the massless direction is common. The two nonzero squared masses are eigenvalues of the two-row weighted incidence Gram matrix.

In fact both exceed y=3H^2 for 0<u<=1, stronger than the de Sitter Higuchi condition m^2>=2H^2. After subtracting yI, the second diagonal is r^2[4+9u(3-2u)] and the determinant is 4r/C times

    4r + 9u[-3+3u+5r-4ru] + 3r^2(3-2r)C[4+9u(3-2u)],   C=4+18u-9u^2.

The middle term is at least -27u(1-u). For r>=2/5 the last term is at least 48r^2>27/4. Otherwise use r^3 C=u(1-r)/(1-u) and 12(3-2r)(1-r)>27r(1-u)^2. Both cases give a positive determinant. This calculation uses the de Sitter representations only for proportional backgrounds.

For evolving links write n=l_child/l_parent. Shear and relative shift coefficients have respective signs set by 3-n-x and 3-2x. At high wave number the Einstein vector constraints lock each shift to the derivative of its spatial transverse displacement. The resulting link squared speed in anchor units is

    (l_parent/a_parent)^2 (3-n-x)(n+x)/(2x(3-2x))

at a_anchor=1. The script samples 501 u values per dilution rate -d log D/d log a=0,1.5,3,4. The sampled signs stay positive. Some speeds exceed the matter light speed. No conclusion about global causality or a UV completion follows.

## Scalar calculation (scalar_wave, gauge_check, radiation_path)

Represent radiation by P(X) proportional to X^2, X the timelike scalar gradient norm squared. Use one plane mode with fractional lapse A_i cos(kx), longitudinal shift b_i sin(kx), spatial metric entries a_i^2 exp(2 C_i cos(kx)) longitudinally and a_i^2 exp(2 D_i cos(kx)) transversely. The symbol D_i here is a perturbation. The background density remains D. The first gauge fixes C_0=D_0=0. The second fixes D_1=0 and C_0-D_0=0. The matter coordinate in the second gauge is delta phi/dot phi - D_0/H. Its action includes the fluctuating anchor volume.

The ADM extrinsic term for diagonal longitudinal and transverse expansion rates is proportional to -(2 K_x K_y+K_y^2). Spatial curvature after integrating by parts gives the term k^2(D_i^2+2 A_i D_i). The time-longitudinal square root has determinant nx and trace sqrt((n+x)^2 - x^2 (a_parent/l_parent)^2 (delta b)^2) at zero diagonal perturbation. These give the three blocks of raw(). Eliminate lapses and shifts by a Schur complement. Two transverse coordinates have zero velocity Hessian and a symmetric self-mixed block. Integrate their derivatives by parts, including background time derivatives, and eliminate them. For the surviving coordinates q the quadratic action is

    qdot^T K qdot + 2 qdot^T R q + q^T U q.

Cholesky-normalize K and test the eigenvalues of [d sym(R)/dt - U]/k^2 in that frame. The antisymmetric mixing divided by k must also become negligible. Finite-k values are diagnostics of this limit. At u=0.5 and k=10000 the eigenvalues are -1.897618, -0.340187 and 0.333332. The normalized skew norm falls from 0.682 to 0.00772 over two decades of k. Both gauges agree at all six common test points to within 1e-8. The second gauge is an invariance check using the same action.

The family e2 + alpha(e3-e4) of I-S leaves the Minkowski quadratic operator intact. Its elementary symmetric coefficients in S are (6+3 alpha,-3-2 alpha,1+alpha,0,-alpha). For P(x)=b0+3b1 x+3b2 x^2, Q(x)=b1+3b2 x+b4 x^3, solve

    Q(r)+r^3[9P(u)-4Q(u)/u]=0, y=-4r^2 Q(u)/u, D=y+12P(r).

All choices alpha=0,-1,3 develop negative scalar speeds. At u=1e-18 all three yield approximately (-15,-5/3,1/3). This is a formal high-density, high-frequency test. Large hidden curvatures or momenta can exceed an effective theory's cutoff.

## Why the sequence continues (link_symbol, path_limit)

Take positive weights on a path with a nonzero negative b1 on each edge, a single radiation source at the root, and the small-ratio dynamical branch. Set x_j=a_j/a_0. The leading balance of child Einstein and incoming interaction terms gives x_child proportional to x_parent^3/y. Since y grows like a_0^-4, exponents a_j proportional to a_0^p obey

    p_0=1, p_child=3 p_parent+2, p_j=2*3^j-1.

The lapse ratio divided by the scale ratio tends to c=p_child/p_parent. The child proper Hubble rate H_c=H_0/x_child then gives h=-dot H_c/H_c^2=3(1-1/c)/2.

Here is an independent reduced derivation holding the parent unperturbed and keeping only the incoming b1 source. In child time divide the action by a_child^3 H_c^2. Use E=C-D, v=dE/d log a_child, K=k^2/(a_child H_c)^2. Eliminating the shift gives a term -2(1+c)K s^2/(3c), s=dD/d log a_child-A. The lapse-dependent terms including this one are

    -[3+2(1+c)K/(3c)]s^2 - 2s[v+3(E+3D)/2+KD].

After eliminating s and integrating by parts, add the resulting positive square over the bracket to

    (3/2-h)(4ED+6D^2) -3vD -3(3-h)ED -9(3-h)D^2/2 -hKD^2.

Eliminate D. For the vE term the integration measure in log scale is proportional to a_child^3 H_c and K'=(2h-2)K. SymPy gives

    kinetic = 9c/[4K^2+6K(c+1)+27c] > 0
    speed_child^2 = -(2c-5)/(3c^2)
    speed_anchor^2 = p_child^2 speed_child^2 = -p_parent(p_parent+4)/3.

The last result is exact in this reduced limit. For the full coupled problem this is a conjectured asymptotic formula. Uniform control of the kinetic normalization and inter-link mixing in the joint limit remains to be proved.

As an independent numerical test, path_limit builds the entire coupled action for two through five metrics with unit weights. At y=10^6 and k=10^10, the five-metric calculation with 480 decimal digits internally gives the following values. Output is rounded to double precision.

| Parent exponent | Predicted squared speed | Full calculation |
|---|---:|---:|
| 1 | -5/3 | -1.666677 |
| 5 | -15 | -15.000136 |
| 17 | -119 | -119.001032 |
| 53 | -1007 | -1007.008328 |

The radiation mode approaches 1/3. The normalized skew norm is below 5e-12. The negative modes persist with fewer metrics. These calculations disfavor extending this particular weak-field model back to arbitrarily high densities with linear perturbation theory. They do not rule out every matter coupling, screening regime, interaction or branch.
