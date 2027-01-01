"""Pass 13188 B: tension of a folded point.  plane turned by one third around a point, E8 turned by P at the same time (P^3 = 1).  walks that turn around the point: tension = -1/2 sum_{k=1,2} (1/3)(1/3) S_k int_{1/L^2} ds/s (4 pi s)^-2 = -S L^4 / (288 pi^2) ... S = (boson - fermion trace of the turn on ten dimensional states) x trace of P on E8.
 L = shortest walk scale.  needed tension -5 C / R^4 (13184)."""
import itertools, json
import numpy as np
import toe_pass13187_parent as P
import toe_pass13188_turns as T
def spins(tw):                                                           # twist (t1,t2,t3) in full turns on vector and spinor of SO(8)
    v = 2 + 2 * sum(np.cos(2 * np.pi * t) for t in tw); t4 = (*tw, 0); s = sum(np.exp(1j * np.pi * np.dot(e, t4)) for e in itertools.product((1, -1), repeat=4) if np.prod(e) > 0); return float(v), float(s.real)
if __name__ == "__main__":
    _, ph = T.turns(); tr = 8 + np.where(ph == 0, 1., -.5).sum(1); val, cnt = np.unique(tr, return_counts=True); un = {float(v): int(8 + (ph[np.argmax(tr == v)] == 0).sum()) for v in val}
    need = {k: 5 * z["C"] * 3.12e17 ** 4 for k, z in json.load(open("../data/toe_pass13184_tension.json")).items()}; o = dict(turns_of_E8={str(v): dict(number=int(c), forces=un[v]) for v, c in zip(val.tolist(), cnt.tolist())}, folds={}, needed={k: float(v ** .25) for k, v in need.items()})
    for n, tw in (("one plane", (2 / 3, 0, 0)), ("two planes", (1 / 3, -1 / 3, 0)), ("three planes", (1 / 3, 1 / 3, -2 / 3))):
        v, s = spins(tw); o["folds"][n] = dict(boson=v, fermion=s, **{"P trace %g" % x: dict(S=(v - s) * x, coefficient=-(v - s) * x * 2 / 9 / 2 / 2 / (4 * np.pi) ** 2) for x in val.tolist()})
    c = -o["folds"]["one plane"]["P trace 5"]["coefficient"]; o["scale_L_needed_GeV"] = {k: float((v / c) ** .25) for k, v in need.items()}; print(json.dumps(o)); json.dump(o, open("../data/toe_pass13188_fold.json", "w"), indent=1)
