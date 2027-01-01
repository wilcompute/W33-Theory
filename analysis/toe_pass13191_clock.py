"""Pass 13191 C: the family turn as an exact clock at the point.  (1) which fractions k/n lie in the working window?  edges tested.  (2) are its books balanced (Z_n anomalies with matter (27,3))?
 (3) a clock forbids entries of the mass tables; each step costs a factor eps.  labels (2,-2,0) of Z5: do the quark and lepton masses come out?  all choices of Higgs label and step counted, control: random charges."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import numpy as np
import toe_pass13189_orbit as O
SEEN = dict(up=[2.8e-3, 6.3e-6], down=[1.8e-2, 9e-4], lepton=[5.9e-2, 2.8e-4])
def edge(x): b = O.job((x, (.0015,), 1))[0]["best"][0]; return dict(x=x, forces=b["forces"], light=b["light"])
def table(q, c, s, both, n=5):
    def st(a): a = a % n; k = next((j for j in range(n) if (a + j * s) % n == 0), None); return 12 if k is None else min(k, n - k) if both else k
    return np.array([[st(a + b + c) for b in q] for a in q])
def fit(N, seen, eps):
    r = np.random.default_rng(0); Y = np.exp(.5 * r.normal(size=(300, 3, 3))) * np.exp(2j * np.pi * r.random((300, 3, 3))); best = (9, 0)
    for e in eps: v = np.linalg.svd(Y * e ** N, compute_uv=False); l = np.log10(np.maximum(v[:, 1:] / v[:, :1], 1e-30)); d = (l - np.log10(seen)); z = float(np.sqrt((np.median(d, 0) ** 2).mean())); best = min(best, (z, float(e)))
    return best
if __name__ == "__main__":
    with ProcessPoolExecutor(6) as ex: E = list(ex.map(edge, [3 / 8, .385, .39, 2 / 5, 5 / 12, .425, 3 / 7]))
    print(E); g = [z["x"] for z in E if z["forces"] == 12 and z["light"] == [0, 0, 9]]; fr = sorted({Fraction(k, n) for n in range(2, 21) for k in range(1, n // 2 + 1) if min(g) <= k / n <= max(g) + 1e-9}, key=lambda f: f.denominator); print([str(f) for f in fr][:6])
    q = np.array([2, -2, 0]); an = dict(force=int(q.sum() * 6) % 5, cubic=int(27 * (q ** 3).sum()) % 5, gravity=int(27 * q.sum()) % 5); print("books", an); eps = np.logspace(-3, 0, 40); R = {}
    for k, seen in SEEN.items(): R[k] = sorted([(*fit(table(q, c, s, b), seen, eps), c, s, b) for c in range(5) for s in (1, 2) for b in (True, False)])[:3]; print(k, R[k])
    joint = []
    for s in (1, 2):
        for b in (True, False):
            for c in itertools.product(range(5), repeat=2): z = [min(((sum(fit(table(q, c[i], s, b), SEEN[k], [e])[0] ** 2 for i, k in ((0, "up"), (1, "down"), (1, "lepton"))) / 3) ** .5, float(e)) for e in np.logspace(-2.5, -.3, 12))]; joint.append((*z[0], c, s, b))
    joint.sort(); print("joint", joint[:4]); N = table(q, joint[0][2][0], joint[0][3], joint[0][4]); print(N, table(q, joint[0][2][1], joint[0][3], joint[0][4]))
    json.dump(dict(edges=E, fractions=[str(f) for f in fr], books=an, single=R, joint=joint[:10]), open("../data/toe_pass13191_clock.json", "w"), indent=1, default=str)
