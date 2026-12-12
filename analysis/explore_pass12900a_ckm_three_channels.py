r"""Pass 12900a (step 2) -- class-B CKM with all three singlet channels at the U(1)^2 selection level.
Charges: 1_23 replaces family 2 by 3 in Q_a L_b R_c ({1,3,3}), 1_31 replaces 3 by 1 ({1,1,2}), 1_12 replaces 1 by 2 ({2,2,3})
(the orientation is fixed by the computed 1_23 entries M33(v1), M31(v3), M13(v3) of 12897b and the neutral cubic 1_12 1_23 1_31).
Entry M_ac with L-family b uses the Higgs doublet family b.  The parallel 'common shear obstruction' (e3aa8f33e): with 1_23 only,
each correction shares its Higgs family with the zeroth entry in its row/column, so up and down get the same shear and the CKM is
suppressed by mass ratios.  Test: (i) Higgs labels of all channels, (ii) which channels put a different Higgs family into a row or
column (mixed entries -> non-common shear for non-aligned h^u, h^d), (iii) random-coefficient CKM scaling with eps,
(iv) a natural fit: observed high-scale mass ratios and CKM with |c| in [1/3, 3] and eps <= 0.3.
U(1)^2 only: the 1_12 / 1_31 cover tensors are not computed (type-2 lift); the 1_23 cover tensor fills all its allowed entries."""
import json, os, itertools
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def entries(multiset):
    out = set()
    for a, b, c in itertools.permutations(multiset): out.add((a, c, b))       # (row Q, column R, Higgs/L family)
    return sorted(out)
CH = {'tree': entries((0, 1, 2)), '1_23': entries((0, 2, 2)), '1_31': entries((0, 0, 1)), '1_12': entries((1, 1, 2))}
patterns = {'P1': [(0, 1), (1, 2), (2, 0)], 'P2': [(0, 2), (1, 0), (2, 1)]}
res = dict(channel_entries={k: [f'M{a+1}{c+1}(v{b+1})' for a, c, b in v] for k, v in CH.items()})
# (ii) for each pattern: Higgs families per row and per column including the channels
def higgs_sets(pat, chans):
    tree = [(a, c, b) for a, c, b in CH['tree'] if (a, c) in pat]
    allent = tree + [e for ch in chans for e in CH[ch]]
    rows = {a: sorted({b for a_, c, b in allent if a_ == a}) for a in range(3)}
    cols = {c: sorted({b for a, c_, b in allent if c_ == c}) for c in range(3)}
    return tree, rows, cols
res['row_col_higgs'] = {}
for pn, pat in patterns.items():
    for chans in (['1_23'], ['1_23', '1_31', '1_12']):
        tree, rows, cols = higgs_sets(pat, chans)
        res['row_col_higgs'][f'{pn}:{"+".join(chans)}'] = dict(tree=[f'M{a+1}{c+1}(v{b+1})' for a, c, b in tree],
            rows_single_higgs=all(len(v) == 1 for v in rows.values()) or None,
            mixed_entries=sorted({f'M{a+1}{c+1}' for ch in chans for a, c, b in CH[ch] for a2, c2, b2 in tree if (a, c) == (a2, c2) and b != b2}))
def mass_mat(pat, Y, h, chans):
    M = np.zeros((3, 3), complex)
    for a, c, b in CH['tree']:
        if (a, c) in pat: M[a, c] += Y['tree'][(a, c, b)] * h[b]
    for ch in chans:
        for e in CH[ch]: M[e[0], e[1]] += Y[ch][e] * h[e[2]]
    return M
def ckm_of(Mu, Md):
    Uu, su, _ = np.linalg.svd(Mu); Ud, sd, _ = np.linalg.svd(Md)
    ou, od = np.argsort(su), np.argsort(sd)
    V = Uu[:, ou].conj().T @ Ud[:, od]
    return np.abs(V), su[ou], sd[od]
