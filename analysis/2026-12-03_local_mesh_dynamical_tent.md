# Local displacement, dynamical Regge matter, and spectral mixing

## Exact displacement identity on a variable mesh

Let \(S_i(\phi_i,\phi_{i+1};\ell_i)\) be the Euclidean principal function of the scalar oscillator on a segment of length \(\ell_i\), with mass \(m\) and fixed endpoints. Its \(2\times2\) Hessian has diagonal \(m\coth(m\ell_i)\) and off-diagonal \(-m\,\mathrm{csch}(m\ell_i)\). At \(m=0\) these entries are \(1/\ell_i\) and \(-1/\ell_i\). Write \(v_L^i,v_R^i\) for the endpoint velocities. The endpoint derivatives are \((-v_L^i,v_R^i)\), and \(\partial_{\ell_i} S_i=-E_i\), where \(2E_i=v^2-m^2\phi^2\) at either endpoint. For a fixed-boundary displacement \(\xi\), set

\[
\delta\ell_i=\xi_{i+1}-\xi_i,\qquad
\delta\phi_i=\tfrac12\xi_i(v_R^{i-1}+v_L^i).
\]

At each moving vertex the field variation contributes \(\xi_i(E_{i-1}-E_i)\) and the two length variations contribute its negative. This proves the identity on the full open set of positive lengths. The massless unit-spacing limit recovers the centered generator of the previous quartic calculation. Using that generator off the background gave fourth-order defects \(0.704\)–\(0.714\) in the test cases. The variable-length generator reduces them below \(3\times10^{-11}\) at the same finite-difference resolution. The direct Ward residual is below \(9\times10^{-16}\).

