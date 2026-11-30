"""Pass 12749 (QG4): the smallest holographic perfect tensor is ternary.
AME(4,3): |psi> = (1/3) sum_{i,j} |i, j, i+j, i+2j> (mod 3) -- the [4,2,3]_3 MDS code -- check every 2|2 cut has entropy 2 log2 3 (perfect).
AME(4,2) does not exist (Higuchi-Sudbery 2000): numerical maximisation of the minimum 2|2 entanglement entropy over 4-qubit states.
Also the 4-leg tensor's code: a qutrit [[4,2,2]]-style perfect tensor maps 2 legs -> 2 legs unitarily (isometry check).
usage: py -3 analysis/explore_pass12749_holo.py"""
import json, math, os, itertools
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def cut_entropies(psi, d, n=4):
    T = psi.reshape([d] * n); out = {}
    for A in itertools.combinations(range(n), 2):
        B = [k for k in range(n) if k not in A]
        M = np.transpose(T, list(A) + B).reshape(d * d, d * d)
        s = np.linalg.svd(M, compute_uv=False) ** 2; s = s[s > 1e-15]
        out[str(A)] = float(-(s * np.log2(s)).sum())
    return out
d = 3
psi = np.zeros(d ** 4, complex)
for i in range(3):
    for j in range(3):
        psi[np.ravel_multi_index((i, j, (i + j) % 3, (i + 2 * j) % 3), (3,) * 4)] = 1 / 3
ent3 = cut_entropies(psi, 3)
T = psi.reshape(3, 3, 3, 3)
iso = {}
for A in itertools.combinations(range(4), 2):
    B = [k for k in range(4) if k not in A]
    M = np.transpose(T, list(A) + B).reshape(9, 9) * 3
    iso[str(A)] = float(np.abs(M.conj().T @ M - np.eye(9)).max())
print(f"AME(4,3): 2|2 entropies {ent3} (max 2 log2 3 = {2*math.log2(3):.4f}); unitarity error per cut {max(iso.values()):.1e}")
rng = np.random.default_rng(12749)
def negmin(x):
    v = x[:16] + 1j * x[16:]; v = v / np.linalg.norm(v)
    return -min(cut_entropies(v, 2).values())
best = 0.0; bestv = None
for _ in range(40):
    r = minimize(negmin, rng.normal(size=32), method="Nelder-Mead", options=dict(maxiter=6000, xatol=1e-8, fatol=1e-10))
    if -r.fun > best:
        best = -r.fun; bestv = r.x
print(f"4 qubits: best min 2|2 entropy found {best:.4f} bits (perfect would be 2.0000) -> AME(4,2) absent, as proved by Higuchi-Sudbery")
out = dict(AME43_entropies=ent3, AME43_unitarity_err=iso, qubit_best_min_entropy=best, perfect_value_qubits=2.0,
           verdict="the minimal perfect tensor (4 legs) exists for qutrits but not qubits; qubit holographic codes need 6-leg tensors "
                   "(5-qubit code). If spacetime is a tensor-network code, the most economical tiling block is ternary -- the one place in "
                   "quantum gravity where 'ternary' is genuinely special, not just one radix among many")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12749_holo.json"), "w"), indent=1)