rng = np.random.default_rng(12900)
def rc(n=None): z = rng.normal(size=n) + 1j * rng.normal(size=n); return z / np.abs(z) * rng.uniform(0.5, 2, n)
scan = {}
for pn, pat in patterns.items():
    for chans in (['1_23'], ['1_23', '1_31', '1_12']):
        for eps in (0.3, 0.1, 0.03):
            Vus = []; Vcb = []
            for t in range(400):
                Y = {'tree': {e: rc() for e in CH['tree']}}
                for ch in ('1_23', '1_31', '1_12'): Y[ch] = {e: eps * rc() for e in CH[ch]}
                hu, hd = rc(3), rc(3)
                V, su, sd = ckm_of(mass_mat(pat, Y, hu, chans), mass_mat(pat, Y, hd, chans))
                Vus.append(V[0, 1]); Vcb.append(V[1, 2])
            scan[f'{pn}:{"+".join(chans)}:eps={eps}'] = dict(median_Vus=float(np.median(Vus)), median_Vcb=float(np.median(Vcb)))
res['random_scan'] = scan
# (iv) natural fit to high-scale ratios (approx. at ~1e16 GeV) and CKM magnitudes
mu_t = np.array([2.7e-6, 1.4e-3, 1.0]); md_t = np.array([5.5e-4, 1.1e-2, 1.0])
ck_t = dict(us=0.225, cb=0.041, ub=0.0037)
def fit(pat, chans, eps_max, seed):
    r = np.random.default_rng(seed)
    ents = [e for e in CH['tree'] if (e[0], e[1]) in pat]; corr = [(ch, e) for ch in chans for e in CH[ch]]
    n = 2 * len(ents) + 2 * len(corr) + 12 + len(chans)
    def unpack(x):
        i = 0; Y = {'tree': {}}
        for e in ents: Y['tree'][e] = np.exp(x[i]) * np.exp(1j * x[i + 1]); i += 2
        epsv = {}
        for k, ch in enumerate(chans): epsv[ch] = eps_max / (1 + np.exp(-x[n - len(chans) + k]))
        for ch in chans: Y[ch] = {}
        for ch, e in corr: Y[ch][e] = epsv[ch] * 3 * np.exp(-x[i] ** 2) * np.exp(1j * x[i + 1]); i += 2   # |c| in (0, 3] eps: channels may switch off
        hu = x[i:i + 3] * np.exp(1j * x[i + 3:i + 6]); hd = x[i + 6:i + 9] * np.exp(1j * x[i + 9:i + 12])
        return Y, hu, hd
    def resid(x):
        Y, hu, hd = unpack(x)
        if any(abs(v) > 3 or abs(v) < 1 / 3 for v in Y['tree'].values()):
            pen = sum(max(0, abs(np.log(abs(v)) / np.log(3)) - 1) for v in Y['tree'].values())
        else: pen = 0.0
        V, su, sd = ckm_of(mass_mat(pat, Y, hu, chans), mass_mat(pat, Y, hd, chans))
        su = su / su[2]; sd = sd / sd[2]
        return np.concatenate([np.log(np.maximum(su[:2], 1e-12) / mu_t[:2]), np.log(np.maximum(sd[:2], 1e-12) / md_t[:2]),
                               np.log(np.maximum([V[0, 1], V[1, 2], V[0, 2]], 1e-12) / np.array(list(ck_t.values()))), [10 * pen]])
    best = None
    for k in range(30):
        x0 = r.normal(size=n)
        try: sol = least_squares(resid, x0, max_nfev=1500)
        except Exception: continue
        if best is None or sol.cost < best.cost: best = sol
    return float(2 * best.cost), best, resid(best.x)
fits = {}
for pn, pat in patterns.items():
    for chans in (['1_23'], ['1_23', '1_31', '1_12']):
        for eps_max in (0.3,):
            chi2, sol, rr = fit(pat, chans, eps_max, 1)
            fits[f'{pn}:{"+".join(chans)}:eps<={eps_max}'] = dict(chi2=chi2, log_residuals=dict(zip(
                ['mu/mt', 'mc/mt', 'md/mb', 'ms/mb', 'Vus', 'Vcb', 'Vub', 'tree_bound'], [round(float(v), 3) for v in rr])))
            print(pn, chans, eps_max, round(chi2, 4), flush=True)
res['natural_fits'] = fits
res['note'] = 'correction coefficients |c| in (0,3] times eps (can switch off), tree couplings softly bounded in [1/3,3]; Higgs vectors free'
print(json.dumps({k: v for k, v in res.items()}, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12900a_ckm_three_channels.json'), 'w'), indent=1, default=str)
