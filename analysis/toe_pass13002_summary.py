"""Pass 13002, part 5.  Collects the control and asks how special the flux rule is for quarks alone: CKM phase varied over the full circle, all magnitudes and masses fixed; for which fraction is the turning angle at point 2 within 1.2 deg of the flux rule (tree level)?"""
import glob, json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_rays import rays, I
from toe_pass13000_reopen import m, turn
from inverse import mixing
r = [q for f in glob.glob(os.path.join(ROOT, "data", "toe_pass13002_control_*.json")) for q in json.load(open(f))]; real = [q for q in r if q[0] == "real"]; s = [q for q in r if q[0] != "real"]; b = np.array([min(q[1], q[2]) for q in s]); out = dict(real=real, n=len(b), best=np.sort(b).tolist()); R = min(real[0][1:]) if real else 11.06
out["as_good"] = int((b <= R).sum()); out["p95"] = 1 - .05 ** (1 / len(b)) if not out["as_good"] else None; print("random sets", len(b), "real", round(R, 2), "as good", out["as_good"], "95% upper limit", out["p95"], "lowest", np.sort(b)[:6].round(1), "median", np.median(b).round(0))
D = np.array([q[0] for q in s]); T7 = np.array([.3039, .0224, .480, .02964]); k = np.argsort(b)[:6]; print("closest random sets:", [(D[j].round(3).tolist(), round(float(b[j]), 1)) for j in k])
g = np.radians(np.arange(0, 360, .25))
for i in (12, 3):
    ok = []; an = []
    for d in g:
        V = mixing(.22517, .0446, .00426, d)
        try: q = rays(V, I.PAIRS[i], m)
        except Exception: q = None
        if q is None: ok.append(False); continue
        W = q[0]; G = abs(W.conj().T @ W); t = turn(W, 1); w = W.T; c1, c2, c3 = G[0, 1], G[1, 2], G[0, 2]; ss = math.sqrt((1 - c1 ** 2) * (1 - c2 ** 2)); x = np.vdot(w[0], w[2]) * np.exp(-1j * np.angle(np.vdot(w[0], w[1]) * np.vdot(w[1], w[2]))) - c1 * c2; rr = abs(x) / (c1 * c2); ok.append(abs(t - math.degrees(math.acos(max(-1, -rr)))) < 1.2); an.append((math.degrees(d), t))
    out[f"delta_fraction_{i}"] = float(np.mean(ok)); print("version", i, "fraction of CKM phases obeying the rule within 1.2 deg:", round(float(np.mean(ok)), 4), "at phases", np.degrees(g[np.array(ok)]).round(1)[[0, -1]] if any(ok) else None, "real 65")
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13002_summary.json"), "w"), indent=1)
