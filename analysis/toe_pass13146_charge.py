"""Pass 13146d: does a gap carry charge?  Filled sea of the single electron (frames from partners) on the A15 torus 4^3, perfect and with one or two texts
missing: charge at each text = filled weight - 2.   Reason for zero: G = sigma_y x 1 turns every filled state into an empty one at the same place."""
import json

import numpy as np
import toe_pass13145_frames as F
from toe_pass13140_cell import torus
from toe_pass13140_defect import World
from toe_pass13143_expand import deaths, part

if __name__ == "__main__":
    out = []
    T, X, A = torus("A15", 4)
    for gaps in (0, 1, 2):
        W = World(T, 0)
        for g in range(gaps):
            P = part(W)
            v = 2 + 8 * 21 if g == 0 else next(iter(P[last]))
            c, last, st, nw = min(deaths(W, v, P), key=lambda x: x[0])
            for t in st:
                W.sub(t)
            for t in nw:
                W.add(t)
        e = sorted(W.e)
        p = f"../data/_tmp_gap_{gaps}.txt"
        open(p, "w").write("x\n" + "\n".join(f"{a} {b} 0" for a, b in e))
        w = F.world(p)
        box = {}
        keep = F.splu

        def grab(M, **k):
            box["M"] = M
            raise StopIteration

        F.splu = grab
        try:
            F.electron(w, True)
        except StopIteration:
            pass
        F.splu = keep
        M = box["M"].toarray()
        n = w["n"]
        D, Wl = (M + M.conj().T) / 2, (M - M.conj().T) / 2j
        r = dict(gaps=gaps, texts=int(n), mirror_clash=w["info"]["mirror_clash"], sign_clash=w["info"]["sign_clash"])
        for push in (0.0, 0.3):  # push: an even potential that breaks the mirror between filled and empty (control)
            m = 0.4
            V = push * np.eye(2 * n)
            K = 0.3 * (Wl @ Wl if push else 0 * Wl)
            H = np.block([[Wl + m * np.eye(2 * n) + K, D], [D, -Wl - m * np.eye(2 * n) + K]])
            ev, U = np.linalg.eigh(H)
            q = (abs(U[:, : 2 * n]) ** 2).sum(1)
            q = q[: 2 * n].reshape(n, 2).sum(1) + q[2 * n :].reshape(n, 2).sum(1) - 2
            r["charge_most" if not push else "control_most"] = float(abs(q).max())
            if not push:
                r["lowest_positive"] = float(ev[2 * n])
        out.append(r)
        print(r, flush=True)
    json.dump(out, open("../data/toe_pass13146_charge.json", "w"), indent=1)
