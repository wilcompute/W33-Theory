"""Pass 13194 C: search for a coupled pair of doublets without a coloured twin.  random zero patterns in the maps, all 420 charge assignments.
 wanted: tens with charge +-1 (triplets) absent, tens with charge +-2 (doublets) present AND not exact (coker of last map), so that they couple."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13194_higgs as H
F.P = H.P = 101
def cases():
    for o in itertools.combinations(range(5), 3):
        for be in itertools.combinations_with_replacement(range(5), 5):
            for ga in itertools.combinations_with_replacement(range(5), 3):
                if (sum(be) + sum(o) - sum(ga)) % 5 == 0: yield o, be, ga
def sparse(o, be, ga, r, pz):
    M = r.integers(1, F.P, (3, 5)) * (r.random((3, 5)) > pz[0]); b = F.V(be, o, ga, 0, M, None)
    bad = [c for c, u in enumerate(b.un) if r.random() < pz[1 if u[0] == "F" else 2]]; C = b.K[:, bad].T % F.P
    N = F.null(C, len(b.K)) if len(bad) else np.eye(len(b.K), dtype=np.int64)
    if not len(N): return None
    b.K = N @ b.K % F.P; b.setx(r.integers(0, F.P, len(N))); return b
def points(z): return z[-1] == 0 or (len(z) >= 3 and z[-1] == z[-2] == z[-3])
def small(b):                                                              # cheap: g on the line, families
    if b.dual() != [0, 2, 0]: return False
    f = b.fam(); return f[0] == 0 and f[1] == 17
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); r = np.random.default_rng(100 + part); A = list(cases()); t0 = time.time(); n = 0; R = []; good = 0; st = {}
    while time.time() - t0 < sec:
        o, be, ga = A[r.integers(len(A))]; b = sparse(o, be, ga, r, r.choice([0, .15, .3, .5, .7], 3)); n += 1
        if b is None or not small(b): continue
        good += 1; t1 = b.tens(1)[0]; t2 = b.tens(2)[0]; t3 = b.tens(3)[0]; k = (t1[2], t2[2], t2[3], t3[3]); st[str(k)] = st.get(str(k), 0) + 1
        if t1[2] >= t2[2] or not (t2[3] or t3[3]) or t1[1] or t2[1]: continue
        on = b.onto(7)
        if not (points(on[0]) and points(on[1])): continue
        Y = {nm: [F.rank(y) for y in H.yukawa(b, H.MODE[x], H.MODE[z])] for nm, x, z in (("Qu", "Q", "u"), ("Qd", "Q", "d"), ("LN", "L", "N"), ("Le", "L", "e"))}
        left = [x for x in range(5) if x not in [(-t) % 5 for t in o]]
        R.append(dict(o=o, be=be, ga=ga, left=left, by=[b.tens(c)[0][2] for c in range(5)], h0=[b.tens(c)[0][1] for c in range(5)], onto=on, Y=Y, M=b.M.tolist(), q=[{str(k): v for k, v in q.items()} for q in b.q], f=[[{str(k): v for k, v in x.items()} for x in row] for row in b.f]))
    json.dump(dict(n=n, good=good, stat=st, R=R), open("C:/Users/wiljd/AppData/Local/Temp/fat_%d.json" % part, "w")); print(part, n, good, len(R), sorted(st.items(), key=lambda x: -x[1])[:14])
