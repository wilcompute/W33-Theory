# First combined diagonal and off-diagonal tests of the nonsplit connection

All filenames below use prefix toe_20261218_. Starting with TOE_20261218_SMOOTH_AND_PHOTONIC.md, run blowdown_data.py, flag_sources.py, diagonal_flag.py, then offdiag_flag.py. The first imports the previous exact pencil. The second generates the sample archive. These tests do not compute physical Yukawa coefficients.

## Connection evaluation

Use the Hilbert-Burch linear syzygies of the anticanonical cubic map on the blown-up plane. The three contractions with x have a common kernel line recovering u, normalized to u0=1 off its exceptional chart. Implicit differentiation supplies the tangent Jacobian. Across 9000 sampled complete-intersection points the maximum inverse-map discrepancy was 1.52e-14.

For the fixed alpha, the top-coefficient matrix A(x) contracts a vector of jets into the four surviving Laurent classes. At each sample recover z with A(x) z = p(u)/lambda^2, where xpol(u)=lambda x and p is the earlier corrected polynomial lift. The maximum scaled residual was 1.90e-13. Linearity of the descent then evaluates D(p) from the four cochains y_j alpha - dbar Phi_j. This pointwise linear solve evaluates the descent without differentiating the pseudoinverse. Use the simultaneous cutoff correction for gamma. The factor (||u||/|lambda|)^3 converts the 23 coefficient to the reference Hermitian frame for 3(Hx-h)+Hy with h the plane class. Use unit x,y representatives for 3Hx-2Hy. These are reference frames on the cover, not a solved physical metric.

## What was fitted

On the previous chamber metric before volume refinement, use six real moment functions and diagonal logarithmic corrections with sum zero. Include the three positive norm sources from entries 12,23,13 with weights r,s,rs after constant diagonal rescaling. If their current volume means are a,b,c then solve

    ar + crs = -mu_1
    bs + crs =  mu_3.

The target means use the prior chamber slopes divided by volume in repository conventions. Raw sampled curvature means (.0483,.0992,-.1476) are far larger than the slopes. Both the reference means and integral of each Laplacian term are explicitly recentered using topology on the training partition. Integral agreement is imposed, not an accuracy estimate.

Six projected iterations lowered the norm of the training moment residual from .30361 to .0000194. Held-out root mean squares changed from (2.321,2.790,2.885) to (1.948,2.456,2.886). The held-out 23 norm source was .000691 compared to .000479 in training. Only 239 of 9000 points had appreciable 23 support and the final effective sample counts for the three sources were approximately 516,35,11. Rare patches dominate. The third component has not improved.

## Independent variation

Perturb all chart cutoffs by combinations of chi(1-chi)(2chi-1)^k. This changes beta by an exact form and changes gamma by the corresponding triangular correction. Fit one through six complex coefficients minimizing the combined 23 and 13 norm at fixed diagonal metric. This probes a small family of complex gauge variations. The held-out energy ratios are .779, .471, .386, .389, .446, .433. The six-column value is the full trial result. The three-column minimum is exploratory since the validation data were inspected.

The large reduction shows that the reference representatives are far from stationary even in this restricted family. A joint nonlinear metric solve, off-diagonal residual control, refined volume weights, independent harmonic matter metrics and better annular sampling remain necessary. See [the physical Yukawa computation](https://arxiv.org/abs/2402.01615) for the normalization problem.

## Reproduction correction

The preceding push included older helper versions for several rank tests. The current change restores the verified integer projector and frame checks, aligns module and C++ kernel filenames, initializes the determinant workspace and exposes the optional seven.py matrix return. A clean Linux replay matched the existing five, rank27, schlafli_transport, cartan and metric JSON files byte for byte. The higher degree exploratory searches were not repeated in this replay.
