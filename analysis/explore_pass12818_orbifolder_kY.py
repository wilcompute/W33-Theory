r"""Pass 12818 -- search C++ Orbifolder Z6-II spectra (with Wilson lines) for hypercharge directions with k_Y = 4/3.

The Orbifolder identifies hypercharge through an SU(5) embedding and normalises |t_Y|^2 = 5/6, i.e. it can only ever
report k_Y = 5/3.  Here we take its spectra (gauge group, U(1) generators t_i in R^16, left-chiral states with charges
q_i = p.t_i) and search ALL rational directions Y = sum c_i t_i inside the unbroken U(1)^n for which the net chiral
spectrum is exactly three MSSM families (Q, u^c, d^c, L, e^c) with everything else vectorlike, then compute
k_Y = 2 |Y|^2 (E8 roots have length^2 2; the SU(5) hypercharge gives 5/3).

Search: exact rational branch-and-bound.  Every (3,2) is a quark doublet (Y = 1/6); other states are branched over
small charge sets: (3bar,1) in {1/3,-2/3,-1/3,2/3}; (1,2) in {+-1/2, 0}; SM singlets in {0, +-1}; hidden-charged in
{0, +-1/2}; each new constraint must be independent; Y is complete when the constraint rows span the charge space.
Usage:  python explore_pass12818_orbifolder_kY.py DUMP.log [DUMP2.log ...]
"""
import json, os, re, sys, itertools
from fractions import Fraction as F
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def tok(x):
    x = x.strip()
    try:
        return int(x)
    except ValueError:
        return x                       # e.g. SO(8) 8_s, 8_c, 8_v: real representations


def nontriv(x):
    return x != 1


def frac(s):
    s = s.strip()
    return F(s) if s else F(0)


