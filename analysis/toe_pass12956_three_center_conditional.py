"""Pass 12956: three-centre texture with eps_u, eps_d fixed to the mass-preferred bands (like-for-like with the
textbook FN null, whose charges are chosen to fit masses): eps_u in [0.002,0.004], eps_d in [0.025,0.1]."""
from pathlib import Path
src = Path(__file__).with_name("toe_pass12956_three_center_fair_null.py").read_text()
exec(src.split("res = {}")[0])
import json
def draw_c(variant):
    y = rng.random((3, 4))
    def shift():
        v = rng.normal(size=4); return rng.uniform(0, 0.1) * v / np.linalg.norm(v)
    sQ, su, sd = shift(), shift(), shift()
    eu = 10 ** rng.uniform(np.log10(.002), np.log10(.004)); ed = 10 ** rng.uniform(np.log10(.025), np.log10(.1))
    cu, cd = coeffs(eu), coeffs(ed)
    pd = np.arange(3) if variant == "same_order" else rng.permutation(3)
    L = ev(y + sQ)
    Yu = L.conj().T @ np.diag(cu) @ ev(y + su).conj(); Yd = L.conj().T @ np.diag(cd[np.argsort(pd)]) @ ev(y + sd).conj()
    return obs(Yu, Yd)
out = {}
for variant in ["same_order", "independent_order"]:
    hits = []; fails = np.zeros(7); Vs = []
    for _ in range(4000):
        p, J = draw_c(variant); m = np.abs(p - OBS); hits.append(np.all(m < 0.5)); fails += m >= 0.5; Vs.append(p[4:7])
    Vs = 10 ** np.array(Vs)
    out[variant] = dict(P_all7=float(np.mean(hits)), P_masses4=None, fail_fraction=dict(zip(names, (fails / 4000).round(3).tolist())),
                        Vus_median=float(np.median(Vs[:, 0])), Vcb_median=float(np.median(Vs[:, 1])), Vub_median=float(np.median(Vs[:, 2])))
    print(variant, out[variant], flush=True)
out["FN_textbook_reference_P"] = 0.20
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12956_three_center_conditional.json").write_text(json.dumps(out, indent=1))
