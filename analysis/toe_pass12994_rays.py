"""Pass 12994, part 1: recover the three family rays from data with the parallel track's pencil (research/coherent_pencil_20261218/inverse.py) WITHOUT assuming they lie on a sphere.
 On CP2 with one unit of flux the three zero modes are the homogeneous coordinates, so three points give any three rays: 12 - 8 = 4 real parameters."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "research", "coherent_pencil_20261218"))
import inverse as I
def rays(V, s, m=I.M):
    """columns W (unit rays, up basis) and weights a, b with A = W a W*, B = W b W*; heaviest up weight first; None if no such form exists"""
    A, B = I.pencil(V, s, m); e, W = np.linalg.eig(np.linalg.solve(B.T, A.T).T)
    if np.max(abs(e.imag) / abs(e)) > 1e-7: return None
    W = W / np.linalg.norm(W, axis=0); H = np.linalg.inv(W); a, b = np.diag(H @ A @ H.conj().T).real, np.diag(H @ B @ H.conj().T).real; o = np.argsort(-abs(a)); return W[:, o], a[o], b[o]
def shape(W):
    G = W.conj().T @ W; return np.degrees(np.arccos(np.minimum(1, abs(G[[0, 0, 1], [1, 2, 2]])))), np.degrees(np.angle(G[0, 1] * G[1, 2] * G[2, 0]))
def err(W, a, b, V, s, m=I.M): A, B = I.pencil(V, s, m); return max(np.linalg.norm((W * a) @ W.conj().T - A) / np.linalg.norm(A), np.linalg.norm((W * b) @ W.conj().T - B) / np.linalg.norm(B))
if __name__ == "__main__":
    V = I.mixing(); out = []
    for i, s in enumerate(I.PAIRS):
        r = rays(V, s)
        if r is None: print(i, s, "complex: excluded"); continue
        W, a, b = r; an, ph = shape(W); out.append(dict(branch=i, signs=[list(x) for x in s], angles=an.tolist(), phase=float(ph), R=1 + I.defect(W), up=a.tolist(), down=b.tolist(), error=float(err(W, a, b, V, s))))
        print(i, s, "angles", an.round(2), "phase", round(ph, 1), "R", round(1 + I.defect(W), 2), "up", a.round(1), "down", b.round(2), "err %.0e" % out[-1]["error"])
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12994_rays.json"), "w"), indent=1)
