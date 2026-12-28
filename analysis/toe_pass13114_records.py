"""Pass 13114, idea 2: does a closed universe in ONE state contain a unique time?

Constraint (H_C + H_R) Psi = 0 with nondegenerate H_R forces Psi = sum_i c_i |-E_i>_C |E_i>_R.
Every ideal clock covariant under H_C is |t> = sum_i exp(i phi_i) exp(iE_i t)|-E_i>, phi arbitrary, so the
SAME Psi read by different clocks gives psi_phi(t) = sum_i |c_i| exp(i phi_i - i E_i t)|E_i>.
Test: do redundant records (information about S copied into many environment qubits) single out phi?
"""
import json, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize

X = np.array([[0, 1], [1, 0.0]]); Z = np.diag([1.0, -1]); I = np.eye(2); NQ = 6
def op(d):
    m = np.eye(1)
    for k in range(NQ): m = np.kron(m, d.get(k, I))
    return m
rng = np.random.default_rng(5)
g = rng.uniform(0.8, 1.2, 5); H = sum(g[k] * op({0: Z, k + 1: X}) for k in range(5)) + sum(w * op({k + 1: Z}) for k, w in enumerate(rng.uniform(0.1, 0.3, 5))) + 0.05 * op({0: X}) + 0.1 * op({0: Z})
E, U = np.linalg.eigh(H); assert np.min(np.diff(E)) > 1e-6
psi0 = np.zeros(64); psi0[0] = psi0[32] = 1 / np.sqrt(2)      # S in |+>, environment blank
C = U.T @ psi0; T = 0.75; TS = np.linspace(0, T, 8)

def ent(r):
    w = np.linalg.eigvalsh(r); w = np.clip(w, 1e-14, None); return -np.sum(w * np.log2(w), -1)
def records(psi):
    """mean over environment qubits of the mutual information I(S:E_k), for a batch of states (B,64)."""
    t = psi.reshape(-1, *[2] * NQ); B = len(t); tot = 0
    a = t.reshape(B, 2, 32); rs = ent(a @ a.conj().transpose(0, 2, 1))
    for k in range(1, NQ):
        m = np.moveaxis(t, k + 1, 2).reshape(B, 4, 16); r = m @ m.conj().transpose(0, 2, 1)
        re = np.einsum("bijik->bjk", r.reshape(B, 2, 2, 2, 2)); tot = tot + rs + ent(re) - ent(r)
    return tot / 5
def curve(phi): return records((np.abs(C) * np.exp(1j * (phi - np.outer(TS, E)))) @ U.T)
def score(phi): r = curve(phi); return r[-3:].mean() - r[:3].mean()      # growth of records
TRUE = np.where(C < 0, np.pi, 0.0)
def same(p, q):
    """best overlap of two histories up to a shift of the time origin"""
    ts = np.linspace(-60, 60, 24001); w = C**2
    return float(np.max(np.abs(np.exp(1j * np.outer(ts, E)) @ (w * np.exp(1j * (p - q))))))
def climb(seed):
    r = np.random.default_rng(seed); x = r.uniform(0, 2 * np.pi, 64) if seed else TRUE.copy()
    f = minimize(lambda p: -score(p), x, method="L-BFGS-B", options=dict(maxiter=400, maxfun=64 * 450)); return seed, -f.fun, f.x

if __name__ == "__main__":
    rand = np.array([score(rng.uniform(0, 2 * np.pi, 64)) for _ in range(400)])
    # reversed arrow: psi_phi(-t+T) conjugated has phi -> E T - phi
    rev = E * T - TRUE
    out = dict(true_history=curve(TRUE).round(4).tolist(), true_score=score(TRUE), reversed_clock=curve(rev).round(4).tolist(), reversed_score=score(rev),
               random_clocks=dict(mean=float(rand.mean()), sd=float(rand.std()), max=float(rand.max()), growing=float((rand > 0).mean())))
    assert abs(out["true_score"] + out["reversed_score"]) < 1e-9
    with Pool(4) as p: best = p.map(climb, range(9), chunksize=1)
    out["optimised"] = [dict(start="true history" if s == 0 else f"random {s}", score=v, overlap_with_true=same(x, TRUE)) for s, v, x in best]
    V = [x for s, v, x in best[1:]]
    ov = [same(V[i], V[j]) for i in range(len(V)) for j in range(i)]
    out["overlap_between_optima"] = dict(max=max(ov), mean=float(np.mean(ov)))
    out["overlap_between_random_clocks"] = float(np.mean([same(rng.uniform(0, 6.283, 64), rng.uniform(0, 6.283, 64)) for _ in range(10)]))
    json.dump(out, open("data/toe_pass13114_records.json", "w"), indent=1); print(json.dumps(out, indent=1))
