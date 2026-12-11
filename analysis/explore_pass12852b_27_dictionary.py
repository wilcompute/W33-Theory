r"""Pass 12852b -- an explicit dictionary between the two 27s.
(a) A5-equivariant graph isomorphism between the 27 lines of the Clebsch massless locus (pass 12851) and the 27 lines of E6
    (minuscule weights, transitive A5 of a W(3,3) spread, pass 12848e): search over group isomorphisms phi (generating pairs)
    and equivariant bijections f with f(g x) = phi(g) f(x), preserving the meeting graph.
(b) The FCC family torus: does the stabiliser of a W(3,3) line (order 1296 = (D3/3D3) x| B3) act on the 27 E6 lines like on
    the torus (transitively, translations regular), and how does the meeting graph sit relative to the torus orbitals?"""
import json, os, itertools
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
C = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12852b_clebsch_export.json')))
E = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12852b_e6_export.json')))
def comp(p, q): return tuple(p[q[i]] for i in range(len(q)))      # p after q
def order(p):
    e = tuple(range(len(p))); k, r = 1, tuple(p)
    while r != e: r = comp(p, r); k += 1
    return k
def closure(gens):
    e = tuple(range(len(gens[0]))); S = {e}; fr = [e]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return S
GC = [tuple(p) for p in C['A5']]; GE = [tuple(p) for p in E['A5']]
assert len(set(GC)) == 60 and len(set(GE)) == 60
a = next(p for p in GC if order(p) == 2)
b = next(p for p in GC if order(p) == 3 and order(comp(a, p)) == 5 and len(closure([a, p])) == 60)
# words for every element of GC in a, b
words = {tuple(range(27)): ()}; fr = [tuple(range(27))]
while fr:
    nx = []
    for x in fr:
        for name, g in (('a', a), ('b', b)):
            y = comp(g, x)
            if y not in words: words[y] = words[x] + (name,); nx.append(y)
    fr = nx
def evalw(w, A_, B_):
    r = tuple(range(27))
    for s in w: r = comp(A_ if s == 'a' else B_, r)
    return r
adjC, adjE = C['adj'], E['adj']
solutions = []
for a2 in [p for p in GE if order(p) == 2]:
    for b2 in [p for p in GE if order(p) == 3 and order(comp(a2, p)) == 5]:
        phi = {g: evalw(w, a2, b2) for g, w in words.items()}
        if len(set(phi.values())) != 60: continue
        if not all(phi[comp(g, h)] == comp(phi[g], phi[h]) for g in list(phi)[:12] for h in list(phi)[:12]): continue
        # equivariant bijection: choose images of orbit representatives
        orbC = []; seen = set()
        for x in range(27):
            if x in seen: continue
            o = sorted({g[x] for g in GC}); seen |= set(o); orbC.append(o)
        def extend(fmap, k):
            if k == len(orbC):
                return dict(fmap)
            x0 = orbC[k][0]
            for y in range(27):
                if y in fmap.values(): continue
                trial = dict(fmap); ok = True
                for g in GC:
                    xi, yi = g[x0], phi[g][y]
                    if xi in trial and trial[xi] != yi: ok = False; break
                    trial[xi] = yi
                if not ok or len(set(trial.values())) != len(trial): continue
                r = extend(trial, k + 1)
                if r is not None: return r
            return None
        # enumerate all equivariant bijections (small), keep those preserving adjacency
        def all_ext(fmap, k, out):
            if k == len(orbC): out.append(dict(fmap)); return
            x0 = orbC[k][0]
            for y in range(27):
                if y in fmap.values(): continue
                trial = dict(fmap); ok = True
                for g in GC:
                    xi, yi = g[x0], phi[g][y]
                    if xi in trial and trial[xi] != yi: ok = False; break
                    trial[xi] = yi
                if ok and len(set(trial.values())) == len(trial): all_ext(trial, k + 1, out)
        cand = []; all_ext({}, 0, cand)
        for f in cand:
            if all(adjC[i][j] == adjE[f[i]][f[j]] for i in range(27) for j in range(27)):
                solutions.append(f)
        if solutions: break
    if solutions: break
res = {'equivariant_isomorphism_found': bool(solutions), 'n_solutions_for_first_phi': len(solutions)}
if solutions:
    f = solutions[0]
    res['dictionary_clebsch_to_e6'] = [f[i] for i in range(27)]
    # the left six (constant massless 3-vector) map to which E6 orbit?
    orbE = {}
    for x in range(27): orbE.setdefault(tuple(sorted({g[x] for g in GE})), []).append(x)
    res['left_six_maps_to_one_sixer'] = any(set(f[i] for i in C['six_left']) == set(o) for o in orbE)
# (b) line stabiliser on the 27 weights
LS = [tuple(p) for p in E['line_stabiliser']]
orbits = []; seen = set()
for x in range(27):
    if x in seen: continue
    o = {g[x] for g in LS}; seen |= o; orbits.append(len(o))
res['line_stabiliser_order'] = len(set(LS)); res['line_stabiliser_orbits_on_E6_lines'] = sorted(orbits)
# translations = normal subgroup of order 27 (elements of order 3 forming an elementary abelian normal subgroup)
o3 = [g for g in set(LS) if order(g) == 3]
# the 3-part: Sylow? find elements commuting with all of a candidate Z3^3; simpler: point stabiliser in LS of a weight
stab0 = [g for g in set(LS) if g[0] == 0]
res['stabiliser_of_one_E6_line_in_line_stabiliser'] = len(stab0)
# suborbits of the stabiliser of line 0 and the meeting relation
sub = []; seen = set()
for x in range(27):
    if x in seen: continue
    o = {g[x] for g in stab0}; seen |= o; sub.append((len(o), sum(adjE[0][y] for y in o)))
res['suborbits_(size, how_many_meet_line_0)'] = sorted(sub)
LO = [tuple(p) for p in E['line_stabiliser_on_opposite']]
st = [g for g in set(LO) if g[0] == 0]
sub2 = []; seen = set()
for x in range(len(LO[0])):
    if x in seen: continue
    o = {g[x] for g in st}; seen |= o; sub2.append(len(o))
res['torus_suborbits_same_group'] = sorted(sub2)
# are the two 27-point actions isomorphic? compare (point stabiliser element-order statistics and suborbits)
def ostats(S): return sorted(Counter(order(g) for g in S).items())
stab0_list = [g for g in set(LS) if g[0] == 0]
res['point_stabiliser_order_stats_E6_lines'] = ostats(stab0_list)
res['point_stabiliser_order_stats_torus'] = ostats(st)
res['actions_isomorphic'] = sorted(s_[0] for s_ in sub) == sorted(sub2)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12852b_27_dictionary.json'), 'w'), indent=1)
