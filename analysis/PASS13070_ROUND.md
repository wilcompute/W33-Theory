# Pass 13070: conjugacy lemma with an explicit element; analytic O(a^2) closure of the lattice bracket; delta_CP test with Hyper-K; ALP paragraph in the draft

Scripts: `analysis/toe_pass13070.py`, data `data/toe_pass13070.json`.

## 1. Lemma (conjugacy)
The shortest word in the qutrit Clifford generators that conjugates the wall group <D, S, C, J> onto G162/centre is **V = F Q^-1** (F the discrete Fourier matrix, Q = diag(w^(j^2))). With Pass 13066: the E6 wall group equals the family group up to this change of family basis.

## 2. Analytic O(a^2) closure
Write the lattice symbol as d(k) = k + eps k^3, with eps proportional to a^2. The Jacobi sum of the bracket built from d is exactly zero at order eps^0. At first order it is **-3 eps (a-b)(a-c)(b-c)(a+b+c)**, value 36 eps at (1,2,3). So the violation is O(a^2) and vanishes in the continuum, matching the measured factor of 4 per grid doubling (Pass 13068).

## 3. delta_CP test
The prediction is 180 deg with a theory spread of 15-20 deg (3% dimension-5 term). Hyper-Kamiokande projects 7.2 deg resolution at 180 deg after 10 years ([arXiv:1705.00306](https://arxiv.org/abs/1705.00306)). A measured phase more than about 35 deg from 180 deg excludes the model at about 2 sigma. NuFIT 6.0's best fit, 212 deg, is 32 deg away: Hyper-K can decide.

## 4. Draft
Added:
- the ALP paragraph (neutral under the anomalous U(1)s, initial field 1e-3 to 1e-1 M_P, thermalisation, photon coupling);
- the delta_CP test;
- the explicit conjugating element.

Not done: a de Sitter construction native to the hexagonal geometry.
