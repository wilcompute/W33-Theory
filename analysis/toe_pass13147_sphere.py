"""Pass 13147c2: is the roundness really lost?  With equal lengths a grown world drifts away from a round ball.  But the softer law (a) lets lengths
vary, and with evenly spread matter and a constant push (Einstein 1917) the perfectly round sphere is a solution, whatever the list looks like.  Question: can
the SAME list of partners be drawn on a perfect three-sphere, with no family folded over?  Then the only thing that changes is the lengths of pairs.
Start: four lowest waves as places.  Then move texts until every family is right side out.  Reads the families (4 numbers per line).
Afterwards the notes of the world with the new lengths (finite elements).  usage: sphere.py FILE..."""
import json
import os
import subprocess
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

PR = list(combinations(range(4), 2))


def orient(T):
    """turn all families the same way round"""
    from collections import deque

    T = T.copy()
    F = {}
    for i, t in enumerate(T):
        for j in range(4):
            F.setdefault(tuple(sorted(np.delete(t, j).tolist())), []).append(i)
    nb = [[] for _ in T]
    for k, (a, b) in F.items():
        nb[a].append(b), nb[b].append(a)
    sg = lambda p: (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    face = lambda t, k: (-1) ** [x in k for x in t].index(False) * sg([x for x in t if x in k])
    done = np.zeros(len(T), bool)
    done[0] = True
    q = deque([0])
    while q:
        i = q.popleft()
        for j in nb[i]:
            k = set(T[i].tolist()) & set(T[j].tolist())
            if not done[j]:
                if face(T[i].tolist(), k) == face(T[j].tolist(), k):
                    T[j, :2] = T[j, 1::-1].copy()
                done[j] = True
                q.append(j)
    assert done.all()
    return T


def notes(T, l=None):
    n = T.max() + 1
    if l is None:
        e = np.unique(np.concatenate([np.sort(T[:, p], 1) for p in PR]), axis=0)
        A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n))
        A = (A + A.T).tocsr()
        M = diags(np.asarray(A.sum(1)).ravel())
        S = M - A
    else:
        x = l[T]
        D = x[:, 1:] - x[:, :1]
        g = np.einsum("tia,tja->tij", D, D)
        vol = np.sqrt(np.maximum(np.linalg.det(g), 1e-30)) / 6
        gi = np.linalg.inv(g)
        G = np.zeros((len(T), 4, 4))
        G[:, 1:, 1:] = gi
        G[:, 0, 1:] = G[:, 1:, 0] = -gi.sum(1)
        G[:, 0, 0] = gi.sum((1, 2))
        G *= vol[:, None, None]
        I, J = np.repeat(T, 4, 1).ravel(), np.tile(T, (1, 4)).ravel()
        S = coo_matrix((G.ravel(), (I, J)), shape=(n, n)).tocsr()
        M = diags(np.bincount(T.ravel(), np.repeat(vol / 4, 4), n))
    v, U = eigsh(S.tocsc(), 24, M.tocsc(), sigma=-1e-3, ncv=90)
    o = np.argsort(v)
    return v[o], U[:, o]


def report(v):
    a, b = v[1:5], v[5:14]
    return dict(first_four=float(np.ptp(a) / a.mean()), next_nine=float(np.ptp(b) / b.mean()), ratio=float(b.mean() / a.mean()))


if __name__ == "__main__":
    out = []
    for p in sys.argv[1:]:
        T = np.loadtxt(p, int)
        u, T = np.unique(T, return_inverse=True)
        T = orient(T.reshape(-1, 4))
        n = len(u)
        v, U = notes(T)
        before = report(v)
        x = U[:, 1:5] * np.sqrt(n)
        x /= np.linalg.norm(x, axis=1)[:, None]
        if np.linalg.det(x[T]).sum() < 0:
            x[:, 0] *= -1
        d0 = np.linalg.det(x[T])
        full = 2 * np.pi**2 * 6 / len(T)
        rec = dict(file=os.path.basename(p), texts=n, families=len(T), before=before, folded_start=int((d0 <= 0).sum()))
        work = os.environ.get("WORK", ".")  # exchange with the C++ helper unfold (compiled in WSL)
        f = os.path.join(work, "uf_in_" + os.path.basename(p))
        with open(f, "w", newline="\n") as h:
            h.write(f"{n} {len(T)}\n")
            np.savetxt(h, x, "%.15g")
            np.savetxt(h, T, "%d")
        w = lambda q: "/mnt/c" + os.path.abspath(q)[2:].replace("\\", "/")
        r = subprocess.run(["wsl", "bash", "-c", f"~/u41/unfold71 '{w(f)}' '{w(f)}.out' {os.environ.get('SECONDS71', '60')}"], capture_output=True, text=True)
        log = [q for q in r.stderr.splitlines() if "folded" in q or "end" in q]
        z = np.loadtxt(f + ".out")
        d = np.linalg.det(z[T])
        hist = [int((d <= 0).sum())]
        print(log[-3:])
        e = np.unique(np.concatenate([np.sort(T[:, q], 1) for q in PR]), axis=0)
        l = np.arccos(np.clip((z[e[:, 0]] * z[e[:, 1]]).sum(1), -1, 1))
        rec.update(folded=hist[-1], volume_sum=float(d.sum() / (6 * 2 * np.pi**2)), length_spread=float(l.std() / l.mean()), length_range=[float(np.percentile(l, q) / l.mean()) for q in (1, 99)])
        rec["after"] = report(notes(T, z)[0])  # folded families count with their size
        out.append(rec)
        print(rec, flush=True)
        json.dump(out, open("../data/toe_pass13147_sphere" + os.environ.get("TAG", "") + ".json", "w"), indent=1)
