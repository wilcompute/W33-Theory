"""Pass 13182 E: curved walls in three dimensions with the forces on.  L^3 points, 27 x 3 numbers each, a 27 x 27 turn U on every link.
 energy = law of 13180 (colour price .3) + K sum |x - U x'|^2 + beta/27 sum Re tr(1 - U U U U)  + (M2/3) |part of U that leaves SU(3)^3|^2 .
 start: left everywhere, mirror in a ball (or a slab, periodic box: two flat walls).  U = 1 plus small noise.  pure downhill motion, U moves along E6 or along SU(3)^3 only.
 check: the computed slope is compared with a finite difference of the energy."""
import json, sys, time
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import toe_pass13180_law as L
import toe_pass13180_walls as Wl
import toe_pass13181_wallforce as F
K, M, BETA = .5, .3, 2.; H = lambda U: np.conj(np.swapaxes(U, -1, -2)); BL = np.zeros((27, 27), bool)
for b in range(3): BL[9 * b:9 * b + 9, 9 * b:9 * b + 9] = True
sh = lambda A, i, s=-1: np.roll(A, s, i)                                   # value at the next point along i
def energy(X, U, M2):
    v = int(np.prod(X.shape[:3])); e = dict(law=sum(p.sum() for p in Wl.parts(X, Wl.C, Wl.ETA, Wl.DE, M)) - .875 * v, step=sum(K * (abs(X - U[i] @ sh(X, i)) ** 2).sum() for i in range(3)), price=M2 / 3 * sum((abs(U[i][..., ~BL]) ** 2).sum() for i in range(3)))
    e["magnetic"] = sum(BETA / 27 * (27 * v - float(((U[i] @ sh(U[j], i)) * np.conj(U[j] @ sh(U[i], j))).sum().real)) for i in range(3) for j in range(i)); e = {k: float(v) for k, v in e.items()}; e["total"] = sum(e.values()); return e
def slopes(X, U, M2, G):
    gx = Wl.grad(X, Wl.C, Wl.ETA, Wl.DE, M); c = []
    for i in range(3):
        Y = sh(X, i); D = X - U[i] @ Y; gx += 2 * K * D; gx -= 2 * K * sh(H(U[i]) @ D, i, 1); S = 2 * K * Y @ H(X)
        for j in range(3):
            if j != i: S = S + BETA / 27 * (sh(U[j], i) @ H(sh(U[i], j)) @ H(U[j]) + sh(H(sh(U[j], i)) @ H(U[i]) @ U[j], j, 1))
        if M2: S = S - 2 * M2 / 3 * H(np.where(BL, 0, U[i]))
        W = U[i] @ S; c.append(-(W.reshape(W.shape[:3] + (729,)) @ np.swapaxes(G, 1, 2).reshape(len(G), 729).T).real)
    return gx, c
def turn(c, G, h): A = -h * (c @ G.reshape(len(G), 729)).reshape(c.shape[:3] + (27, 27)); I = np.eye(27, dtype=A.dtype); return I + A @ (I + A / 2 @ (I + A / 3 @ (I + A / 4)))
def run(a):
    shape, links, M2, l, n = a; t0 = time.time(); r = np.random.default_rng(0); G = dict(none=F.ALL[:0], SU3=F.IN, E6=F.ALL)[links].astype(np.complex64); A, B = (Wl.state(L.e[8], L.e[k]).astype(np.complex64) for k in (7, 5)); q = np.indices((l,) * 3) - (l - 1) / 2; inside = (q ** 2).sum(0) < 2.8 ** 2 if shape == "ball" else abs(q[0]) < l / 4
    X = np.where(inside[..., None, None], B, A).astype(np.complex64); X += .01 * (r.normal(size=X.shape) + 1j * r.normal(size=X.shape)).astype(np.complex64); nm = lambda X: X / np.sqrt((abs(X) ** 2).sum((-1, -2), keepdims=True)); X = nm(X); U = [np.broadcast_to(np.eye(27, dtype=np.complex64), (l,) * 3 + (27, 27)).copy() for _ in range(3)]
    if len(G): U = [turn(r.normal(size=(l,) * 3 + (len(G),)).astype(np.float32) * .02, G, 1.) for _ in range(3)]
    h = .12; out = []
    for k in range(n + 1):
        if k % 10 == 0: Y = X[..., :9, :].reshape(l, l, l, 3, 3, 3); R = [(abs(np.einsum(s, Y, Y.conj())) ** 2).sum((-1, -2)) for s in ("...abf,...cbf->...ac", "...abf,...acf->...bc")]; out.append(dict(t=round(k * h, 3), mirror=float((R[1] > R[0]).mean()), **energy(X, U, M2)))
        gx, c = slopes(X, U, M2, G) if len(G) else (slopes(X, U, 0, F.IN[:1])[0], None); X = nm(X - h * gx / 2)
        if len(G): U = [turn(c[i], G, h) @ U[i] for i in range(3)]
        if out[-1]["total"] < .02: break
    return dict(shape=shape, links=links, M2=M2, size=l, start=out[0]["total"], after_first=out[1]["total"], end=out[-1], history=out, not_unitary=float(max(abs(U[i] @ H(U[i]) - np.eye(27)).max() for i in range(3))), seconds=round(time.time() - t0))
def check():
    r = np.random.default_rng(1); l = 3; X = r.normal(size=(l, l, l, 27, 3)) + 1j * r.normal(size=(l, l, l, 27, 3)); X /= 9; G = F.ALL; U = [turn(r.normal(size=(l,) * 3 + (78,)) * .2, G, 1.) for _ in range(3)]; gx, c = slopes(X, U, .1, G); v = [r.normal(size=z.shape) for z in c]; w = r.normal(size=X.shape) + 1j * r.normal(size=X.shape); d = 1e-4; f = lambda s: energy(X + s * d * w, [turn(-s * d * v[i], G, 1.) @ U[i] for i in range(3)], .1)["total"]
    return [float((f(1) - f(-1)) / 2 / d), float(sum((c[i] * v[i]).sum() for i in range(3)) + (gx.conj() * w).sum().real)]
if __name__ == "__main__":
    o = dict(slope_check=check()); print(o, flush=True); l, n = (int(z) for z in sys.argv[1:3]) if len(sys.argv) > 2 else (8, 150)
    J = [(s, k, m, l, n) for s in ("ball", "slab") for k, m in (("SU3", 0.), ("E6", 0.), ("E6", .01), ("E6", .1), ("none", 0.))]
    with ProcessPoolExecutor(6) as ex: o["runs"] = list(ex.map(run, J))
    for z in o["runs"]: print(z["shape"], z["links"], z["M2"], round(z["start"], 2), {k: round(v, 3) for k, v in z["end"].items()}, "%.0e" % z["not_unitary"], z["seconds"])
    json.dump(o, open("../data/toe_pass13182_ball.json", "w"), indent=1)
