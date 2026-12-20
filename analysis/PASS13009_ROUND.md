# Pass 13009 — Three family vectors: the odd numbers in quark mixing become ordinary ones, and the same CP source can give a baryon asymmetry of the right size

Claude track. Scripts `analysis/toe_pass13009_*.py`, data `data/toe_pass13009_*.json`, test `tests/test_toe_pass13009.py`. Notation of Passes 13007 and 13008.

**Status in one line:** a simpler origin for the same charged-fermion model, with a strong statistical gain and no new exact prediction. Not a theory of everything.

## 1. S and A from three vectors

Use only three real family vectors v1, v2, v3, the columns of V, and no separate tensor:

    S = V V^T ,   A = alpha v1 x v2 ,   so   M_f = mu_f + V h_f V^T
    h_u = 1 ,   h_d = 1 + i alpha J3 ,   h_e = 3 + i alpha J3      (J3 rotates v1 into v2)

This needs V = S^(1/2) O with O orthogonal, so A = alpha sqrt(det S) S^(-1/2) o3 with a **unit vector o3**. The power 1/2 is fixed by the construction.

| | (u, c, t) components | largest / smallest |
|---|---|---|
| A | 0.00096, −0.0101, 0.242 | **251** |
| o3 | 0.783, −0.364, 0.505 | **2.2** |

alpha = 10.8 for down quarks; for charged leptons the ratio of the two terms is 3.6.

- Chance of so small a spread for independent random sizes of A: 0.7%; 5% if all five powers of S that were looked at had been allowed.
- **Simple vacuum:** the potential lambda |VᵀV − G0|² is renormalizable and stable for every matrix of scalar products G0. The problem of Pass 13008 disappears, with fewer fields. It does not select G0.
- All CP violation of the charged fermions sits in one 2 × 2 block (v1, v2).
- The number of parameters is unchanged (6 → alpha, two angles, three masses). What changes is that they are no longer strange.

**Is nature typical?** Two million draws: up masses given, o3 isotropic, alpha log-uniform in 1 to 100, mu log-uniform in 10⁻⁴ to 10⁻².

| | \|V_us\| | \|V_cb\| | \|V_ub\| | m_d/m_s | m_s/m_b |
|---|---|---|---|---|---|
| data | 0.225 | 0.046 | 0.0041 | 0.050 | 0.020 |
| median of draws | 0.167 | 0.081 | 0.0035 | 0.027 | 0.038 |
| percentile of data | 57 | 33 | 55 | 57 | 44 |

Fraction of draws with all five within a factor 1.3: **2.0·10⁻⁴**, against 9·10⁻⁶ for independent random sizes of A (22 times less) and 5·10⁻⁷ for an isotropic A (400 times less). So **the small quark mixings follow from the up-quark mass hierarchy plus ordinary numbers.** The general idea that hierarchical family factors with ordinary coefficients explain masses and mixings is old (Froggatt–Nielsen, wave-function overlaps); here the factors are fixed by the up masses. The comparison depends on the priors above.

## 2. The same CP source and the baryon asymmetry

> **Corrected by Pass 13010:** rate equations give smaller values. At x = 1 the best case is 1.2 and the median 0.3 of the observed asymmetry, and late decays of the right-handed neutrinos can dilute it unless they have an extra small coupling. The table below is too optimistic.

The partner couplings are family-universal and the neutrino matrix is taken real. Then Y⁺Y = x²·1 and the usual leptogenesis asymmetry from the decays of the heavy neutrino partners N is **exactly zero at leading order**.

The first correction: the electron partner, with mass x² v′/y_e ≈ 3·10¹⁶ x² GeV, is heavier than the N (about 10¹⁵ x² GeV) and drops out first. This leaves Y⁺Y = x²(1 + 2d |e><e|), d ≈ 0.04 at x = 1. The phase comes from the charged-lepton mixing, so **from the vector A, the source of the quark CP phase.**

Largest asymmetry over sign choices, in units of the observed one, for delta_CP near 190°–215°:

| coupling x | masses not close (> 35% apart) | two-zero neutrino point (m1 = 6 meV, section 3) |
|---|---|---|
| 0.6 | 0.24 | 0.15 |
| 1.0 | **5** | **3.2** |
| 1.5 | 54 | 35 |

So the size is right for x near 1, without tuned degeneracy. The standard route through right-handed neutrinos fell short by 48 (Pass 12982). Limits of this estimate:

- Strong washout is an approximate formula and no Boltzmann equations were solved. Expect a factor of several.
- Half of the decays go to the mirror side (included). [Babu et al., arXiv:2512.19833](https://arxiv.org/abs/2512.19833) point out that the two sides cancel when both sphaleron types act and both lepton numbers survive. Here the right-handed neutrino is a heavy Majorana particle (about 10⁷ GeV) that can erase its part. That leaves up to another factor 2. This was argued, not simulated.
- The top-mass prediction prefers x between 0.54 and 0.8 if all types share x. There the result is at or somewhat below the needed value.
- It needs a temperature near 10¹⁵ GeV, so parity breaks after inflation and domain walls must be removed by a small bias.
- The overall sign was not tracked.

## 3. The simplest neutrino matrix

Real symmetric, in the basis where S is diagonal, all patterns of zeros, matrix or inverse, both orderings:

- Three zeros: none works (best χ² 313).
- **Two zeros:** the best pattern has zero for (u,u) and one neighbour. χ² 0.3 with 4 numbers for 5. It gives **delta = 191° or 213°, masses 6.1, 10.6, 50.5 meV, sum 67 meV, m_bb below 2 meV**, normal ordering. This is close to the known two-zero textures of Frampton, Glashow and Marfatia.
- **Not evidence:** 4 of 12 random mixing matrices do as well or better (below 0.4). It is a target for data, not support.

## 4. Scale and group origin of the factor 3

- **The factor 3 itself does not run** above the partner masses, because couplings there are family-universal.
- **The overall constant does.** Equal constants at v′ give m_tau/m_b = 1.29 to 1.35 (needed 1.325). Equal constants at 3·10¹⁶ GeV give 0.99 to 1.04. So the relation must hold near v′, or down quarks and leptons have different couplings x by about 13%.
- **E6 directions:** hypercharge and B − L give 1 : 3 in size for down and lepton partners in the 16. Partners in the 10, where the E8 coupling of Pass 13007 gives A, have 1 : 3/2 (hypercharge), 1 : 0 (B − L) or 1 : 1. **So the E8 origin of A and the factor 3 of S do not fit together in their simplest forms.** For partners in the 16, A would need the direction 1/2 + T3R.
