"""Pass 12956: every fixed down-sector centre ordering (6 permutations) under mass-informed eps."""
from pathlib import Path
src = Path(__file__).with_name("toe_pass12956_three_center_fair_null.py").read_text()
exec(src.split("res = {}")[0])
import json, itertools
out = {}
for perm in itertools.permutations(range(3)):
    hits = []; Vs = []
    for _ in range(2500):
        y = rng.random((3, 4))
        def shift():
            v = rng.normal(size=4); return rng.uniform(0, 0.1) * v / np.linalg.norm(v)
        sQ, su, sd = shift(), shift(), shift()
        eu = 10 ** rng.uniform(np.log10(.002), np.log10(.004)); ed = 10 ** rng.uniform(np.log10(.025), np.log10(.1))
        cu, cd = coeffs(eu), coeffs(ed)
        L = ev(y + sQ)
        Yu = L.conj().T @ np.diag(cu) @ ev(y + su).conj(); Yd = L.conj().T @ np.diag(cd[list(perm)]) @ ev(y + sd).conj()
        p, J = obs(Yu, Yd); hits.append(np.all(np.abs(p - OBS) < 0.5)); Vs.append(10 ** p[4:7])
    Vs = np.array(Vs)
    out[str(perm)] = dict(P_all7=float(np.mean(hits)), V_median=np.median(Vs, 0).round(4).tolist())
    print(perm, out[str(perm)], flush=True)
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12956_ordering_scan.json").write_text(json.dumps(out, indent=1))
