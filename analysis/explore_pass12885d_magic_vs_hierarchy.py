r"""Pass 12885d (own idea I1) -- does the flavour hierarchy cost the Yukawa its magic?

Holomorphic Yukawa = eps (12884f) = Aharonov state = encoded strange state, mana log(5/3) (12884i), in the qutrit basis
where the geometric Z3 is the shift X (A = S X S^-1, S = diag(1,-1,1), eps -> -eps).  Kaehler metrics are diagonal in
the Z3 character (= Fourier) basis, K_i = sum_rho k_i[rho] |f_rho><f_rho| per family slot.  Physical tensor
Y_phys = eps(K1^-1/2 ., K2^-1/2 ., K3^-1/2 .).  Class-A masses (single Higgs family) are the singular values of
D_Q (eps.v) D_R with D_X = diag_i k_i[rho_i(X)]^-1/2 (rho_i(X) = s_i - b_X).  Scan random Kaehler spectra, record
(mana of the normalised Y_phys, m2/m3), and ask what magic survives at the observed m_c/m_t ~ 1/280, m_s/m_b ~ 1/52."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
import importlib.util
spec = importlib.util.spec_from_file_location('m', os.path.join(HERE, 'explore_pass12884i_aharonov_yukawa_magic.py'))
src = open(os.path.join(HERE, 'explore_pass12884i_aharonov_yukawa_magic.py')).read().split("eps = np.zeros(27, complex)")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12884i_aharonov_yukawa_magic.py')}; exec(src, g)
mana, Xs = g['mana'], g['X']
w = np.exp(2j * np.pi / 3)
eps = np.zeros((3, 3, 3))
for a, b, c in itertools.permutations(range(3)):
    eps[a, b, c] = 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
F = np.array([[w ** (-r * j) for j in range(3)] for r in range(3)]) / np.sqrt(3)     # rows: eigenvectors f_rho of X
for r in range(3): assert np.allclose(Xs @ F[r], w ** r * F[r]) or np.allclose(Xs @ F[r], w ** (-r) * F[r])
def phys_state(k):
    Ms = [F.conj().T @ np.diag(1 / np.sqrt(k[i])) @ F for i in range(3)]
    T = np.einsum('abc,ia,jb,kc->ijk', eps, Ms[0], Ms[1], Ms[2]).reshape(27)
    return T / np.linalg.norm(T)
def masses(k, s=(0, 0, 2), b=(1, 0, 2), higgs=2):
    rho = lambda i, X: (s[i] - b['QLR'.index(X)]) % 3
    DQ = np.diag([k[i][rho(i, 'Q')] ** -0.5 for i in range(3)]); DR = np.diag([k[i][rho(i, 'R')] ** -0.5 for i in range(3)])
    v = np.zeros(3); v[higgs] = 1
    A = np.einsum('abc,b->ac', eps, v)
    sv = np.sort(np.linalg.svd(DQ @ A @ DR, compute_uv=False)); return sv
rng = np.random.default_rng(12885)
rows = []
for spread in np.linspace(0, 14, 29):
    for _ in range(40):
        k = [np.exp(rng.uniform(-spread / 2, spread / 2, 3)) for _ in range(3)]
        sv = masses(k)
        rows.append(dict(spread=float(spread), mana=mana(phys_state(k), 3)[0], m2_over_m3=float(sv[1] / sv[2]), m1=float(sv[0])))
res = dict(holomorphic_mana=mana(phys_state([np.ones(3)] * 3), 3)[0], log53=float(np.log(5 / 3)))
arr = np.array([[r['m2_over_m3'], r['mana']] for r in rows])
for name, target in (('up m_c/m_t', 1 / 280), ('down m_s/m_b', 1 / 52)):
    near = arr[np.abs(np.log(arr[:, 0] / target)) < 0.5]
    res[name] = dict(samples=int(len(near)), mana_mean=float(near[:, 1].mean()) if len(near) else None,
                     mana_min=float(near[:, 1].min()) if len(near) else None, mana_max=float(near[:, 1].max()) if len(near) else None)
res['corr_log_ratio_vs_mana'] = float(np.corrcoef(np.log(arr[:, 0]), arr[:, 1])[0, 1])
res['m1_always_zero'] = bool(max(r['m1'] for r in rows) < 1e-10)
res['max_mana_seen'] = float(arr[:, 1].max()); res['min_mana_seen'] = float(arr[:, 1].min())
res['holomorphic_point_is_min_in_sample'] = bool(arr[:, 1].min() >= res['holomorphic_mana'] - 1e-9)
res['samples_total'] = int(len(arr))
res['note'] = 'mana is basis dependent; the basis is the one in which the geometric Z3 is the qutrit shift X'
print(json.dumps(res, indent=1))
json.dump(dict(**res, rows=rows), open(os.path.join(ROOT, 'data', 'explore_pass12885d_magic_vs_hierarchy.json'), 'w'), indent=1)
