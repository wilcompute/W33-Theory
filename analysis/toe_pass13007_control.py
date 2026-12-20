"""Pass 13007, part 8.  Control for the 8-number quark model (up real, both heavy): random CKM matrices (seed 0 = data, must return 1.5), real masses.  Usage: n"""
from toe_pass13007_clean import *
X = np.array([.001077, .000975, .01015, .2436])
def one(sd):
    T = target(sd); rng = np.random.default_rng(sd); B = []
    for sg in itertools.product([1, -1], [1, -1]):
        S = diag(np.array(sg, float), "u", 1)
        for i in range(30):
            x = np.cbrt(rng.choice([-1, 1], 4) * (X * 10 ** rng.normal(0, .7, 4) if i % 2 else 10 ** rng.uniform([-4, -4, -4, -4], [0, 0, 0, 0])))
            try: B.append(2 * least_squares(res, x, args=(S, "u", [1, 1], T), x_scale="jac", max_nfev=60).cost)
            except Exception: pass
    return sd, min(B), np.exp(T[0][:3]).tolist() + [math.degrees(T[0][3])]
if __name__ == "__main__":
    n = int(sys.argv[1]); print("data", one(0)[1], flush=True); R = []
    with Pool(8) as P:
        for r in P.imap_unordered(one, range(1, n + 1), chunksize=2): R.append(r)
    R.sort(key=lambda r: r[1]); c = np.array([r[1] for r in R]); print("n", n, "below 1.5, 5, 10, 30:", [(c < k).sum() for k in (1.5, 5, 10, 30)]); [print(r) for r in R[:5]]
    json.dump(R, open(os.path.join(ROOT, "data", "toe_pass13007_control.json"), "w"))