def parse_dump(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    blocks = txt.split("=== MODEL ")[1:]
    models = []
    for b in blocks:
        label = b.split(" ===")[0].strip()
        m = re.search(r'Gauge group in vev-configuration "[^"]*": (.*)', b)
        if not m:
            continue
        gg = m.group(1).strip()
        nonab = re.findall(r"(SU|SO|E)\((\d+)\)|(E\d)", gg)
        factors = [(a + "(" + n + ")") if a else e for a, n, e in nonab]
        factors = [f for f in factors if not f.startswith("U(")]
        gens = []
        g0 = b.find("U(1) generators:")
        if g0 >= 0:
            for line in b[g0:].splitlines()[1:]:
                mm = re.findall(r"\(([^)]*)\)", line)
                if len(mm) != 2:
                    if gens:
                        break
                    continue
                gens.append([frac(x) for x in (mm[0] + "," + mm[1]).split(",")])
        states = []
        s0 = b.find("print summary")
        for line in b[s0:].splitlines():
            mm = re.match(r"\s*(\d+)\s+\(([^)]*)\)_l\s+U\(1\)\s*:\s*\(([^)]*)\)", line)
            if mm:
                reps = tuple(tok(x) for x in mm.group(2).split(","))
                q = tuple(frac(x) for x in mm.group(3).split(","))
                states.append((int(mm.group(1)), reps, q))
            mm2 = re.match(r"\s*(\d+)\s+\(([^)]*)\)_l\s*$", line)
            if mm2 and not gens:
                states.append((int(mm2.group(1)), tuple(tok(x) for x in mm2.group(2).split(",")), ()))
        anom = re.search(r"First U\(1\) is anomalous", b) is not None
        models.append(dict(label=label, gauge=gg, factors=factors, gens=gens, states=states, anomalous_first=anom))
    return models


# ---------------------------------------------------------------- exact linear algebra
def rref_add(rows, piv, vec, val):
    """rows: list of (vector, value) in reduced form with pivots piv. Try to add constraint vec.c = val.
    Returns (new_rows, new_piv) or None if inconsistent; 'dep' if dependent & consistent."""
    v = list(vec); y = val
    for (r, ry), p in zip(rows, piv):
        if v[p] != 0:
            f = v[p]
            v = [a - f * b for a, b in zip(v, r)]; y = y - f * ry
    nz = [i for i, a in enumerate(v) if a != 0]
    if not nz:
        return "dep" if y == 0 else None
    p = nz[0]; f = v[p]
    v = [a / f for a in v]; y = y / f
    new_rows = []
    for (r, ry) in rows:
        if r[p] != 0:
            g = r[p]
            r = [a - g * b for a, b in zip(r, v)]; ry = ry - g * y
        new_rows.append((r, ry))
    return new_rows + [(v, y)], piv + [p]


def value_if_determined(rows, piv, vec):
    v = list(vec); y = F(0)
    for (r, ry), p in zip(rows, piv):
        if v[p] != 0:
            f = v[p]
            v = [a - f * b for a, b in zip(v, r)]; y = y + f * ry
    return y if all(a == 0 for a in v) else None


def solve_min_norm(rows, piv, n, G):
    """Particular solution with free variables chosen to minimise c^T G c (exact, via normal equations)."""
    free = [i for i in range(n) if i not in piv]
    # c = c0 + N z
    c0 = [F(0)] * n
    for (r, ry), p in zip(rows, piv):
        c0[p] = ry
    Ncols = []
    for f in free:
        col = [F(0)] * n; col[f] = F(1)
        for (r, ry), p in zip(rows, piv):
            col[p] = -r[f]
        Ncols.append(col)
    if not free:
        return c0
    # minimise (c0+Nz)^T G (c0+Nz): (N^T G N) z = -N^T G c0
    def Gv(x):
        return [sum(G[i][j] * x[j] for j in range(n)) for i in range(n)]
    A = [[sum(a * b for a, b in zip(Ncols[i], Gv(Ncols[j]))) for j in range(len(free))] for i in range(len(free))]
    bvec = [-sum(a * b for a, b in zip(Ncols[i], Gv(c0))) for i in range(len(free))]
    # gaussian elimination
    k = len(free); M = [A[i][:] + [bvec[i]] for i in range(k)]
    for col in range(k):
        pr = next((r for r in range(col, k) if M[r][col] != 0), None)
        if pr is None:
            continue
        M[col], M[pr] = M[pr], M[col]
        f = M[col][col]; M[col] = [x / f for x in M[col]]
        for r in range(k):
            if r != col and M[r][col] != 0:
                g = M[r][col]; M[r] = [a - g * b for a, b in zip(M[r], M[col])]
    z = [M[i][k] if M[i][i] == 1 else F(0) for i in range(k)]
    return [c0[i] + sum(Ncols[j][i] * z[j] for j in range(k)) for i in range(n)]


# ---------------------------------------------------------------- SM test
def is_complex(x, f):
    """Orbifolder prints conjugate complex representations with a minus sign."""
    if isinstance(x, str):
        return False
    x = abs(x)
    if x == 1:
        return False
    kind, N = re.match(r"(SU|SO|E)\(?(\d+)", f).groups(); N = int(N)
    if kind == "SU":
        if N == 2:
            return False
        return not (x == N * N - 1 or (N == 4 and x == 6))
    if kind == "SO":
        return (N % 4 == 2) and x == 2 ** (N // 2 - 1)            # SO(10) 16, SO(14) 64, SO(6)=SU(4) 4
    if kind == "E":
        return N == 6 and x == 27
    return False


def net_spectrum(states, c, i3, i2, factors):
    cnt = Counter()
    for mult, reps, q in states:
        Y = sum(ci * qi for ci, qi in zip(c, q))
        cnt[(reps, Y)] += mult
    net = {}
    done = set()
    for (reps, Y), n in cnt.items():
        cr = tuple(-x if is_complex(x, factors[k]) else x for k, x in enumerate(reps))
        key, ckey = (reps, Y), (cr, -Y)
        if key in done:
            continue
        done.add(key); done.add(ckey)
        if key == ckey:
            continue
        v = n - cnt.get(ckey, 0)
        if v:
            net[key] = v
    return net


def is_three_families(net, i3, i2, nfac):
    def rep(r3, r2):
        r = [1] * nfac
        if i3 is not None: r[i3] = r3
        if i2 is not None: r[i2] = r2
        return tuple(r)
    want = {(rep(3, 2), F(1, 6)): 3, (rep(-3, 1), F(-2, 3)): 3, (rep(-3, 1), F(1, 3)): 3,
            (rep(1, 2), F(-1, 2)): 3, (rep(1, 1), F(1)): 3}
    got = dict(net)
    for k, v in want.items():
        # allow the conjugate orientation to carry the count
        r, Y = k
        cr = tuple(-x if (isinstance(x, int) and abs(x) == 3) else x for x in r)
        n = got.pop(k, 0) - got.pop((cr, -Y), 0)
        if n != v:
            return False
    return all(v == 0 for v in got.values())


def search_model(md, max_leaves=int(os.environ.get('MAX_LEAVES', '200000'))):
    gens = md["gens"]; n = len(gens)
    if n == 0:
        return []
    factors = md["factors"]; nfac = len(factors)
    G = [[sum(a * b for a, b in zip(gens[i], gens[j])) for j in range(n)] for i in range(n)]
    i3s = [k for k, f in enumerate(factors) if f == "SU(3)"]
    i2s = [k for k, f in enumerate(factors) if f == "SU(2)"]
    sols = {}
    for i3 in i3s:
        for i2 in i2s:
            st = md["states"]
            def cls(reps):
                hid = any(nontriv(x) for k, x in enumerate(reps) if k not in (i3, i2))
                return reps[i3], reps[i2], hid
            nQ = sum(m for m, r, q in st if cls(r)[:2] == (3, 2) and not cls(r)[2]) - \
                 sum(m for m, r, q in st if cls(r)[:2] == (-3, 2) and not cls(r)[2])
            if nQ != 3:
                continue
            # constraints from quark doublets
            rows, piv = [], []
            ok = True
            for m, r, q in st:
                c3, c2, hid = cls(r)
                if c2 == 2 and abs(c3) == 3 and not hid:
                    res = rref_add(rows, piv, q, F(1, 6) if c3 == 3 else F(-1, 6))
                    if res is None:
                        ok = False; break
                    if res != "dep":
                        rows, piv = res
            if not ok:
                continue
            # candidate list (dedupe by charge vector + class)
            seen = {}
            for m, r, q in st:
                c3, c2, hid = cls(r)
                if c2 == 2 and abs(c3) == 3:
                    continue
                broad = os.environ.get("BROAD") == "1"
                sixths = [F(k, 6) for k in (0, 6, -6, 3, -3, 2, -2, 4, -4, 1, -1)]   # 0, +-1, +-1/2, +-1/3, +-2/3, +-1/6
                if abs(c3) == 3 and c2 == 1:
                    vals = [F(1, 3), F(-2, 3), F(-1, 3), F(2, 3)] if not hid else [F(0), F(1, 3), F(-1, 3)]
                    if broad:
                        vals = vals + [v for v in (F(1, 6), F(-1, 6), F(0)) if v not in vals]
                    if c3 == 3:
                        vals = [-v for v in vals]
                    pri = 0
                elif c3 == 1 and c2 == 2:
                    vals = [F(-1, 2), F(1, 2), F(0)] + ([F(1, 6), F(-1, 6), F(1, 3), F(-1, 3)] if broad else []); pri = 1
                elif c3 == 1 and c2 == 1 and not hid:
                    vals = sixths if broad else [F(0), F(1), F(-1)]; pri = 2
                else:
                    vals = sixths[:1] + sixths[3:] if broad else [F(0), F(1, 2), F(-1, 2)]; pri = 3
                key = q
                if key not in seen or pri < seen[key][0]:
                    seen[key] = (pri, vals, m)
            cands = sorted(seen.items(), key=lambda kv: (kv[1][0], -kv[1][2]))
            leaves = [0]

            def dfs(rows, piv, idx):
                if leaves[0] > max_leaves:
                    return
                # prune: determined values must be multiples of 1/6 with |Y|<=2
                if len(piv) == n or idx == len(cands):
                    leaves[0] += 1
                    c = solve_min_norm(rows, piv, n, G)
                    net = net_spectrum(st, c, i3, i2, factors)
                    if is_three_families(net, i3, i2, nfac):
                        k = 2 * sum(c[i] * G[i][j] * c[j] for i in range(n) for j in range(n))
                        sols[tuple(c)] = dict(kY=k, i3=i3, i2=i2)
                    return
                q, (pri, vals, m) = cands[idx]
                y = value_if_determined(rows, piv, q)
                if y is not None:
                    if y not in vals and (y * 6).denominator != 1:
                        return
                    dfs(rows, piv, idx + 1)
                    return
                for v in vals:
                    res = rref_add(rows, piv, q, v)
                    if res is None or res == "dep":
                        continue
                    dfs(res[0], res[1], idx + 1)
            dfs(rows, piv, 0)
    return [dict(kY=str(v["kY"]), kY_float=float(v["kY"]), i3=v["i3"], i2=v["i2"], c=[str(x) for x in c])
            for c, v in sols.items()]


if __name__ == "__main__":
    allres = []
    hist = Counter()
    for path in sys.argv[1:]:
        for md in parse_dump(path):
            if "SU(3)" not in md["factors"] or "SU(2)" not in md["factors"]:
                continue
            sols = search_model(md)
            ks = sorted(set(s["kY"] for s in sols), key=lambda x: F(x))
            for k in ks:
                hist[k] += 1
            if sols:
                print(md["label"], md["gauge"][:80], "kY:", ks, flush=True)
                allres.append(dict(file=os.path.basename(path), label=md["label"], gauge=md["gauge"], kY=ks, solutions=sols))
    print("histogram of k_Y over models:", dict(hist))
    out = os.environ.get("KY_OUT", os.path.join(ROOT, "data", "explore_pass12818_orbifolder_kY.json"))
    json.dump(dict(models_with_3_families=len(allres), kY_histogram=dict(hist), models=allres), open(out, "w"), indent=1)
