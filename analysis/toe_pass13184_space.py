"""Pass 13184 B: three families (27,3) at one point of a circle on which E6 is broken by the order three turn.
 (1) anomalies of the light left-handed states: E6 -> SU(3)^3 x SU(3)_F.  (2) do the strengths meet if the lepton or antiquark nine is light instead?  (3) decay and axion numbers of 2Q + 2D."""
import json
import numpy as np
import toe_pass13182_unify as U
N27 = [(3, -3, 1), (1, 3, -3), (-3, 1, 3)]; an = lambda reps, i: sum(np.prod([abs(x) for j, x in enumerate(r) if j != i]) * np.sign(r[i]) * (abs(r[i]) == 3) for r in reps)
fam = [r + (3,) for r in N27]; neutral = [(1, 1, 1, -3)] * 27
B = dict(Q=np.array([2 / 15, 2, 4 / 3]), D=np.array([4 / 15, 0, 2 / 3]), U=np.array([16 / 15, 0, 2 / 3]), L=np.array([2 / 5, 2 / 3, 0]), E=np.array([4 / 5, 0, 0]))
nine = dict(quarks=B["Q"] + B["D"], antiquarks=B["U"] + 2 * B["D"], leptons=3 * B["L"] + B["E"])
if __name__ == "__main__":
    o = dict(anomaly_families=[int(an(fam, i)) for i in range(4)], anomaly_with_neutral=[int(an(fam + neutral, i)) for i in range(4)], meets={})
    for k, b in nine.items():
        best = None
        for n in (1, 2, 3, 4):
            for lm in np.linspace(3, 17, 141):
                for lM in np.linspace(16, 17.4, 29):
                    if lM > lm: v = U.A - U.B / 2 / np.pi * (lM * np.log(10) - np.log(U.MZ)) - n * b / 2 / np.pi * (lM - lm) * np.log(10); c = (float(np.ptp(v)), n, float(lm), float(lM)); best = c if v.min() > 1 and (best is None or c < best) else best
        o["meets"][k] = dict(smallest_mismatch=best[0], sets=best[1], log10_mass=best[2], log10_meet=best[3])
    m = 8.2e7; h = 6.582e-25; o["coupling_to_decay_within_1s"] = float(np.sqrt(16 * np.pi * h / m)); q = dict(Q=(6, 3 * (4 / 9 + 1 / 9)), D=(3, 3 / 9)); o["axion"] = dict(E_over_N=float((q["Q"][1] + q["D"][1]) / (3 * .5)), walls=2 * 3)
    print(json.dumps(o)); json.dump(o, open("../data/toe_pass13184_space.json", "w"), indent=1)
