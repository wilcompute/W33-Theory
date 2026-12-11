r"""Pass 12852d -- joint test of the topological lepton predictions against NuFIT 6.1 (Nov 2025, www.nu-fit.org; please cite
JHEP 12 (2024) 216 [arXiv:2410.05380] and NuFIT 6.1).  Uses the published 2-D projection Delta chi^2(sin^2 th23, delta_CP)
for normal ordering, without (TBoff) and with (TByes) the tabulated SK/IceCube atmospheric chi^2.
Predictions: (A) icosahedral 3-fold-axis misalignment |U_tau3|^2 = 5/9 -> sin^2 th23 = 1 - 5/(9 c13^2);
(B) golden-ratio GR1 with charged-lepton corrections -> cos delta from the sum rule (theta12, theta13 at NuFIT central values).
Report Delta chi^2 at the joint point (both signs of delta), along the GR1 sum-rule curve delta(th23), and along A's line.
Usage: python explore_pass12852d_nufit_joint.py TBoff-NO.txt.xz TByes-NO.txt.xz   (extracts the T23/DCP table into data/)."""
import sys, os, json, lzma, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def section(fn, header):
    out = []; on = False
    for l in lzma.open(fn, 'rt'):
        if l.startswith('#'):
            on = l.startswith('# ' + header); continue
        if on and l.strip(): out.append([float(x) for x in l.split()])
    return np.array(out)
tabs = {}
for tag, fn in (('TBoff', sys.argv[1]), ('TByes', sys.argv[2])):
    t = section(fn, 'T23/DCP projection'); tabs[tag] = t
    t1 = section(fn, 'T12 projection'); t3 = section(fn, 'T13 projection')
    tabs[tag + '_t12'] = t1; tabs[tag + '_t13'] = t3
json.dump({k: v.tolist() for k, v in tabs.items() if '_' not in k}, open(os.path.join(ROOT, 'data', 'nufit61_NO_T23_DCP_projection.json'), 'w'))
def grid(t):
    s = np.unique(t[:, 0]); d = np.unique(t[:, 1]); Z = np.full((len(s), len(d)), np.nan)
    si = {v: i for i, v in enumerate(s)}; di = {v: i for i, v in enumerate(d)}
    for a, b, c in t: Z[si[a], di[b]] = c
    return s, d, Z
from scipy.interpolate import RegularGridInterpolator
from scipy.stats import chi2
res = {'source': 'NuFIT 6.1 (www.nu-fit.org), JHEP 12 (2024) 216', 'ordering': 'NO'}
phi = (1 + 5 ** 0.5) / 2
for tag in ('TBoff', 'TByes'):
    s, d, Z = grid(tabs[tag]); f = RegularGridInterpolator((s, d), Z)
    b12 = tabs[tag + '_t12']; b13 = tabs[tag + '_t13']
    s12 = float(b12[np.argmin(b12[:, 1]), 0]); s13 = float(b13[np.argmin(b13[:, 1]), 0])
    s23A = 1 - (5 / 9) / (1 - s13)
    def cosd(s23, s12nu):
        t23 = math.sqrt(s23 / (1 - s23)); th12 = math.asin(math.sqrt(s12))
        return (t23 * s12 + s13 * (1 - s12) / t23 - s12nu * (t23 + s13 / t23)) / (math.sin(2 * th12) * math.sqrt(s13))
    s12nu = 1 / (1 + phi ** 2)
    cdA = cosd(s23A, s12nu); dA = math.degrees(math.acos(cdA))
    r = dict(min_table=float(np.nanmin(Z)), s12_best=s12, s13_best=s13, s23_pred=round(s23A, 4), delta_pred_deg=[round(dA, 1), round(-dA, 1)])
    r['dchi2_joint'] = {str(round(x, 1)): round(float(f([s23A, x])[0]), 3) for x in (dA, -dA)}
    dmin = min(r['dchi2_joint'].values())
    r['joint_p_value_2dof'] = float(chi2.sf(dmin, 2)); r['joint_sigma_2dof'] = float(abs(__import__('scipy').stats.norm.isf(chi2.sf(dmin, 2) / 2)))
    # GR1 sum-rule curve: minimise over th23 (1 dof)
    curve = []
    for s23 in np.linspace(max(s.min(), 0.36), min(s.max(), 0.66), 301):
        c = cosd(s23, s12nu)
        if abs(c) <= 1:
            dd = math.degrees(math.acos(c)); vp, vm = float(f([s23, dd])[0]), float(f([s23, -dd])[0]); curve.append((min(vp, vm), s23, dd if vp <= vm else -dd))
    best = min(curve); r['GR1_sum_rule_curve_min'] = dict(dchi2=round(best[0], 3), s23=round(best[1], 4), delta_deg=round(best[2], 1),
                                                          sigma_1dof=round(float(math.sqrt(max(best[0], 0))), 2))
    # A alone (line sin^2 th23 = s23A, minimise over delta)
    lineA = min(float(f([s23A, x])[0]) for x in np.linspace(-180, 180, 721))
    r['A_alone_min_over_delta'] = dict(dchi2=round(lineA, 3), sigma_1dof=round(math.sqrt(max(lineA, 0)), 2))
    res[tag] = r
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12852d_nufit_joint.json'), 'w'), indent=1)
