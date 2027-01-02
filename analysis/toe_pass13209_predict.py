"""Pass 13209 B, E: loops with COMPUTED mixing.  scalar mass tables  N = 1 - k R  (R from toe_pass13209_mixing.py, k so that the lowest scalar mass^2 is 1 - s).   exact loop kernel of the parallel work (collective_cone_radiative_optics_20270102/flavor):  F(Y) = int ds s/(s+g) P^T Y P',  P = (s+N)^-1.
 free: L (loop size, complex phase) and tan b.   up += L/tan b F(Y_u),  down += L tan b F(Y_d).  nothing else.  twelve numbers.
 afterwards: which scalar mass does the Higgs want at this tan b, and is the kaon safe (limits as in toe_pass13208_loops.py)?
 also: how close is the loop source to one shared source (parallel flavor study): share of its largest singular value, and overlap of the left directions of up and down."""
import sys, json, glob
import numpy as np
from scipy.optimize import minimize, brentq
import toe_pass13209_mixing as X
import toe_pass13208_loops as O
C = X.C; S = O.S; TG = dict(S.TG, **{k: C.ALL[k] for k in ("mutau", "etau", "btau")}); K = ("ct", "sb", "Vcb", "Vub", "Vus", "Vtd", "db", "ut", "mutau", "etau", "btau"); cm = lambda v: (np.array(v)[:, 0] + 1j * np.array(v)[:, 1]).reshape(3, 3)
y, yw = np.polynomial.legendre.leggauss(60); y = (y + 1) / 2; yw = yw / 2; SS = y / (1 - y); DS = yw / (1 - y) ** 2
def kernel(Y, N, M, g=.01):
    o = 0
    for s, d in zip(SS, DS): o = o + d * s / (s + g) * np.linalg.inv(s * np.eye(3) + N).T @ Y @ np.linalg.inv(s * np.eye(3) + M)
    return o
def load(f):
    d = json.load(open(f)); R = {a: cm(v) for a, v in d["R"].items()}; W = {a: X.A.white(cm(v)) for a, v in d["G0"].items()}; return d, R, W
def nums(U, D, E): x = C.numbers(U, D, E); return np.array([x[k] / TG[k] for k in K] + [abs(x["J"]) / C.JM]), x
def higgs_scale(tb):
    f = lambda l: (O.W.tanb(10 ** l, 3e3) or (50 if l < 4.6 else 1.01)) - tb
    try: return 10 ** brentq(f, 4, 8, xtol=.02)
    except ValueError: return None
def study(f, T, s=.7):
    d, R, W = load(f); top = lambda A: np.linalg.svd(A, compute_uv=False)[0]; U, D, E = W["t2"] @ T["U"] @ W["t1"].T, W["t2"] @ T["D"] @ W["b1"].T, W["t0"] @ T["E"] @ W["b0"].T; U, D, E = U / top(U), D / top(D), E / top(D); k = s / max(np.linalg.eigvalsh(R[a])[-1] for a in R); N = {a: np.eye(3) - k * R[a] for a in R}; fu, fd = kernel(U, N["t2"], N["t1"]), kernel(D, N["t2"], N["b1"])
    def q(v): L = np.exp(v[0] + 1j * v[2]); tb = np.exp(v[1]); return nums(U + L / tb * fu, D + L * tb * fd, E)
    cost = lambda v: (lambda l: np.sqrt((l ** 2).mean()) + .5 * l.max() + max(0, v[1] - 4) + max(0, -v[1]))(abs(np.log10(q(v)[0] + 1e-30))); B = min((minimize(cost, (a, b, c), method="Nelder-Mead", options=dict(maxiter=400)) for a in (-7, -5) for b in (1, 2.7) for c in (.5, 2, 4)), key=lambda r: r.fun); r, x = q(B.x); tb = float(np.exp(B.x[1])); m = higgs_scale(tb)
    a, _, bb = np.linalg.svd(D); nq, nd = a.T @ N["t2"] @ a.conj(), bb @ N["b1"] @ bb.conj().T; dd = float(abs(nq[2, 1] * nd[2, 1])); sv = lambda Z: np.linalg.svd(Z); su, sd = sv(fu), sv(fd); share = [float(v[1][0] ** 2 / (v[1] ** 2).sum()) for v in (su, sd)]; o = dict(seed=d["seed"], kind=d["kind"], n=d["n"], ratio=float(np.linalg.norm(R["b1"]) / np.sqrt(np.linalg.norm(R["t1"]) * np.linalg.norm(R["t2"]))), loop=float(np.exp(B.x[0])), X=float(np.exp(B.x[0]) / (2 * O.L0)), tanb=tb, worst=float(10 ** abs(np.log10(r)).max()), row=dict(zip(K + ("J",), r.tolist())), m=m, kaon=(O.AS ** 2 * dd / 9 / m ** 2 / 3.6e-15 if m else None), dd=dd, share=share, overlap=float(abs(su[0][:, 0].conj() @ sd[0][:, 0]))); return o
if __name__ == "__main__":
    b = json.load(open("../data/toe_pass13208_refit_0_2.json")); T = C.tables(C.member(np.array(b["power"]), np.array(b["dice"]))); out = []
    for f in sorted(glob.glob("../data/toe_pass13209_mixing_*_0.02.json")):
        o = study(f, T); out.append(o); g = lambda v: None if v is None else float("%.2g" % v); print(o["seed"], o["kind"], "n", o["n"], "five/ten %.2f" % o["ratio"], "| X %.2g tanb %.3g worst x%.2g" % (o["X"], o["tanb"], o["worst"]), {k: g(o["row"][k]) for k in ("ut", "db", "Vtd", "J", "Vub", "Vus")}, "| m", g(o["m"]), "kaon/limit", g(o["kaon"]), "| one source", [g(s) for s in o["share"]], "overlap %.2f" % o["overlap"], flush=True)
    json.dump(out, open("../data/toe_pass13209_predict.json", "w"), indent=1)
