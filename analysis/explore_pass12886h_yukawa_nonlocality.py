r"""Pass 12886h (outside-the-box O2) -- Bell nonlocality of the family-Yukawa state.

Critical visibility v* (smallest v with v|psi><psi| + (1-v) 1/27 admitting a local model) for 3 parties, 2 settings, 3 outcomes,
measurement bases = DFT x diagonal phases ('three-port beam splitters', the setting used for qutrit GHZ / Aharonov studies),
by LP over the 729 deterministic local strategies, phases optimised (Nelder-Mead, restarts).  Literature: GHZ 0.75,
Aharonov ('three-qutrit singlet') 0.7846 (arXiv:1402.0738).  Then: the physical (Kaehler-deformed) Yukawa states of 12885d:
does a realistic hierarchy destroy the nonlocality of the family Yukawa?"""
import json, os, itertools
import numpy as np
from scipy.optimize import linprog, minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
Fm = np.array([[w ** (j * k) for k in range(3)] for j in range(3)]) / np.sqrt(3)
strategies = list(itertools.product(range(3), repeat=6))      # (a0,a1,b0,b1,c0,c1)
Dmat = np.zeros((216, 729))
for s_, st in enumerate(strategies):
    for x, y, z in itertools.product(range(2), repeat=3):
        a, b, c = st[x], st[2 + y], st[4 + z]
        Dmat[((x * 2 + y) * 2 + z) * 27 + a * 9 + b * 3 + c, s_] = 1
def probs(psi, phases):
    P = np.zeros(216)
    U = [[Fm @ np.diag(np.exp(1j * np.r_[0, phases[(p * 2 + s) * 2:(p * 2 + s) * 2 + 2]])) for s in range(2)] for p in range(3)]
    for x, y, z in itertools.product(range(2), repeat=3):
        amp = np.einsum('ia,jb,kc,abc->ijk', U[0][x].conj(), U[1][y].conj(), U[2][z].conj(), psi.reshape(3, 3, 3))
        P[((x * 2 + y) * 2 + z) * 27:((x * 2 + y) * 2 + z) * 27 + 27] = np.abs(amp.reshape(27)) ** 2
    return P
def vstar(P):
    # variables: q (729), v ; maximise v subject to v P + (1-v)/27 = D q, q >= 0, sum q = 1  -> minimise -v
    noise = np.full(216, 1 / 27)
    A_eq = np.hstack([Dmat, -(P - noise)[:, None]]); b_eq = noise
    A_eq = np.vstack([A_eq, np.r_[np.ones(729), 0]]); b_eq = np.r_[b_eq, 1]
    r = linprog(np.r_[np.zeros(729), -1], A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * 729 + [(0, 1)], method='highs')
    return float(r.x[-1]) if r.status == 0 else 1.0
def crit(psi, restarts=6, seed=0):
    rng = np.random.default_rng(seed); best = 1.0
    for _ in range(restarts):
        r = minimize(lambda ph: vstar(probs(psi, ph)), rng.uniform(0, 2 * np.pi, 12), method='Nelder-Mead', options=dict(maxiter=600, xatol=1e-4, fatol=1e-6))
        best = min(best, r.fun)
    return best
ghz = np.zeros(27, complex); ghz[[0, 13, 26]] = 1 / np.sqrt(3)
eps = np.zeros(27, complex)
for a, b, c in itertools.permutations(range(3)):
    eps[9 * a + 3 * b + c] = 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
eps /= np.linalg.norm(eps)
res = dict(ghz=crit(ghz), aharonov=crit(eps), literature=dict(ghz=0.75, aharonov=0.7846))
# physical Yukawa states (12885d construction) at increasing Kaehler spread
F = np.array([[w ** (-r * j) for j in range(3)] for r in range(3)]) / np.sqrt(3)
E3 = eps.reshape(3, 3, 3).real * np.sqrt(6)
rng = np.random.default_rng(3); phys = []
for spread in (0.0, 2.0, 4.0, 6.0, 8.0):
    k = [np.exp(rng.uniform(-spread / 2, spread / 2, 3)) for _ in range(3)]
    Ms = [F.conj().T @ np.diag(1 / np.sqrt(k[i])) @ F for i in range(3)]
    T = np.einsum('abc,ia,jb,kc->ijk', E3, Ms[0], Ms[1], Ms[2]).reshape(27); T /= np.linalg.norm(T)
    phys.append(dict(spread=spread, v_crit=crit(T, restarts=4, seed=int(spread * 10))))
res['physical_yukawa'] = phys
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12886h_yukawa_nonlocality.json'), 'w'), indent=1)
