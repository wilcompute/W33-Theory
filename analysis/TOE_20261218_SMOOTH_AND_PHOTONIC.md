# Smooth transgression, an invariant cubic rank and a nine-mode experiment

## From the jet primitive to a smooth upper triangular correction

Use the notation of toe_20261217_arrow_forms, arrow_pair and jet_primitive. Work first upstairs. Let T be the top Laurent cocycle with A,B and eta its successive primitives. Write L for the bilinear equation and G for the Fermat equation on y. The descent satisfies

    delta A = LT,   delta B = GT,   delta eta = GA-LB.

For each j project y_j T onto the terms with every y exponent negative, obtaining R_j. In toe_20261218_smooth_lift the pole-free-index homotopy constructs U,V,W and psi_j with

    y_j T - R_j = delta U
    y_j A - L U - A(R_j) = delta V
    y_j B - G U - B(R_j) = delta W
    y_j eta - eta(R_j) = delta psi_j + G V - L W.

The four checks run on all eight basis columns exactly. The four psi lists have 54,58,61,61 terms. Restricting to the complete intersection removes G and L. For the partition rho_i proportional to |y_i|^16, a one-cochain maps to the sum of eta_ij times (rho_i dbar rho_j - rho_j dbar rho_i) over i<j. The coboundary of a zero-cochain maps to dbar of its rho-weighted mean. The checked pole orders make these products smooth, including across the coordinate hyperplanes.

Let alpha denote the original form, Phi_j the partition mean of psi_j, and D the descended form construction for degree -5 in y. Consequently

    y_j alpha = D(R_j) + dbar Phi_j.

In a neighborhood of each blown-up point take the polynomial jets J_j and cutoff chi from arrow_pair. Write f=sum chi J_j y_j with the sum also over disjoint patches. Then beta=dbar f off the exceptional divisors. The earlier six corrected syzygies p satisfy b.p=0, with b the four coefficients of L, and match sum J_j R_j through the required jet order. Interpret p as coefficients of the four surviving degree -5 Laurent terms. The algorithm for D is linear over holomorphic base functions, with fixed y homotopies. Thus off the exceptional locus a (1,3) entry in the triangular matrix of (0,1)-forms is

    gamma = f alpha - D(p) - dbar(sum chi J_j Phi_j).

It obeys dbar gamma = -alpha wedge beta. Near a center chi is identically one and gamma reduces to D(sum J_j R_j - p). The coefficient difference vanishes to order at least five by E12. After pulling back it divides by the fifth exceptional factor in the target frame. This also follows termwise for the descent with L, whose coefficients vanish to first order in the exceptional variable before stripping their own factor. Hence the apparent pole in this expression is removable. For invariant input forms one may average the solution over the finite quotient group. No uniqueness is claimed.

toe_20261218_lift_check tests the b.p syzygy numerically and samples alpha, beta and the cutoff derivative contribution to the correction at 30 patch points. The last column in samples measures the magnitude of that contribution alone. The sampling does not integrate a matter metric or check a nonlinear Hermitian Yang-Mills equation. The smooth argument uses the cochain and jet identities above.

## What survives a change of kinetic metric

For the 8+8+2 fields at the chosen compatible pair and zero third arrow the cubic superpotential Hessian has off-diagonal Jacobian block of rank two. The full Hessian has rank four and nullity fourteen in this truncation before D terms, gauge quotient or higher corrections. The check is exact over the cyclotomic field. Invertible kinetic whitening preserves rank but changes the nonzero singular values. The rank is not a physical quark count. Actual normalized couplings still require stable bundle and Ricci-flat metrics and harmonic matter representatives. Compare [Constantin et al.](https://arxiv.org/abs/2402.01615).

## Optical simulator

toe_20261218_photonic_gap compiles a nine-mode discrete Fourier transform into adjacent two-mode unitaries and diagonal phases by Givens elimination. The JSON contains the mesh in application order. Apply its inverse after the spectral phase mask. The experiment probes one axis of the separable model in toe_20261217_spectroscopy. Prepare an equal superposition of Fourier modes zero and three and analyze their difference. With dimensionless nearest-neighbor amplitude epsilon and unit three-step hopping the relative eigenvalue is 3 epsilon. At t=167 times 2 pi/3 the ideal dark-port probability is sin^2(3 epsilon t/2).

| epsilon | ideal probability | mean at 0.03 rad | central 95 percent of trials |
|---|---:|---:|---:|
| 0 | 0 | .00346 | .000056 to .01547 |
| .001 | .25091 | .25397 | .15583 to .35814 |

For each positive noise setting the script samples 500 independent Gaussian phase perturbations of the gates and mask. Preparation, analysis, loss, detector noise and time calibration are idealized. The phase mask programs the assumed dispersion. This tests readout feasibility in simulation, without a hardware run or a microscopic derivation of the hopping rates.
