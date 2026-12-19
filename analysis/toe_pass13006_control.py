"""Pass 13006, part 3.  Trial control for the texture search: the same 356 two-prediction textures fitted to random CKM targets (real quark masses kept; |Vus|, |Vcb| log-uniform, |Vub| between .1 and 1 of their product, phase uniform), same precision."""
from toe_pass13006_texture import *
from scipy.stats import chi2
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); S = [t for t in enum(8, 8)]; f = os.path.join(ROOT, "data", "toe_pass13006_control.json"); O = json.load(open(f)) if os.path.exists(f) else {}
    with Pool(7) as p:
        for s in range(a, b):
            if str(s) in O: continue
            T = target(s); R = sorted(((r[2], r[0]) for r in p.imap_unordered(fit, [(t, s, 1000, T) for t in S], chunksize=4)), key=lambda r: r[0]); O[str(s)] = dict(target=T[0].tolist(), best=R[:6]); json.dump(O, open(f, "w")); print(s, np.round(T[0], 2), [round(r[0], 1) for r in R[:5]], flush=True)
