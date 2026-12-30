"""Pass 13152a: hidden time and clock time.
part flat : flat floor of N random texts.  Same push as the rule of 13151, M gap, but now it changes the SPEED of a length (every pair remembers its last change);
            partners also rub their sizes against each other (friction on differences of size speed only).  Which motions live long?  Should be: two waves per direction.
part round: rule with the size part made simpler: a text shrinks by k x its own curvature (no swap).  Growing directions as k rises.
usage: time.py flat N SEED | round N SEED"""
import json
import sys

import numpy as np
from toe_pass13147_clock import random_floor
from toe_pass13151_rule import OPP, P3, World, sphere


def floor(N, seed):
    """returns texts, box side, pairs (ends), vectors, lengths, families (6 pair numbers), S''"""
    T, X = random_floor(N, 1.0, seed, 8)
    T, X, s = np.asarray(T), np.asarray(X), N ** (1 / 3)
    idx, ids, L, V = {}, [], [], []
    for t in T:
        r = []
        for a, b in P3:
            i, j = t[a], t[b]
            c = np.round(X[j] - X[i]).astype(int)
            if (j, i) < (i, j) or (i == j and tuple(c) < (0, 0, 0)):
                i, j, c = j, i, -c
            v = (X[j] - X[i] - c) * s
            k = (int(i), int(j), *c.tolist())
            if k not in idx:
                idx[k] = len(idx)
                L.append(np.linalg.norm(v))
                V.append(v)
            r.append(idx[k])
        ids.append(r)
    ids, l, V = np.array(ids), np.array(L), np.array(V)
    return X, s, np.array([k[:2] for k in idx]), V, l, ids, blocks(l, ids)


def blocks(l, ids):
    h = np.zeros((len(ids), 6, 6))
    for k in range(6):
        q = (l[ids] + 1e-30j * (np.arange(6) == k)) ** 2
        G = np.empty((len(q), 3, 3), complex)
        for a in range(3):
            G[:, a, a] = q[:, a]
        for a, b, z in ((0, 1, 3), (0, 2, 4), (1, 2, 5)):
            G[:, a, b] = G[:, b, a] = (q[:, a] + q[:, b] - q[:, z]) / 2
        gi = np.linalg.inv(G)
        C = np.empty((len(q), 4, 4), complex)
        C[:, 1:, 1:], C[:, 0, 1:], C[:, 1:, 0], C[:, 0, 0] = gi, -gi.sum(1), -gi.sum(1), gi.sum((1, 2))
        i, j = P3[OPP].T
        h[:, :, k] = -np.arccos(-C[:, i, j] / np.sqrt(C[:, i, i] * C[:, j, j])).imag / 1e-30
    return h


def dense(h, ids, m):
    H = np.zeros((m, m))
    np.add.at(H, (ids[:, :, None].repeat(6, 2), ids[:, None].repeat(6, 1)), h)
    return (H + H.T) / 2


def share(en, l, N):
    P, D = np.zeros((len(l), N)), np.zeros((len(l), N))
    for z, s in ((0, 1), (1, -1)):
        np.add.at(P, (range(len(l)), en[:, z]), l / 2)
        np.add.at(D, (range(len(l)), en[:, z]), s)
    return P, D


if __name__ == "__main__":
    part, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    out = dict(texts=N, seed=seed)
    if part == "flat":
        X, s, en, V, l, ids, h = floor(N, seed)
        m = len(l)
        H = dense(h, ids, m)
        P, D = share(en, l, N)
        lap = P @ (D.T @ D) @ P.T
        out["pairs"] = m
        # smooth TT waves of the first two shells, used only to recognise motions
        U, tag = [], []
        g = np.array([q for q in np.ndindex(3, 3, 3)]) - 1
        mid = X[en[:, 0]] * s + V / 2
        for q in g:
            n2 = q @ q
            if n2 in (1, 2) and tuple(q) > (0, 0, 0):
                a = np.linalg.svd(q[None].astype(float))[2][1:]
                for e in (np.outer(a[0], a[0]) - np.outer(a[1], a[1]), np.outer(a[0], a[1]) + np.outer(a[1], a[0])):
                    r = np.einsum("ei,ij,ej->e", V, e, V) / (2 * l)
                    for f in (np.cos, np.sin):
                        U.append(r * f(2 * np.pi * mid @ q / s))
                        tag.append(n2)
        U, tag = np.array(U).T, np.array(tag)
        for swap, rub in ((0, 0), (2, 0), (2, 4)):
            M = np.eye(m) - swap * lap
            J = np.block([[np.zeros((m, m)), np.eye(m)], [M @ H, -rub * lap]])
            w, v = np.linalg.eig(J)
            row = dict(swap=swap, rub=rub, growing=int((w.real > 1e-5).sum()), largest=float(w.real.max()))
            k = (w.imag > 1e-3)
            o = np.argsort(w.imag[k])
            w1, v1 = w[k][o], v[:m, k][:, o]
            # how much of each motion is a smooth gravity wave, pushes taken out
            nz = np.linalg.eigh(H)
            F = nz[1][:, abs(nz[0]) > 1e-9]
            Q = [np.linalg.qr(F.T @ U[:, tag == t])[0] for t in (1, 2)]
            y = F.T @ v1
            y = y / np.linalg.norm(y, axis=0)
            ov = [np.linalg.norm(q.T @ y, axis=0) ** 2 for q in Q]
            row["slowest"] = [[float(a.imag), float(-a.real / a.imag), float(b), float(c)] for a, b, c in zip(w1[:44], ov[0], ov[1])]
            for t, f in ((1, ov[0]), (2, ov[1])):
                z = f > 0.5
                if z.any():
                    om = w1.imag[z]
                    row[f"shell{t}"] = dict(count=int(z.sum()), pitch=float(om.mean()), spread=float(om.std()), speed=float(om.mean() / (2 * np.pi / s * np.sqrt(t))), fading_per_swing=float((-w1.real[z] / om).mean()))
            row["quiet_low"] = int(((w1.imag < 1.0) & (-w1.real / w1.imag < 0.05)).sum())
            out[f"rule_{swap}_{rub}"] = row
            print({a: b for a, b in row.items() if a != "slowest"})
            print([[round(q, 3) for q in r] for r in row["slowest"][:40:2]], flush=True)
    else:
        X, T = sphere(N, seed)
        w = World(T, N)
        i, j = w.E.T
        l = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
        P, D = share(w.E, l, N)
        H = w.second(l)
        H = (H + H.T) / 2
        sig = np.linalg.eigvalsh(P.T @ P)
        out.update(pairs=w.m, largest_share=float(sig[-1]), smallest_share=float(sig[0]), own_second=[float(np.diag(H).min()), float(np.diag(H).max())])
        out["rows"] = []
        for k in (0, 0.5, 0.9, 1.1, 1.5, 2, 3, 5, 10, 30):
            q = k / sig[-1]
            ev, vec = np.linalg.eig((np.eye(w.m) - q * P @ P.T) @ H)
            up = np.where(ev.real > 1e-7)[0]
            row = dict(k=k, growing=len(up), largest=float(ev.real.max()))
            if len(up) == 1:
                z = (vec[:, up[0]] / l).real
                row["whole_size"] = float(abs(z.mean()) / np.sqrt((z**2).mean()))
            out["rows"].append(row)
            print(row, flush=True)
    json.dump(out, open(f"../data/toe_pass13152_time_{part}_{N}_{seed}.json", "w"), indent=1)
