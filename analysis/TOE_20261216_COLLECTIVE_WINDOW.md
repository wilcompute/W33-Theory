# A non-Euclidean dipole response with all pair readings positive

The [original charge calculation](TOE_20261215_LOCAL_SIGN_AND_COLLECTIVE_RESPONSE.md) found a negative collective direction in each of 31 symmetry classes. Some classes also have a negative link. Here we change the model explicitly to separate these effects. Keep the diagonal of the sixth-order regular charge matrix D fixed. Multiply **each nonzero off-diagonal pair independently** by any factor in [0.91, 0.95], maintaining symmetry. Call the result K.

**Result.** Across all 596,160 matchings every distinct regular dipole has strictly positive response, while every matching has one fixed neutral integer charge with strictly negative response over the whole box. The largest absolute charge used is nine. The quantifiers matter. Each representative needs just one vector for all independent choices. Although unequal factors break graph symmetry, relabeling transports the entire box, so the proof still covers all matchings.

## Integer check

Write L and U for the archived entry bounds in units of the common scale divided by ten to the eighteenth. For each regular pair the verifier checks

$$100(L_{ii}+L_{jj})>190U_{ij}.$$

A missing entry is zero. For the collective witness q, all nonzero cross products on links are nonpositive. Define

$$A=\sum_i U_{ii}q_i^2,\qquad B=2\sum_{i<j} L_{ij} q_i q_j.$$

The test is $100A+91B<0$. The search uses a generalized eigenvector on the neutral subspace, rounds to integer charges and restores neutrality by largest fractional remainders. The checker uses integer arithmetic and rational comparisons only. It reuses the earlier matrix enclosures. It does not derive them again.

At the common nominal cross factor 0.93, this result also survives independent multiplicative errors of up to 1% on **both** the diagonal and the nonzero off-diagonal entries. For the negative witness, use the largest diagonal multiplier and smallest cross multiplier. Their effective ratio is $0.93(0.99/1.01)>0.91$. For the dipoles the adverse ratio is $0.93(1.01/0.99)<0.95$.

## Why a distance interpretation fails

Let $d_{ij}=K_{ii}+K_{jj}-2K_{ij}$. If these positive readings were squared Euclidean distances between positions $x_i$, then every neutral q would satisfy

$$\sum_{i,j} q_i q_j d_{ij}=-2\Vert\sum_i q_i x_i\Vert^2\le0.$$

Expanding the actual readings gives $-2q^\top Kq>0$ for the stored witness. This excludes **every** Euclidean dimension, even though no individual reading is negative. The sign follows by expanding a square. No physical distance interpretation is assumed. The multiplier range was selected after exploring the matrices. The statement is a robustness result about a modified coefficient, with no experimental calibration or claim about the sign of the complete energy.

## Replay

From the analysis directory, run the first command for a standard-library check of the stored witnesses. The second command regenerates the witnesses using NumPy and SciPy.

```bash
python toe_20261216_verify_window.py
python toe_20261216_collective_window.py
```

[Integer charge vectors and exact sufficient bounds](toe_20261216_collective_window_results.json)
