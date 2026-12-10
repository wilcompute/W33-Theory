import itertools
# ---------------- (2) W(3,3) incidence graph, apartments, 2-factors
pts = []
for v in itertools.product(range(3), repeat=4):
    if any(v):
        f = next(x for x in v if x); inv = 1 if f == 1 else 2
        w = tuple((x * inv) % 3 for x in v)
        if w not in pts: pts.append(w)
om = lambda x, y: (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % 3
coll = [[i != j and om(pts[i], pts[j]) == 0 for j in range(40)] for i in range(40)]
lines = set()
for a in range(40):
    for b_ in range(a + 1, 40):
        if coll[a][b_]:
            lines.add(frozenset([a, b_] + [c for c in range(40) if c not in (a, b_) and coll[a][c] and coll[b_][c]]))
lines = sorted(lines, key=sorted); assert len(lines) == 40
lid = {L: i for i, L in enumerate(lines)}
def line_of(a, b_): return lid[next(L for L in lines if a in L and b_ in L)]
flags = [(p, l) for l, L in enumerate(lines) for p in sorted(L)]; assert len(flags) == 160
fid = {f: i for i, f in enumerate(flags)}
octs = {}
for a in range(40):
    for b_ in range(40):
        if not coll[a][b_]: continue
        for c in range(40):
            if c == a or not coll[b_][c] or coll[a][c]: continue
            for d in range(40):
                if d in (a, b_) or not coll[c][d] or not coll[d][a] or coll[b_][d]: continue
                Lab, Lbc, Lcd, Lda = line_of(a, b_), line_of(b_, c), line_of(c, d), line_of(d, a)
                cyc = [fid[(a, Lab)], fid[(b_, Lab)], fid[(b_, Lbc)], fid[(c, Lbc)], fid[(c, Lcd)], fid[(d, Lcd)], fid[(d, Lda)], fid[(a, Lda)]]
                key = frozenset(cyc)
                if key not in octs: octs[key] = cyc
octs = list(octs.values()); assert len(octs) == 1620
with open("data/explore_pass12841c_apartments.txt","w") as f:
    for cyc in octs:
        P = {flags[e][0] for e in cyc}; Ls = {flags[e][1] for e in cyc}
        f.write("%d %d\n" % (sum(1 << p for p in P), sum(1 << l for l in Ls)))
