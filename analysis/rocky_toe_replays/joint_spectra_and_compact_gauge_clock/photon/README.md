# Joint positive matrix spectral tests on the L6 five-probe control

Inputs are the four short and four longer projection seeds from the existing
[worldsheet loop study](../../forward_link_clock_and_scale/loop/README.md),
not the separate Pass 12795 Hamiltonian. We retain every upper-triangular
entry of each of the four lag matrices, 60 observations in one fit. The
held-out E subtraction was trained on the short run, so only the longer
run is held out. The B subtraction is pilot-fixed for both runs.

## Exact constraints of the fitted model

At ground-state projection, each speed atom is a positive semidefinite real
matrix and bin averaging multiplies it by a common positive scalar. The
change-of-basis to E, B and three dressed residuals is a congruence. The jump
definition and signed later insertion imply the exact amplitude relation
B = v E within each spectral atom, where v = omega/q. This includes the
cross constraints E-B, B-B, and B-residual. Write the matrix each speed
contributes at the first measured lag as F F^T. The B row of F is v times
the E row. Later lags multiply F F^T by exp[-j(0.45)v]. A rank-four factor
allows an arbitrary PSD atom on the four independent components; by
zeroing selected residual rows, one can constrain their support without
restricting all of E and B to the same band. These are existence witnesses,
not optimized exclusion bounds from a positive semidefinite solver.

The entries were normalized by the larger of the independent-chain SE and
the pooled coarse-block SE. The four chain means alone give a rank-at-most
three 60-dimensional covariance estimator, while the 24 / 20 coarse
blocks give rank at most 23 / 19 and are not independent-chain replicates.
The companion calculations using a regularized covariance are descriptive
and their costs are not chi-square probabilities. The stated corridor sizes
are maximum simultaneous componentwise discrepancies in marginal-SE units,
not simultaneous confidence or significance. Finite projection remains an
unquantified systematic.

## Result

On the short replay, the last gradient autocorrelation central value is
negative by 2.100158823 marginal SE, so a corridor below this cannot admit
*any* positive model. A single common line at v=1.4, a fully in-band
model, and a fully out-of-band model all attain this exact model-independent
floor to numerical precision. Retaining the full cross data does not break
the degeneracy on this ensemble.

The longer replay has a distinction:

| Model | Worst marginal discrepancy, units of SE |
|---|---:|
| Finite grid, no support constraint | 2.1912 |
| All probes' spectrum excludes [1.15,1.65] | 2.1841 |
| All probes' spectrum excludes the wider [1.10,1.70] | 2.2069 |
| All probes' spectrum lies in [1.15,1.65] | 2.8169 |
| Only dressed residuals exclude [1.15,1.65] | 2.1815 |
| Only dressed residuals lie in [1.15,1.65] | 2.8133 |
| Single line at v=1.4 | 3.2968 |
| Single line at v=1.365393347 | 3.2914 |
| Single line at any v >= 0 (necessary lower bound) | >=3.23219 |

Finite-search witness quality can vary with the grid or start. Numerical
upper bounds need not preserve the ordering of the true optima.

The all-speed single-line lower bound is analytic (up to replaying the stated
inputs and elementary arithmetic). Let L/U be the central +/- k SE limits,
G the gradient residual, and indices 0/3 the earliest/latest lag. For a
single speed, two necessary conditions are

    v >= sqrt(L_BB(0)/U_EE(0)),
    L_BG(3) <= exp(-1.35 v) U_BG(0).

At k=3.232199282, both meet at v=1.365393347; decreasing k increases the
first bound and decreases the second bound on v wherever the bounds are
positive and defined. The general interval check in single_envelope.py
recovers precisely that pair. This distinguishes a strictly common
single-frequency *model* descriptively after the longer projection. It
does not exclude one physical pole plus additional spectral weight, show a
narrow pole, or say that the data have resolved a photon. A joint positive
model with zero target-band weight explains the data more closely than
any single-line model in this metric. This is a supplied cubic hard spin-1
control, not dynamics derived from W33.

## Reproduction

In this directory, with NumPy and SciPy:

    python joint.py ../../forward_link_clock_and_scale/loop --saved /tmp/loop_joint.npz
    python single_envelope.py /tmp/loop_joint.npz

The archived JSON contains PSD factors and the observation intervals for a fast
inspection of the minimax witnesses without rerunning the optimizer:

    python verify_witnesses.py witnesses.json

The fitted matrix atom factors, source transformation, and lag weights can
be audited separately. The broader matrix moment analysis background is
[Abbott, Jay, and Oare, 2025](https://arxiv.org/abs/2508.01377).
