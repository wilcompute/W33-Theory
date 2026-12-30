"""Pass 13147b: does the filled sea bend space?  Lengths stretched by exp(phi), phi = eps cos(q x), on the A15 floor.  Exact rule for a massless electron:
H -> exp(-phi/2) H exp(-phi/2).  Sea energy = minus the sum of the positive levels.  Second order in eps, per text: E2(q) = A + B q^2 + ...
Einstein's law with attraction needs B < 0:  energy = - (1/16 pi G) 2 (grad phi)^2  ->  B = - (1/16 pi G) * (volume per text)  (mean of 2 q^2 sin^2 / 2)."""
import json

import numpy as np
from toe_pass13144_twin import AB, B, C, E, F, K, L, al, be

if __name__ == "__main__":
    out = []
    for r in (1.0, 0.5):
        for LX in (8, 12, 16):
            pos = np.concatenate([F[:, 0] + c for c in range(LX)])
            hop = []
            for (a, b), e, w, l, bb in zip(AB, E, C, L, B):
                h = w * (-1j * np.tensordot(e, al, 1) - r * l * be) / 2
                hop.append((a, b, e, h, bb[2], r * w * l / 2))

            def sea(ky, kz, kx, phi):
                H = np.zeros((4 * K * LX,) * 2, complex)
                for a, b, e, h, sx, st in hop:
                    z = h * np.exp(1j * (e @ np.array([kx, ky, kz])))
                    for c in range(LX):
                        i, j = c * K + a, ((c + sx) % LX) * K + b
                        H[4 * i : 4 * i + 4, 4 * j : 4 * j + 4] += z
                        H[4 * i : 4 * i + 4, 4 * i : 4 * i + 4] += st * be
                s = np.exp(-phi / 2).repeat(4)
                e = np.linalg.eigvalsh(H * s[:, None] * s[None, :])
                return -e[e > 0].sum() / (K * LX)

            g = 4
            ks = (np.arange(g) + 0.5) * 2 * np.pi / g
            ks = [(a, b) for i, a in enumerate(ks[: g // 2]) for b in ks[: g // 2]]
            kx = [np.pi / LX * 0.5, np.pi / LX * 1.5]
            for nq in (1, 2, 3):
                q = 2 * np.pi * nq / LX
                ep = 0.05
                e2 = 0
                for a, b in ks:
                    for x in kx:
                        v = [sea(a, b, x, t * np.cos(q * pos)) for t in (-ep, 0, ep)]
                        e2 += (v[0] + v[2] - 2 * v[1]) / (2 * ep**2)
                e2 /= len(ks) * len(kx)
                out.append(dict(wilson=r, LX=LX, q=q, E2=float(e2), E0=float(v[1])))
                print({a: round(b, 5) for a, b in out[-1].items()}, flush=True)
            json.dump(out, open("../data/toe_pass13147_sea.json", "w"), indent=1)
