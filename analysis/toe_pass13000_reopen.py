"""Pass 13000, part 3.  Equal sizes are gone, so the reason for keeping sign choices 12 and 4 is gone.  Reopen all sign choices and the three phase conventions (centers) of research/coherent_pencil_20261218/CP2_TREES.md.
 Quark points solved exactly from the updated inputs (tree level); real neutrino sizes (2 settings) against 4 neutrino numbers; turning angle at each point reported."""
import itertools, json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12995_real as Re, toe_pass12999_triangle as T
from toe_pass12994_rays import rays, I
from toe_pass12995_nufit7 import E7, T7
r0 = T.r0; m = np.array([[502 * 290., 290., 1.], [20.07 * 53.95 / r0, 53.95 / r0, 1.]])
def center(W, j): G = W.conj().T @ W; return W * np.exp(-1j * np.angle(G[j])).reshape(1, 3)
def turn(W, j): a, b = [k for k in range(3) if k != j]; G = W.conj().T @ W; z = G[b, a] - G[b, j] * G[j, a]; return abs(math.degrees(np.angle(z * np.conj(G[b, j] * G[j, a]))))
if __name__ == "__main__":
    A = json.load(open(os.path.join(ROOT, "data", "toe_pass13000_audit.json"))); from inverse import mixing
    from scipy.optimize import least_squares
    import toe_pass13000_audit as Au
    b = least_squares(lambda p: Au.ck(mixing(*p[:3], delta=p[3])), [.225, .0446, .00426, 1.15], x_scale=[.001, .001, .0001, .05]); V = mixing(*b.x[:3], delta=b.x[3]); out = {}
    for i, s in enumerate(I.PAIRS):
        try: R = rays(V, s, m)
        except Exception as e: R = None
        if R is None: continue
        W = R[0]; tn = [turn(W, j) for j in range(3)]; row = dict(signs=str(s), turning=tn, overlaps=abs((W.conj().T @ W)[[0, 1, 0], [1, 2, 2]]).tolist(), up=list(map(float, R[1])), down=list(map(float, R[2])), chi2=[])
        for j in range(3): q = Re.scan(center(W, j), T7, E7, 1); row["chi2"].append([float(x) for x in q[0]] if q else None)
        out[i] = row; print(i, s, "angles", np.round(tn, 1), "overlaps", np.round(row["overlaps"], 3), "down sizes", np.round(np.array(row["down"]) / abs(row["down"][2]), 2), "| real-neutrino chi2 by center", [round(x[0], 1) if x else None for x in row["chi2"]], "delta", [round(x[1]) if x else None for x in row["chi2"]], flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13000_reopen.json"), "w"), indent=1)
