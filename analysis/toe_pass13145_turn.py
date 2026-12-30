"""Pass 13145b2: curvature from turning.  Carry the directions around every trio; the turn about the trio's own axis divided by its area is the
curvature there.  Sphere of radius r: 1/r^2, with r taken from the sound waves; flat: 0.   usage: turn.py (PAIRFILE|A15 LABEL RADIUS) ..."""
import json
import sys

import numpy as np
from scipy.spatial.transform import Rotation
from toe_pass13145_frames import world

if __name__ == "__main__":
    out = {}
    for path, lab, rad in zip(sys.argv[1::3], sys.argv[2::3], sys.argv[3::3]):
        w = world(path, int(rad))
        e, R = w["e"], w["R"]
        pid = {(int(a), int(b)): p for p, (a, b) in enumerate(e)}
        d = (w["vi"] - np.einsum("pab,pb->pa", R, w["vj"])) / 2
        nb = [set() for _ in range(w["n"])]
        for a, b in e.tolist():
            nb[a].add(b)
            nb[b].add(a)
        tri = np.array([(a, b, c) for a, b in e.tolist() for c in nb[a] & nb[b] if c > b])
        ab, bc, ac = (np.array([pid[int(x), int(y)] for x, y in tri[:, c]]) for c in ([0, 1], [1, 2], [0, 2]))
        H = R[ab] @ R[bc] @ R[ac].transpose(0, 2, 1)
        v = Rotation.from_matrix(H).as_rotvec()
        n = np.cross(d[ab], d[ac]) / 2
        area = np.linalg.norm(n, axis=1)
        ok = np.linalg.norm(v, axis=1) < 1
        turn = (v * n).sum(1) / area
        k = float(turn[ok].sum() / area[ok].sum())
        s = json.load(open(f"../data/toe_pass13145_frames_{lab}.json"))["balanced"]["radius"]
        out[lab] = dict(curvature=k, from_sound=1 / s**2, scatter=float(turn[ok].std() / area.mean()), used=float(ok.mean()))
        print(lab, out[lab], flush=True)
    json.dump(out, open("../data/toe_pass13145_turn.json", "w"), indent=1)
