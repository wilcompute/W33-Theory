"""Pass 13149c: dents in a growing round world.  All lengths l = a(t) l0 (1 + h): the kinetic part of the law grows like a^3, the pull of the dents
like a, so (a^3 h')' + w^2 a h = 0 with the pitch w^2 of 13148 (8, 15, 24 for size 1).  Size: Einstein's round world with resting matter and a
constant push, a'^2 = (a - 1)^2 (a + 2) / (3 a): at rest for a = 1, let go at 1.01 it grows (1917, Eddington 1930)."""
import json

import numpy as np
from scipy.integrate import solve_ivp

if __name__ == "__main__":
    out = []
    ad = lambda a: np.sqrt((a - 1) ** 2 * (a + 2) / (3 * a))
    for w2 in (8.0, 15.0, 24.0, 48.0):
        f = lambda t, y: [ad(y[0]), y[2] / y[0] ** 3, -w2 * y[0] * y[1], y[4] / y[0] ** 3, -w2 * y[0] * y[3]]
        s = solve_ivp(f, (0, 30), [1.01, 1, 0, 0, np.sqrt(w2) * 1.01**2], rtol=1e-10, atol=1e-12, dense_output=True, method="DOP853")
        assert s.success
        t = np.linspace(0, 30, 6001)
        y = s.sol(t)
        amp = np.sqrt(y[1] ** 2 + y[3] ** 2)
        rec = dict(pitch=w2, rows=[])
        for a in (1.01, 1.5, 2, 3, 5, 10, 30, 1000):
            k = int(np.argmin(abs(y[0] - a)))
            rec["rows"].append([float(y[0][k]), float(t[k]), float(amp[k])])
        rec["final"] = float(amp[-1])
        rec["size_end"] = float(y[0][-1])
        out.append(rec)
        print(w2, np.round(rec["rows"], 3).tolist(), "final", round(rec["final"], 4))
    json.dump(out, open("../data/toe_pass13149_grow.json", "w"), indent=1)
