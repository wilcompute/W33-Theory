"""Pass 13206 E: one member with complex numbers that must fit ten numbers: the eight of 13205, V_td, and the matter antimatter number J, with all coloured partners heavy.
 usage: part secs start [resume]   start = A (the four optional terms large), q (the two knobs of 13205), m (between) ->  Temp/cevo_part.json ;  join -> data.   existence, not prediction."""
import sys, json, glob, time
import numpy as np
T = "C:/Users/wiljd/AppData/Local/Temp/"; D = "../data/toe_pass13206_evolve.json"
S = dict(A=[-1.5, -1.5, 0, 0, 0, 0, 0], q=[-2, -3.5, 0, -2, -2, 0, -2.], m=[-1.5, -2.5, 0, -1, -.5, 0, -1.])
if __name__ == "__main__":
    if sys.argv[1] == "join":
        r = sorted([json.load(open(f)) for f in glob.glob(T + "cevo_[0-9]*.json")], key=lambda x: x["cost"]); json.dump(r, open(D, "w"), indent=1)
        for x in r: print(x["start"], x["tried"], "cost %.3f" % x["cost"], "worst x%.2g" % x["worst"], {k: "%.2g" % v for k, v in x["x"].items() if isinstance(v, float)}, np.round(x["power"], 1))
        sys.exit()
    import toe_pass13206_complex as C
    part, secs, st = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; r = np.random.default_rng(part + 90); t0 = time.time(); tried = 0; best = (99.,)
    def go(u, g):
        try: x = C.one(u, g)
        except (ValueError, IndexError, TypeError, np.linalg.LinAlgError): return 99., None
        return (C.cost(x) if x["bars"] == [4, 3] else 99.), x
    def save(): json.dump(dict(start=st, tried=tried, cost=best[0], worst=float(10 ** C.fac(best[3]).max()), power=best[2].tolist(), dice=best[1].tolist(), x=best[3]), open(T + "cevo_%d.json" % part, "w"))
    if len(sys.argv) > 4: y = json.load(open(T + "cevo_%s.json" % sys.argv[4])); g, u = np.array(y["dice"]), np.array(y["power"]); c, x = go(u, g); best = (c, g, u, x); tried = y["tried"]
    h = .25; good = 0
    while time.time() - t0 < secs:
        tried += 1
        if len(sys.argv) < 5 and time.time() - t0 < secs * .2: g, u = r.normal(size=800), np.array(S[st]) + r.normal(size=7) * .3
        else:
            m = r.random(800) < r.choice([.03, .2, 1.]); g = best[1] + h * r.choice([.2, 1., 2.]) * m * r.normal(size=800); u = best[2] + h * r.normal(size=7) * (r.random(7) < .4)
        c, x = go(u, g)
        if c < best[0]: best = (c, g, u, x); h = min(h * 1.25, .6); save()
        elif time.time() - t0 > secs * .2: h = max(h * .97, .02)