The field-dependent generators have a nonzero field commutator even though their length shifts commute. Their exact action symmetry implies \(C^T K+KC=0\) for the resulting field matrix \(C\) and assembled Hessian \(K\). The replay checks this identity to \(3\times10^{-10}\) by differencing the generator. The Mehler normalization \([m/(2\pi\sinh(m\ell))]^{1/2}\), with its Brownian limit at zero mass, also composes exactly under Gaussian elimination. These results cover a single segment chain or a separated massive mode. The mass-dependent generator leaves the existence of a spatially local 4D FCC realization open. [Perfect discretization and path integrals](https://arxiv.org/abs/1101.4775) · [Previous quartic calculation](2026-12-03_quartic_pachner_corner_curved_photon.md)

For a nearest-neighbor spatial chain, the separated-mode completion gives a concrete range obstruction. Set \(\lambda(k)=M^2+2\kappa(1-\cos k)\) and use the exact cross-time block \(B(k)=-\sqrt{\lambda(k)}/\sinh(\ell\sqrt{\lambda(k)})\). The apparent zero of \(\lambda\) is removable because the function is even in \(\sqrt\lambda\). The nearest poles occur at \(k=\pm i\gamma\) modulo \(2\pi\), where \(\cosh\gamma=1+[M^2+(\pi/\ell)^2]/(2\kappa)\). For \(\kappa,\ell>0\) the poles have nonzero residue, ruling out any finite spatial stencil for this particular endpoint-only completion. Shifting the Fourier contour past the first pole and stopping below the second gives the leading coefficient \(-\pi^2 e^{-\gamma n}/(\kappa\ell^3\sinh\gamma)\) at positive separation \(n\), with an exponentially smaller remainder. Quadrature at \(n=10\) agrees with the residue estimate to \(6.5\times10^{-5}\) relative. The parallel Regge hierarchy instead supplies a lower bound on exact matching range across a fixed physical fraction of a refined edge. Both constrain exact finite stencils, with separate mechanisms and different physical scope. [Parallel Regge range calculation](rocky_toe_replays/strong_index_worldsheet_regge_range/regge_hierarchy_range.md)

## Scalar correction around a 4D Pachner cycle

Rational lifts of seven moment-curve points in \(\mathbb R^4\) produced seven distinct regular triangulations. Their strict \(3\leftrightarrow3\) transitions include a closed seven-move path. The code assembles each signed correction on just the six vertices of the changed circuit and verifies, over the rationals, that its rank is one and it vanishes on all affine samples. Embedded back into the seven-vertex boundary space, the seven signed corrections sum to zero entry by entry. This follows because each correction equals the oriented stiffness jump. All seven vertices are extreme, so this test changes neither the scalar integration variables nor their measure. The certificate establishes composable scalar transport around this cycle. A path with interior vertex elimination would also have to account for its Schur complement and Gaussian determinant. [Related 4D Regge investigation](https://arxiv.org/abs/1404.5288)

## Null-cap inverse and packet scaling

The outer-cap symplectic term couples its area and boost. In an explicit finite-dimensional comparison, tie the cap boost to the corner boost \(p\) and put the cap area in the chart \(\mu_C=aq+bz_2\). With area–shear mixing \(c\) and radiative coefficient \(r\), the modified radiative inverse entry is \(-1/[r-cb/(1+a)]\) on the nonsingular chart. Cap mixing can therefore change a finite-width bracket. For a constant background shear \(m\), the linearized focusing equation gives \(A(V)=\cos(\nu V)\), \(\nu=m/\sqrt2\), and a compact interior perturbation has cap-area kernel proportional to \(m\cos(\nu(1-2V))\), up to the area–shear sign convention. Smearing each of two smooth kernels against \(L^2\)-normalized packets of width \(h\) gives \(O(\sqrt h)\), so the finite-rank correction is \(O(h)\). Relative to an inverse-width contact term it is \(O(h^2)\). The numerical ratio drops by approximately sixteen each time the width is quartered. The comparison assumes the stated boost tie and smooth interior support. The full constraint reduction and possible corner-supported contributions remain open. [Null symplectic form and focusing equations](https://arxiv.org/html/2611.34924v2#A1) · [Related quantum null gravity construction](https://arxiv.org/html/2611.40520v1)

## Lorentzian Regge tent with a dynamical scalar

On an eight-simplex tent with fixed boundary intervals, couple the length equations to the massless affine scalar action
\[
S_\phi=\tfrac12\sum_{\sigma} V_\sigma
(\partial\phi_\sigma)^T G_\sigma^{-1}(\partial\phi_\sigma).
\]
The apices have scalar value one and the four equatorial vertices have value zero. At each trial geometry the replay solves the scalar equation and uses the on-shell length derivative of its action. The equivalence to the partial derivative at a stationary scalar removes the need to differentiate the scalar solver. Real Lorentzian angles are continued from the flat tent using the integrated angle derivatives. The reflection and tetrahedral symmetries reduce the coarse optimization to two squared-length shifts, and all six individual interior length equations are checked afterward.

At couplings \(0.005,\ 0.02,\ 0.05\), the joint coarse residual is below \(10^{-13}\), with maximum angle changes about \(0.00784,\ 0.03119,\ 0.07707\), respectively. This gives a curved coarse solution without prescribing a hinge source. At \(0.05\) the shifts are \((0.02059,-0.01296)\) and the interior scalar is \(3.0754\). Subdivision into 40 simplices preserves the stationary affine field at the stellar lift and produces length residual norms \(0.1995,\ 0.7865,\ 1.9116\). At the smallest coupling, a five-parameter search reduces the norm across length orbits from \(0.1995\) to \(7.60\times10^{-4}\) in the narrower box and \(4.13\times10^{-4}\) in the wider box. The search falls short of stationary refinement and does not exclude solutions outside the searched region or family.

Reevaluating the solutions with 14-point quadrature in place of the six-point production rule leaves all three coarse residuals below \(6\times10^{-15}\). The norm of all individual refined length equations at the best candidate agrees with the reported orbit norm to \(2\times10^{-16}\).

The parallel two-flip/link calculation gives an independent obstruction to replacing local responses with a uniform collective coefficient. It proves a microscopic geometric law and exhibits residual nonuniformity across link blocks. The dynamical-scalar test supplies a bulk example where a coarse stationary configuration and a stationary refined scalar still leave a refined length source. [Parallel collective-curvature report](TOE_20261203_COLLECTIVE_CURVATURE_GLOBAL.md)

## Spin-one photon tempering

Three native off-RK projector runs used the exact reference full-path refresh at the hottest rung, 24 rungs on \(L=6\) and 32 on \(L=8\). The minimum neighboring swap acceptances were \(0.470,\ 0.503,\ 0.354\), with \(93,\ 93,\ 78\) hot-path redraws, respectively. There were zero traced round trips in all three runs. The two \(L=6\) seeds give filter upper slacks of \(-0.0358\) and \(-0.00435\), versus \(+0.00776\) at \(L=8\). The respective correlated-block standard errors are \(0.00765,\ 0.00355,\ 0.00991\). The resulting finite-projection data leave mixing bias unbounded and do not resolve spectral concentration or width. Neighboring swap acceptance alone is too weak a diagnostic here.

The incoming commit af02647f7 uses whole-time plaquette heat baths to bypass the rare excursion to a hot rung. It recovers broad finite-speed weight through \(L=8\) with better hot/cold agreement and an exact \(L=2\) comparison. Its moment errors still admit countermodels to spectral narrowing. It also studies strong toron topology, winding switches, and an explicit extra scalar mode on a covariantly exchanging FLRW background. [Parallel research packet](rocky_toe_replays/strong_index_worldsheet_regge_range/README.md)

To regenerate the raw runs, compile the C++ source below with C++17 and include the sibling spin-one source directory. Set REPTEMP_REFRESH=1, then pass the argument rows below. Run the Python diagnostic on the combined output.

    6 21000 12000 4 20 .02 .22701767 4 11 24 2217
    6 21000 12000 4 20 .02 .22701767 4 11 24 3391
    8 17000 10000 4 20 .02 .22701767 4 11 32 3157

[Reptation method](https://arxiv.org/abs/cond-mat/9808213) · [Parallel tempering report](rocky_toe_replays/reptation_native_gap_expanding_recoil/reptation.md) · [C++ sampler](rocky_toe_replays/reptation_native_gap_expanding_recoil/reptation_tempering.cpp)

## Parallel Standard Model checks

Pass 12787 finds that charge-one \(\Delta_R\) Higgses the code-sector symmetry at \(v_R\). Pass 12788 corrects the scale ordering of the proposed QCD filter. Confinement happens below the range in which the code sector is active, so it cannot implement that filter in the relevant phase. The present Lorentzian test uses an uncharged scalar and leaves the candidate gauge and matter couplings to be worked out. [Pass 12787](PASS12787_ROUND.md) · [Pass 12788](PASS12788_ROUND.md)

## Replays

- [Local Ward, Pachner, and null-cap script](toe_20261203_local_mesh_pachner_cap.py) · [Certificate](../data/toe_20261203_local_mesh_pachner_cap.json)
- [Dynamical scalar tent script](toe_20261203_dynamical_scalar_tent.py) · [Certificate](../data/toe_20261203_dynamical_scalar_tent.json)
- [Photon window diagnostic](toe_20261203_tempered_photon_diagnostics.py) · [Native output](../data/toe_20261203_tempered_photon_full_refresh.txt) · [Certificate](../data/toe_20261203_tempered_photon_diagnostics.json)
