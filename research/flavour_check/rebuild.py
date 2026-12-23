"""Pass 13106: separate implementation of the running for the singlet-only model.  Shares no code with independent.py / u_only.py.
Real 2-component couplings:  q H_L U^c x_u, q H_L* D^c x_d, l Delta H_R x_e, plus mirror images; fixed-step Runge-Kutta in small steps, all partners carried in one basis,
decoupling by projecting on eigenvectors.  Coefficients typed from the textbook rules: Yukawa leg 1/2 per doublet component sum, Standard Model limit 3/2 (y_u^2 - y_d^2) + T, T = 3 tr."""
import math
import numpy as np
V, TOP = 1e12, 3e16; P = 16 * math.pi**2
G3, G2, GY = .6052**2, .55157**2, .534498**2 * .6
CAS = dict(u=(4/3, 0, 2/3), d=(4/3, 0, 1/3), e=(0, 3/2, 0)); LIGHT = dict(u=(4/3, 1/6), d=(4/3, 1/6), e=(0, 1/2))
def gauge(t):
    s = (t - math.log(V)) / (8 * math.pi**2); return 1 / (1 / G3 + 7 * s), 1 / (1 / G2 + 19 / 6 * s), 1 / (1 / GY - 1 / G2 - 3 * s)
def rates(st, t):
    a3, a2, ax = gauge(t); K = {f: st[f][0] @ st[f][0].conj().T for f in st}; T = 3 * np.trace(K["u"]).real + 3 * np.trace(K["d"]).real + 2 * np.trace(K["e"]).real; out = {}
    A = dict(u=.5 * K["u"] - 1.5 * K["d"], d=.5 * K["d"] - 1.5 * K["u"], e=K["e"])
    for f, (X, M, C) in st.items():
        c, w, x = CAS[f]; cl, xl = LIGHT[f]; q = X.conj().T @ X
        lightmass = 6 * (cl * a3 * (cl > 0) + (xl * xl + 1 / 4) * ax) + 4.5 * a2          # effective q qbar' H_L H_R operator: vertex -6 per colour pair, (3/2)(3/4)(2) per doublet pair
        gx = 3 * ((c + cl) * a3 + (w + 3 / 4) * a2 + (x * x + xl * xl) * ax); gm = 6 * (c * a3 + w * a2 + x * x * ax)
        out[f] = [(A[f] @ X + X @ q + (T - gx) * X) / P, (q @ M + M @ q - gm * M) / P, (A[f] @ C + C @ A[f] + (2 * T - lightmass) * C) / P]
    return out
def light(MU, MD, ME, xu, xd, n=60):
    st = {f: [x * np.eye(3, dtype=complex), M.astype(complex), np.zeros((3, 3), complex)] for f, M, x in (("u", MU, xu), ("d", MD, xd), ("e", ME, xd))}; t, end = math.log(TOP), math.log(V); x3 = {}
    def split(t):
        for f in st:
            while len(st[f][1]):
                X, M, C = st[f]; w, U = np.linalg.eigh(M); j = int(np.argmax(abs(w)))
                if math.log(abs(w[j])) < t: break
                v = X @ U[:, j]; keep = [i for i in range(len(w)) if i != j]; x3[f] = float(np.linalg.norm(v)); st[f] = [X @ U[:, keep], np.diag(w[keep]).astype(complex), C + np.outer(v, v.conj()) / w[j]]
    split(t)
    while t > end + 1e-12:
        h = -min((math.log(TOP) - end) / n, t - end); y0 = st; k = [];
        for a, prev in ((0, None), (.5, 0), (.5, 1), (1, 2)):
            y = y0 if prev is None else {f: [u + a * h * r for u, r in zip(y0[f], k[prev][f])] for f in y0}; k.append(rates(y, t + a * h))
        st = {f: [u + h / 6 * (p + 2 * q + 2 * r + s) for u, p, q, r, s in zip(y0[f], *(z[f] for z in k))] for f in y0}; t += h; split(t)
    out = {}
    for f, (X, M, C) in st.items():
        if len(M): x3[f] = math.sqrt(np.linalg.eigvalsh(X @ X.conj().T).max()); C = C + X @ np.linalg.inv(M) @ X.conj().T
        out[f] = C * V
    return out, x3
def compare(p, xu, sp, n=60):
    """largest relative difference of singular values of the light matrices and |V| between the two codes"""
    import u_only as U
    U.TAB = None; M = np.exp(p[:3]); S = np.diag(M / M[0]); a = np.array(p[4:7])**3; cr = np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]]); b = a * [sp, 1, 1]; ci = np.array([[0, b[2], b[1]], [b[2], 0, b[0]], [b[1], b[0], 0]]); r = math.exp(p[7]); MU, MD, ME = S * M[0], r * M[0] * (S + p[3]**3 * np.eye(3) + 1j * cr), r * math.exp(p[8]) * M[0] * (3 * S + ci); xd = math.exp(p[9])
    A, xa = light(MU, MD, ME, xu, xd, n); B, xb, _ = U.run(MU, MD, ME, xu, xd); sv = lambda m: np.linalg.svd(m, compute_uv=False); o = {f: (sv(A[f]) / sv(B[f]) - 1).round(5).tolist() for f in A}; o["x3"] = {f: xa[f] / xb[f] - 1 for f in xa}
    ck = lambda Q: abs(np.linalg.eigh(Q["u"] @ Q["u"].conj().T)[1].conj().T @ np.linalg.eigh(Q["d"] @ Q["d"].conj().T)[1]); o["V"] = float(abs(ck(A) - ck(B)).max()); return o
if __name__ == "__main__":
    import json
    for c, o in json.load(open("u_only.json"))[:4]: print(o["xu"], o["sp"], [compare(np.array(o["p"]), o["xu"], o["sp"], n) for n in (100, 1000)])
