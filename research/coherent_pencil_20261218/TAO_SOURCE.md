# A six-photon event-ready qutrit Bell source

An ideal construction for the resource in [BT2771](../../analysis/BT2767_BT2771_five_frontiers.md). The six remaining **rails** carry two photons. No data photon is measured. The model requires identical photons, lossless interferometers and delay lines, number resolving detectors, feedforward and vacuum monitoring. This is a calculation, not a hardware demonstration. Related work includes [Paesani et al.](https://arxiv.org/abs/2105.02748) and [Bhatti and Barz](https://arxiv.org/abs/2408.08473) on multiports and repeated photon subtraction. No priority or global efficiency optimum is claimed.

## Why six inputs

Start with n independent single photons and vacuum. In a fixed photon counting branch, passive linear optics transforms the occupied creation operators into linear forms. Extracting a detector monomial with n−2 photons leaves a quadratic in the n projected forms. Its symmetric coefficient matrix has rank at most n. A two-qutrit Bell state on disjoint rail triples has coefficient matrix proportional to $Z=X_2\otimes I_3$ with rank six. This gives a six-photon lower bound in this setting. The earlier [one-eighth theorem](QUTRIT_BOUND.md) used final data coincidences, which implement an additional projection.

## Protocol

1. Load one photon into each of six rails. Tap the same power fraction t from each rail. Interfere the tapped arms with the Tao complex Hadamard matrix $U_{jk}=\exp(2\pi i T_{jk}/3)/\sqrt6$ with T in tao_source.py. Record all six occupations. Stop on exactly four cumulative counts and reject overshoots. For repeated rounds use the same interferometer, retain the other rails coherently and combine counts by detector label.
2. From the four detected row labels r construct the symmetric hollow matrix M. Entry ij for distinct rails is the permanent of the four rows and the four columns other than i,j. In the code M omits the common 1/36 factor. The residual ket is proportional to $\frac12\sum M_{ij}a_i^\dagger a_j^\dagger|0\rangle$. Reject singular M.
3. Compute $M=L\,\mathrm{diag}(s)L^T$ by Takagi factorization. Apply the contraction $K=V\,\mathrm{diag}(\sqrt{s_{\min}/s_j})L^\dagger$, where $VV^T=Z$. This means a joint six-mode interferometer, individual attenuators with monitored dump ports, then another interferometer. Require zero dump counts. Route rails 1–3 and 4–6 to the two users only after this operation. Since $KMK^T=s_{\min}Z$, success leaves $(|00\rangle+|11\rangle+|22\rangle)/\sqrt3$.

## Exact count

All 126 four-count patterns are enumerated. The five spectral types below give squared singular values of the unnormalized M. The script checks six power sums of each Gram matrix in integer arithmetic over the cube roots of unity. It also verifies each successful optical filter numerically.

| Multiplicity | Spectrum grouped by degeneracy | Result |
|---:|---|---|
|6|576 × 5, 14400|filter|
|30|144 × 4, 576 × 2|filter|
|15|144 × 6|unitary|
|60|0 × 2, 36, 144 × 2, 324|reject|
|15|36 × 6|unitary|

The weights after filtering are $3s_{\min}^2/(36^2\prod n_j!)$. Before filtering replace the numerator by half the trace of the Gram matrix. The latter weights sum to 15, the number of surviving input pairs. The filtered sum is 9/2, giving **3/10 conditional on extracting exactly four photons**. A single stage succeeds with $15t^4(1-t)^2(3/10)$, maximized at $t=2/3$ with probability **8/81**. In the ideal weak-tap limit the chance of overshooting tends to zero if the number of rounds grows with total exposure tending to infinity. Uniform no-click attenuation depends only on the remaining photon number, and the detection annihilators commute. Consequently the distribution of the combined labels conditional on four extractions is the same as in one stage.

## Reliability and reproduction

Run python tao_source.py for the JSON. Use herald.py and modes_survey.py for the Walsh and Fourier controls. The fixed-stage filtered six-mode Fourier rate was 0.06584 versus 0.09877 with Tao. The search does not exhaust interferometers.

| Tap | Max rounds | Detector efficiency | Survival per round | Herald | Usable | Conditional fidelity |
|---:|---:|---:|---:|---:|---:|---:|
|0.05|100|1|1|0.28512|0.28512|1|
|0.005|1500|1|1|0.29850|0.29850|1|
|0.05|100|0.95|1|0.30410|0.23224|0.76369|
|0.05|100|0.95|0.998|0.31232|0.19966|0.63928|

rates propagates live photon number and observed count with trinomial probabilities for detected, retained and lost. Storage loss applies even in the stopping round. With uniform unobserved losses the remaining states are photon reductions of the same conditional two-photon state, since uniform losses commute through the passive networks. For detector efficiency e at filter dumps the no-click effect per photon is $(1-e)I+eK^\dagger K$. The three averaged weights for zero, one and two survivors at perfect dump efficiency are 1/2, 19/54 and 3/10. Missing photons are orthogonal to the target. The model excludes dark counts, input errors, nonuniform loss, mode mismatch and control latency. An increasing raw herald rate can signal deterioration.
