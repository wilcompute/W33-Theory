## Frozen contrast and continuous model construction

The calibration is against the [joint photon witnesses](../../joint_spectra_and_compact_gauge_clock/photon/README.md),
which reused the four deeper L6 archived chains from [the original five-probe run](../../forward_link_clock_and_scale/loop/README.md).
No Pass 12795/12796 data are used: they belong to distinct Hamiltonians.
The fixed contrast is trained exclusively on that prior four-seed run. Use a
50% diagonal shrinkage of its coarse-block covariance, choose the direction
proportional to the inverse shrunk covariance times the difference
of the archived all-outside [1.10,1.70] and single v=1.365393347 predictions,
then normalize so their projections are respectively 1 and 0.
Archived and new data use the same pilot subtraction and earlier
E-residual transform. New simulations use independent seeds, no post-hoc
optimization of this contrast, and distinct tree-depth projections are
not pooled to estimate an error bar.

Treat each whole Markov chain as one independent unit; 12 stored
consecutive blocks of 165 draws are not 12 independent chains. The
different hot/cold starts and first/second-half drifts are diagnostic
only, not convergence certificates. The t intervals assume chain means
approximately normal (and usable equilibrated chain estimates), and do not
account for asymptotic projection/systematic errors even if statistical
coverage were exact.

For the constructive continuous spectrum, write the latent matrix
density in each speed interval as A A^T / (upper-lower), with four latent
rows E and three dressed residuals. At every speed map the B row to v E.
An interval becomes a delta function only when both endpoints are equal;
the gap-only and inside-band models contain no such intervals.
Earlier bin averaging acts as a positive rescaling of the atom weight.
Fit the 60 means, two electric localizers and the frozen contrast simultaneously within a
Bonferroni corridor of chain-based t intervals, with half the error budget
for the two localizers, a quarter for the frozen direction, and a quarter for the 60 entries. When fitting both
projection series, retain each of their separate uncertainties and widen
the common corridor by Bonferroni over both sets of 63 entries. This is a
compatibility check, not a fit pooling assumption or a demonstration that
projection effects vanish. Bands of the finite-dimensional witness
family are fixed rather than adaptively scanned. A continuous gap witness
has exactly no weight in [1.10,1.70]; an alternate witness pins a
v=1.4 atom with >40% of the first-lag electric power, surrounded by
out-of-band continuous weight. Failing to find a model numerically cannot
exclude its spectral class. For a primary reference on matrix moment
methods, see [Abbott–Jay–Oare](https://arxiv.org/abs/2508.01377).
