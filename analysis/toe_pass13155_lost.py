"""Pass 13155c: where does the message of an ended partnership go?  24 waves of a tidy world of 120 texts are each entangled with a witness outside the world (two-wave squeezed state, r = 1).
World and witnesses together are in a pure state, so entropy of a witness = what it still shares with the world.  Births as in whole.py (new pairs deaf to the ten longest waves).
Each end of a pair is one condition 'nothing pushes on it' = one answer read off the world.  Followed: every witness after every event; the kind of waves that lose; and what one end removes in total.
usage: lost.py SEED TICK ROUNDS BIRTHS"""
import json
import sys

import numpy as np
import toe_pass13155_whole as W


def bits(v):
    v = max(v, 0.5 + 1e-14)
    return float(((v + 0.5) * np.log(v + 0.5) - (v - 0.5) * np.log(v - 0.5)) / np.log(2))


class Seen(W.Whole):
    log = None

    def columns(f, B):
        super().columns(B)
        if f.log is not None:
            f.ref = f.ref @ B

    def norm(f):
        k = len(f.ref) // 2
        x, p = f.ref[:k], f.ref[k:]
        return super().norm() + 1j * (x.conj().T @ p - p.conj().T @ x)

    def shares(f):
        n = f.norm() * -f.sign
        k = len(f.ref) // 2
        s = (f.ref @ np.linalg.solve((n + n.conj().T) / 2, f.ref.conj().T)).real
        one = [bits(np.sqrt(np.linalg.det(s[np.ix_([a, a + k], [a, a + k])]))) for a in range(k)]
        J = np.block([[np.zeros((k, k)), np.eye(k)], [-np.eye(k), np.zeros((k, k))]])
        v = np.sort(abs(np.linalg.eigvals(1j * J @ s)))[::2]
        return one, float(sum(bits(z) for z in v))

    def end(f, e):
        if f.log is None:
            return super().end(e)
        a = f.shares()
        l = float(np.arccos(np.clip(f.Y[e[0]] @ f.Y[e[1]], -1, 1)))
        ok = super().end(e)
        if ok:
            b = f.shares()
            f.log.append(dict(kind="end", length=l, lost=[p - q for p, q in zip(a[0], b[0])], lost_all=a[1] - b[1]))
        return ok

    def begin(f, tr, rng):
        a = f.shares()
        ok = super().begin(tr, rng)
        if ok:
            b = f.shares()
            f.log.append(dict(kind="begin", lost_all=a[1] - b[1]))
        return ok


if __name__ == "__main__":
    seed, dt, rounds, births = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    W.Whole = Seen
    Seen.ref = np.zeros((0, 250))
    f = W.fresh(None, None, seed, dt, "deaf10", False)
    pick = np.r_[0:8, np.linspace(12, 249, 16).astype(int)]
    k, r = len(pick), 1.0
    x, p = np.array(list(f.x.values())), np.array([f.p[q] for q in f.x])
    big = np.zeros((f.nw, f.nw + k), complex)
    X, Q = np.c_[x, np.zeros((len(x), k))].astype(complex), np.c_[p, np.zeros((len(x), k))].astype(complex)
    f.ref = np.zeros((2 * k, f.nw + k), complex)
    for a, c in enumerate(pick):
        X[:, c], Q[:, c] = np.cosh(r) * x[:, c], np.cosh(r) * p[:, c]
        X[:, f.nw + a], Q[:, f.nw + a] = np.sinh(r) * x[:, c].conj(), np.sinh(r) * p[:, c].conj()
        g = np.array([1, f.sign * 1j]) / np.sqrt(2)
        f.ref[[a, a + k], c] = np.sinh(r) * g.conj()
        f.ref[[a, a + k], f.nw + a] = np.cosh(r) * g
    f.x = {q: X[z] for z, q in enumerate(f.x)}
    f.p = {q: Q[z] for z, q in enumerate(f.x)}
    f.nw += k
    f.b = {q: np.zeros(f.nw) for q in f.b}
    f.log = []
    s0 = f.shares()
    rng = np.random.default_rng(seed)
    made = 0
    for z in range(rounds):
        for u in rng.permutation(len(f.Y)):
            f.tent(int(u), (z + 1) * dt - f.t[u])
        for _ in range(min(2, births - made)):
            assert W.grow_step(f, rng, False)
            made += 1
    s1 = f.shares()
    ends = [q for q in f.log if q["kind"] == "end"]
    out = dict(args=sys.argv[1:], at_start_each=s0[0][0], at_start_all=s0[1], at_end_all=s1[1], waves=pick.tolist(), left=[b / a for a, b in zip(*[q[0] for q in (s0, s1)])], ends=ends, begin_worst=float(max((abs(q["lost_all"]) for q in f.log if q["kind"] == "begin"), default=0)), lost_all=[q["lost_all"] for q in ends], error=float(f.worst))
    print({a: (np.round(b, 4).tolist() if isinstance(b, list) and a != "ends" and a != "args" else b) for a, b in out.items() if a != "ends"})
    json.dump(out, open(f"../data/toe_pass13155_lost_{seed}_{births}.json", "w"), indent=1)
