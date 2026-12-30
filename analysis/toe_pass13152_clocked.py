"""Pass 13152b: one push, two kinds of motion.  S'' = H on lengths, P = change of all pairs of a text with its size, W = P'HP.
Clocks answer at once: own curvature of the clocked lengths y = dl + P n vanishes, W n = -P'H dl.  Then the push on the lengths is K dl with
     K = H - H P W^-1 P' H    (Schur complement),   K P = 0.
Theorem: H has as many growing directions as W  =>  K has none.  So
   without memory   dl' = K dl - k P L P'H dl      ends at rest for EVERY k > 0
   with memory      dl' = v - k P L P'H dl, v' = K dl      rings: no growth for every k > 0; sizes never disturb the waves (K P = 0).
usage: clocked.py flat|round N SEED"""
import json
import sys

import numpy as np
from toe_pass13151_rule import World, sphere
from toe_pass13152_time import dense, floor, share

if __name__ == "__main__":
    part, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    out = dict(part=part, texts=N, seed=seed)
    if part == "flat":
        X, s, en, V, l, ids, h = floor(N, seed)
        m = len(l)
        H = dense(h, ids, m)
    else:
        X, T = sphere(N, seed)
        w = World(T, N)
        en, m = w.E, w.m
        l = 2 * np.arcsin(np.linalg.norm(X[en[:, 0]] - X[en[:, 1]], axis=1) / 2)
        H = w.second(l)
        H = (H + H.T) / 2
    P, D = share(en, l, N)
    A = P.T @ H
    W = A @ P
    eH, eW = np.linalg.eigvalsh(H), np.linalg.eigvalsh(W)
    cut = 1e-8
    K = H - A.T @ np.linalg.pinv(W, rcond=1e-10, hermitian=True) @ A
    K = (K + K.T) / 2
    eK, v = np.linalg.eigh(-K)
    out.update(pairs=m, H_up=int((eH > cut).sum()), W_up=int((eW > cut).sum()), W_down=int((eW < -cut).sum()), W_flat=int((abs(eW) <= cut).sum()), K_up=int((eK < -cut).sum()), K_flat=int((abs(eK) <= cut).sum()), waves=int((eK > cut).sum()), KP=float(abs(K @ P).max()))
    if m < 1100:
        lap = P @ (D.T @ D) @ P.T
        Z = np.zeros((m, m))
        out["rule"] = []
        for k in (0.3, 2, 10, 50):
            a = np.linalg.eigvals(K - k * lap @ H)
            out["rule"].append(dict(k=k, rest_largest=float(a.real.max()), rest_growing=int((a.real > 1e-6).sum())))
            print(out["rule"][-1])
    pos = eK > cut
    om, v = np.sqrt(eK[pos]), v[:, pos]
    if part == "flat":
        U, tag = [], []
        mid = X[en[:, 0]] * s + V / 2
        for q in np.array([q for q in np.ndindex(3, 3, 3)]) - 1:
            n2 = q @ q
            if n2 in (1, 2) and tuple(q) > (0, 0, 0):
                a = np.linalg.svd(q[None].astype(float))[2][1:]
                for e in (np.outer(a[0], a[0]) - np.outer(a[1], a[1]), np.outer(a[0], a[1]) + np.outer(a[1], a[0])):
                    r = np.einsum("ei,ij,ej->e", V, e, V) / (2 * l)
                    for f in (np.cos, np.sin):
                        U.append(r * f(2 * np.pi * mid @ q / s))
                        tag.append(n2)
        U, tag = np.array(U).T, np.array(tag)
        ov = [np.linalg.norm(np.linalg.qr(v @ (v.T @ U[:, tag == t]))[0].T @ v, axis=0) ** 2 for t in (1, 2)]
        out["lowest"] = [[float(a), float(b), float(c)] for a, b, c in zip(om[:50], *ov)]
        for g, (a, b) in enumerate(((0, 12), (12, 36))):
            o = om[a:b]
            out[f"group{g+1}"] = dict(pitch=float(o.mean()), spread=float(o.std() / o.mean()), like_smooth=float(ov[g][a:b].mean()), speed=float(o.mean() / (2 * np.pi / s * np.sqrt(g + 1))))
        out["next_pitch"] = float(om[36])
    else:
        e2 = om**2
        g = np.split(e2[:150], np.where(np.diff(e2[:150]) > 0.02 * e2[1:150])[0] + 1)
        out["groups"] = [[len(q), float(q.mean()), float(q.std())] for q in g[:8]]
        out["groups_scaled_to_8"] = [[n, a * 8 / e2[:10].mean()] for n, a, _ in out["groups"]]
        out["blocks_10_24_42"] = [float(e2[a:b].mean() * 8 / e2[:10].mean()) for a, b in ((0, 10), (10, 34), (34, 76))]
    print({a: b for a, b in out.items() if a not in ("lowest", "rule")}, flush=True)
    json.dump(out, open(f"../data/toe_pass13152_clocked_{part}_{N}_{seed}.json", "w"), indent=1)
