r"""Pass 12843 -- panel model on the W(3,3) incidence graph.
(1) Kinetic preference: the 8th-order ring exchange -t sum_oct (flip) favours (in the Perron sense) 2-factors with many
    flippable apartments.  CP-SAT: maximum number of alternating apartments over all 2-factors; value on each of the
    14 PSp(4,3) tiling-orbit representatives.
(2) Systematic ergodicity test: enumerate all 10- and 12-cycles of the incidence graph, classify under PSp(4,3), and for
    every orbit test octagon-flip connectivity F -> F xor C for random 2-factors F in which C alternates.
"""
import json, os, sys, time, random, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
exec(open(os.path.join(HERE, "explore_pass12841c_dump_apartments.py")).read().split("with open")[0])
res = {}
inc = [[fid[(p, l)] for l in range(40) if p in lines[l]] for p in range(40)] + [[fid[(p, l)] for p in sorted(lines[l])] for l in range(40)]
from ortools.sat.python import cp_model
def alt(F, cyc):
    s = F[cyc]; return (s[0::2].all() and not s[1::2].any()) or (s[1::2].all() and not s[0::2].any())
def nflip(F): return sum(alt(F, np.array(c)) for c in octs)
# (1) max flippable
m = cp_model.CpModel(); x = [m.NewBoolVar("") for _ in range(160)]
for g in inc: m.Add(sum(x[e] for e in g) == 2)
ys = []
for c in octs:
    for par in (0, 1):
        y = m.NewBoolVar(""); ys.append(y)
        for k, e in enumerate(c):
            if (k % 2) == par: m.AddImplication(y, x[e])
            else: m.AddImplication(y, x[e].Not())
m.Maximize(sum(ys))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 600; s.parameters.num_workers = 8
st = s.Solve(m)
Fmax = np.array([s.Value(v) for v in x], dtype=bool)
res["max_flippable"] = dict(status=s.StatusName(st), value=int(s.ObjectiveValue()), bound=float(s.BestObjectiveBound()), check=int(nflip(Fmax)))
print("max flippable", res["max_flippable"], flush=True)
orb = json.load(open(os.path.join(ROOT, "data", "explore_pass12842_tiling_orbits_hard_flips.json")))["tiling_orbits"]["orbits"]
tf = []
for o in orb:
    F = np.zeros(160, bool)
    for k in o["representative"]:
        for e in octs[k]: F[e] = True
    tf.append(dict(size=o["size"], stabiliser=o["stabiliser_order"], flippable=int(nflip(F))))
res["tiling_orbit_flippability"] = tf
print("tilings", tf, flush=True)
# is the maximum attained by a tiling?  cycle structure of Fmax
def cycle_lengths(F):
    adj = {}
    for e in np.nonzero(F)[0]:
        p, l = flags[e]; adj.setdefault(("p", p), []).append(("l", l)); adj.setdefault(("l", l), []).append(("p", p))
    seen, out = set(), []
    for v in adj:
        if v in seen: continue
        n, prev, cur = 0, None, v
        while True:
            seen.add(cur); n += 1
            nxt = [w for w in adj[cur] if w != prev][0] if prev is not None else adj[cur][0]
            prev, cur = cur, nxt
            if cur == v: break
        out.append(n)
    return sorted(out)
res["max_flippable"]["cycle_lengths"] = cycle_lengths(Fmax)
print("Fmax cycles", res["max_flippable"]["cycle_lengths"], flush=True)
# (2) cycles
V = 80
vadj = [[] for _ in range(V)]
for e, (p, l) in enumerate(flags): vadj[p].append((40 + l, e)); vadj[40 + l].append((p, e))
def cycles(L):
    out = set()
    for v0 in range(V):
        stack = [(v0, [v0], [])]
        while stack:
            v, path, es = stack.pop()
            if len(es) == L - 1:
                for w, e in vadj[v]:
                    if w == v0: out.add(frozenset(es + [e]))
                continue
            for w, e in vadj[v]:
                if w > v0 and w not in path: stack.append((w, path + [w], es + [e]))
    return out
pid = {p: i for i, p in enumerate(pts)}
def norm(v):
    f = next(t for t in v if t); inv = 1 if f == 1 else 2
    return tuple((t * inv) % 3 for t in v)
