"""Pass 13148a2: where does the third, growing wave of waves.py come from?  In smooth space a push of the texts along a gradient costs no kinetic
energy at all; with straight blocks it costs a little (order k^4).  Look at the cost of all pushes, D' T D.  Then restore the smooth rule for the one
gradient push: its cost is put to zero, which makes it a condition (D s)' T x = 0, as in Einstein's theory.  Count again what is left."""
import json

import numpy as np
import toe_pass13148_waves as W
from scipy.linalg import null_space

keep = W.reduce


def clean(Q, T, M, D):
    c, S = np.linalg.eigh(D.conj().T @ T @ D)
    o = np.argsort(abs(c))
    INFO["costs"] = [float(x) for x in c[o][:4]]
    s = S[:, o[:1]]
    rest = D @ S[:, o[1:]]
    Z = null_space(np.vstack([M @ Q, (T @ D @ s).conj().T]), rcond=1e-9)
    Te = T - T @ rest @ np.diag(1 / c[o[1:]]) @ rest.conj().T @ T
    U = np.linalg.qr(D)[0]
    # the gradient push itself fulfils the condition up to its small cost: take it out as pure movement
    Y = Z - U @ (U.conj().T @ Z)
    u, v, _ = np.linalg.svd(Y, full_matrices=False)
    X = u[:, v > 1e-7]
    from scipy.linalg import eig

    a, b = X.conj().T @ Q @ X, X.conj().T @ Te @ X
    w2, V = eig(-(a + a.conj().T) / 2, (b + b.conj().T) / 2)
    o = np.argsort(abs(w2))
    return w2[o], (X @ V)[:, o], np.linalg.eigvalsh((b + b.conj().T) / 2)


INFO = {}
if __name__ == "__main__":
    out = []
    for name in ("A15", "Kuhn"):
        for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 0.6]):
            for k in (0.1, 0.2, 0.4, 0.8):
                q = k * np.array(d) / np.linalg.norm(d)
                W.reduce = keep
                w0 = W.spectrum(name, q)[0][0]
                W.reduce = clean
                (w2, V, tv), n, K = W.spectrum(name, q)
                bad = w0[2:][w0[2:].real < -1e-6].real
                out.append(dict(floor=name, direction=d, k=k, costs_over_k4=[x / k**4 for x in INFO["costs"][:1]], next_cost_over_k2=INFO["costs"][1] / k**2, growing_before=[float(x / k**2) for x in bad], speeds=(np.sqrt(w2[:2].astype(complex)) / k).real.tolist(), waves=len(w2), third=float(w2[2].real) if len(w2) > 2 else None, growing_after=int((w2.real < -1e-6).sum()), odd=int((abs(w2.imag) > 1e-6 * abs(w2)).sum()), negative_kinetic=int((tv < -1e-9).sum())))
                print({a: (np.round(b, 5).tolist() if isinstance(b, (list, float)) else b) for a, b in out[-1].items()}, flush=True)
    json.dump(out, open("../data/toe_pass13148_soft.json", "w"), indent=1)
