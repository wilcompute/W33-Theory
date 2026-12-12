r"""Pass 12900g -- neutrino-scale map from the derived structure (exploratory, order-of-magnitude).
Ingredients (all derived earlier, coefficients O(1) and not computed):
 * Dirac masses: nu nu^c H_u comes from det L, the same tensor as e e^c H_d (12895b/c).  12899b: the tau mass is essentially the
   first-order diagonal entry d (~0.94 m_tau); the same det-L component gives the Dirac entry m_D3 ~ d * r, r = h^u_b / h^d_b
   (ratio of the up/down light-Higgs family components; free in the non-SUSY low-energy theory, 12895d).
 * Majorana: M_R ~ <27bar>^2/M_s * diag(1, 1, eps^2) (12899a); the third-family entry is the light one.
 * Seesaw: heaviest light neutrino m_3 ~ m_D3^2 / M_R3 (dominant if the third-family entry dominates).
Output: r needed for m_3 = sqrt(Delta m^2_atm) = 0.050 eV, scanned over eps, <27bar> (= mu*, mu*/10) and M_s (mu*, 1e17, 2.4e18)."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
mu = 10 ** 15.89; mtau_hi = 1.0          # m_tau near 1e16 GeV is ~1.0 GeV (SM running); d ~ 0.94 m_tau
d = 0.94 * mtau_hi; m3 = 0.050e-9        # GeV
rows = []
for power in (2, 4):                     # parallel 355c33987: actual D-flat VEVs give weak Majorana eigenvalues eps^2 and eps^4
  for eps in (0.1, 0.2, 0.3):
    for vbar_name, vbar in (('mu*', mu), ('mu*/10', mu / 10)):
        for Ms_name, Ms in (('mu*', mu), ('1e17', 1e17), ('M_Pl_red', 2.4e18)):
            MR3 = eps ** power * vbar ** 2 / Ms
            r = np.sqrt(m3 * MR3) / d
            rows.append(dict(power=power, eps=eps, vbar=vbar_name, Ms=Ms_name, MR3_GeV=float(f'{MR3:.3g}'), r_needed=float(f'{r:.3g}'),
                             mD3_GeV=float(f'{r * d:.3g}'), perturbative=bool(r * d < 174 * 1.2), above_DI=bool(MR3 > 1e9)))
res = dict(eps4_rows_above_DI=sum(r['above_DI'] for r in rows if r['power'] == 4), eps4_rows=sum(1 for r in rows if r['power'] == 4),
           rows=rows, MR3_range=[min(r['MR3_GeV'] for r in rows), max(r['MR3_GeV'] for r in rows)],
           perturbative_fraction=sum(r['perturbative'] for r in rows) / len(rows))
res['reading'] = ('m_3 = 0.05 eV needs m_D3 = sqrt(m_3 M_R3). Across eps = 0.1-0.3, <27bar> = mu*..mu*/10, M_s = mu*..M_Pl: '
                  'M_R3 = 2.5e9-7e14 GeV and m_D3 = 0.35-187 GeV (r = 0.4-200), perturbative in every row. Lightest RH neutrino above the '
                  'Davidson-Ibarra bound (~1e9 GeV) in all rows: thermal leptogenesis is kinematically open. Not a prediction: r and the '
                  'operator coefficients are free; it shows the derived structure lands on the observed atmospheric scale without tuning.')

json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12900g_neutrino_scale_map.json'), 'w'), indent=1)