def transvection(v): return [pid[norm(tuple((q[i] + om(q, v) * v[i]) % 3 for i in range(4)))] for q in pts]
lineset = {L: i for i, L in enumerate(lines)}
def edge_perm(g):
    lg = [lineset[frozenset(g[p] for p in L)] for L in lines]
    return [fid[(g[p], lg[l])] for (p, l) in flags]
rng = random.Random(3)
def closure_size(gs):
    G = {tuple(range(40))}; fr = [tuple(range(40))]
    while fr:
        nw = []
        for h in fr:
            for g in gs:
                k = tuple(g[h[i]] for i in range(40))
                if k not in G: G.add(k); nw.append(k)
        fr = nw
        if len(G) > 26000: break
    return len(G)
while True:
    gs = [transvection(pts[rng.randrange(40)]) for _ in range(4)]  # >= 4: transvection vectors must span F_3^4
    if closure_size(gs) == 25920: break
egens = [edge_perm(g) for g in gs]
octset = {frozenset(c) for c in octs}
def order_cycle(C):
    # return the edge list of C in cyclic order
    es = list(C); adjv = {}
    for e in es:
        p, l = flags[e]; adjv.setdefault(p, []).append((40 + l, e)); adjv.setdefault(40 + l, []).append((p, e))
    v0 = flags[es[0]][0]; order = []; prev = None; v = v0; preve = None
    while True:
        (w1, e1), (w2, e2) = adjv[v]
        w, e = (w1, e1) if e1 != preve else (w2, e2)
        order.append(e); preve = e; v = w
        if v == v0: break
    return order
def random_completion(order, seed):
    m = cp_model.CpModel(); x = [m.NewBoolVar("") for _ in range(160)]
    for g in inc: m.Add(sum(x[e] for e in g) == 2)
    for k, e in enumerate(order): m.Add(x[e] == (1 if k % 2 == 0 else 0))
    wv = np.random.default_rng(seed).integers(0, 1000, 160)
    m.Minimize(sum(int(wv[i]) * x[i] for i in range(160)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 10; s.parameters.random_seed = seed % 1000
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return np.array([s.Value(v) for v in x], dtype=bool)
def connect(F, G, rnd, maxsteps=100000):
    F = F.copy(); d = int((F != G).sum()); T = 1.5
    for step in range(maxsteps):
        if d == 0: return step
        cand = [k for k in range(len(octs)) if alt(F, np.array(octs[k]))]
        cyc = octs[rnd.choice(cand)]
        newF = F.copy(); newF[cyc] = ~newF[cyc]; nd = int((newF != G).sum())
        if nd <= d or rnd.random() < np.exp(-(nd - d) / T): F, d = newF, nd
        T = max(0.4, T * 0.999)
    return None
cyc_res = {}
rnd = random.Random(9)
for L in (8, 10, 12):
    t0 = time.time(); Cs = list(cycles(L)); idx = {c: i for i, c in enumerate(Cs)}
    parent = list(range(len(Cs)))
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for eg in egens:
        for i, c in enumerate(Cs):
            j = idx[frozenset(eg[e] for e in c)]; a, b = find(i), find(j)
            if a != b: parent[a] = b
    orbs = {}
    for i in range(len(Cs)): orbs.setdefault(find(i), []).append(i)
    info = dict(n_cycles=len(Cs), n_orbits=len(orbs), orbit_sizes=sorted(len(v) for v in orbs.values()), seconds=round(time.time() - t0, 1))
    print("cycles", L, info, flush=True)
    if L > 8:
        tests = []
        for r, mem in orbs.items():
            order = order_cycle(Cs[mem[0]])
            for t in range(4):
                F = random_completion(order, 77 * t + len(tests))
                if F is None: tests.append(dict(orbit=len(mem), completion=False)); continue
                G = F.copy(); G[order] = ~G[order]
                stp = connect(F, G, rnd)
                tests.append(dict(orbit_size=len(mem), completion=True, steps=stp))
        info["tests"] = tests
        info["connected"] = sum(t.get("steps") is not None for t in tests if t.get("completion"))
        info["completions"] = sum(bool(t.get("completion")) for t in tests)
        print("tests", L, info["connected"], info["completions"], flush=True)
    cyc_res[str(L)] = info
res["cycle_orbits"] = cyc_res
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12843_flippability_cycle_orbits.json"), "w"), indent=1, default=float)
print("done")
