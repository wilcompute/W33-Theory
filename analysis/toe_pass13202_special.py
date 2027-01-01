"""Pass 13202 D: special coefficients.  part C took random coefficients on each set of monomials.  two kinds of special values can change a rank:
 (1) neutrino block of rank one: its 2 x 2 minors are binomials, so after rescaling the coordinates all its coefficients can be set to one;
 (2) another block that is 4 x 4 of full rank must have determinant zero: solved exactly for one coefficient (root of a polynomial of degree <= 4 mod p).
 left out: characters (roots of unity) in (1), and conditions that only make a field possible where the general one has a vanishing cubic."""
import json, sys, time
import numpy as np
import toe_pass13202_fields as D
import toe_pass13202_sextic as B
P = D.P; X_ = np.arange(P, dtype=np.int64)
def det(M):
    M = [[int(x) for x in r] for r in M]; f = lambda A: A[0][0] if len(A) == 1 else sum((-1) ** j * A[0][j] * f([r[:j] + r[j + 1:] for r in A[1:]]) for j in range(len(A)) if A[0][j]); return f(M) % P
def roots(v, I, t):
    y = []
    for x in range(5): v[t] = x; y.append(det(v[I]))
    c = [0] * 5
    for i in range(5):                                                    # Lagrange
        pol, den = [1], 1
        for j in range(5):
            if j != i: pol = [(a * -j + b) % P for a, b in zip(pol + [0], [0] + pol)]; den = den * (i - j) % P
        for k in range(5): c[k] = (c[k] + y[i] * pol[k] * pow(den, P - 2, P)) % P
    if not any(c): return None
    z = np.zeros(P, np.int64)
    for a in c[::-1]: z = (z * X_ + a) % P
    return [int(x) for x in np.nonzero(z == 0)[0] if x]
def run(sh, h, a, sec, rng):
    W = (h + 2 * sh) % 5; T, I = B.blocks(W); n = len(T); nu, upk = (-3 * a + sh) % 5, (a + sh) % 5; N = sorted(set(I[nu].ravel().tolist())); rest = [k for k in range(n) if k not in N]; C, ok = {}, []; t0 = time.time(); one = []
    for s in range(1, 2 ** len(N)):
        v = np.zeros(n); v[[N[i] for i in range(len(N)) if s >> i & 1]] = 1
        if np.linalg.matrix_rank(v[I[nu]]) <= 1: one.append([N[i] for i in range(len(N)) if s >> i & 1])
    J = [(x, [rest[i] for i in range(len(rest)) if s >> i & 1]) for x in [[]] + one for s in range(2 ** len(rest))]; tot = len(J); J = [J[i] for i in rng.permutation(tot)]; seen = 0
    for x, y in J:
        if time.time() - t0 > sec: break
        seen += 1
        for draw in range(8):
            v = np.zeros(n, np.int64); v[x] = 1; v[y] = rng.integers(1, P, len(y)); ks = [k for k in range(5) if k <= (W - k) % 5 and k not in (nu, (W - nu) % 5)]; used = set(x); bad = False; solved = 0
            for k in ks:
                if D.F.rank(v[I[k]]) < 4: continue
                fr = [t for t in y if t in I[k] and t not in used]; z = None
                for t in rng.permutation(fr)[:3]:
                    u = v.copy(); z = roots(u, I[k], int(t))
                    if z: v[int(t)] = z[0]; solved += 1; break
                if not z: bad = True; break
                used |= set(I[k].ravel().tolist())
            if not bad: break
        if bad: key = "no root in 8 draws"
        elif max(D.F.rank(v[I[k]]) for k in range(5)) > 3: key = "rank 4 left"
        elif D.F.rank(v[I[upk]]) < 2: key = "one up quark"
        else:
            class G:                                                       # hand the chosen coefficients to part C
                def __init__(s): s.q = [int(v[k]) for k in sup]
                def integers(s, a_, b_, size=None): return s.q.pop(0) if size is None and s.q else rng.integers(a_, b_, size)
            sup = [k for k in range(n) if v[k]]; r = D.test(sh, h, W, T, sup, G())
            if isinstance(r, str): key = r
            else: key = "ok"; ok.append(dict(support=[T[k] for k in sup], solved=solved, tables=D.tables(r[0], a, h)))
        C[key] = C.get(key, 0) + 1
    return dict(total=tot, seen=seen, result=C, ok=ok)
if __name__ == "__main__":
    J = [(0, 1, 1), (0, 1, 4)] + [(1, h, a) for h in range(1, 5) for a in range(1, 5) if 2 * a % 5 not in (h, 5 - h)]; part, sec = int(sys.argv[1]), float(sys.argv[2]); o = {}
    for j in J[part::5]:
        o[str(j)] = x = run(*j, sec, np.random.default_rng(part + 77)); S = {}
        for y in x["ok"]: S[str((y["tables"], y["solved"]))] = S.get(str((y["tables"], y["solved"])), 0) + 1
        print(j, x["seen"], "/", x["total"], x["result"], S, flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/sp_%d.json" % part, "w"))
