r"""Pass 12806: matter in the W33/E6 dictionary.
(1) Universal carrier: verify from the E6 roots that the adjoint 78 branches under A5 x A1 (= roots orthogonal to a root beta, plus +-beta) as
    (35,1) + (1,3) + (20,2): the A5xA1 subsystem has 30+2 roots (+6 Cartan = 38 = 35+3) and the remaining 40 roots form (20,2).
(2) The 27 weights of the E6 fundamental (W-orbit of omega_1): relative to the trinification vacuum p they split 9+9+9 by which A2 factor
    they are orthogonal to ((3,3bar,1)+(3bar,1,3)+(1,3,3bar)).  Look for a natural bijection between the 27 weights and the 27 affine
    (non-collinear) trinifications, and test whether the 9+9+9 matches one of the four line-gradings c_C +- c_L +- c_R of Pass 12805.
usage: py -3 analysis/explore_pass12806_e6_matter.py"""
import itertools, json, os, importlib.util, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("tri", os.path.join(HERE, "explore_pass12805_e6_trinification.py")); tri = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(tri)
roots, ip, key, A2s, triples, rootsets, Gdis, p, nonnb, coords = tri.roots, tri.ip, tri.key, tri.A2s, tri.triples, tri.rootsets, tri.Gdis, tri.p, tri.nonnb, tri.coords
G = tri.G; Ginv = np.linalg.inv(G)
# (1) A5 x A1 branching of the adjoint
beta = roots[0]; perp = [i for i in range(72) if round(ip(roots[i], beta)) == 0]
A5A1 = perp + [key[tuple(beta)], key[tuple(-beta)]]; rest = [i for i in range(72) if i not in A5A1]
# rest should form (20,2): each rest root has ip = +-1 with beta; the ip=+1 ones (20) and ip=-1 ones (20) are the two SU(2)-doublet components
up = [i for i in rest if round(ip(roots[i], beta)) == 1]; dn = [i for i in rest if round(ip(roots[i], beta)) == -1]
branch = dict(n_perp_roots=len(perp), A5A1_roots=len(A5A1), adjoint_part_dim=len(A5A1) + 6, rest=len(rest), doublet_components=[len(up), len(dn)], n_A5A1_subsystems=36)
# (2) weights of the 27: W-orbit of omega_1 in the root basis (weights expressed as vectors w with <w, alpha_i> = delta_i1 => w = Ginv e1)
w1 = Ginv[:, 0]
def refl_w(w, a): return w - (w @ G @ a) * a
W = {tuple(np.round(w1, 6))}; fr = [w1]
while fr:
    nf = []
    for w in fr:
        for i in range(6):
            u = refl_w(w, np.eye(6)[i]); t = tuple(np.round(u, 6))
            if t not in W: W.add(t); nf.append(u)
    fr = nf
weights = [np.array(t) for t in W]; assert len(weights) == 27, len(weights)
comp = [A2s[x] for x in triples[p]]
def orth_comp(w):
    return [k for k, c in enumerate(comp) if all(abs(w @ G @ roots[i]) < 1e-3 for i in c)]
wclass = [orth_comp(w) for w in weights]
class_sizes = {k: sum(1 for c in wclass if c == [k]) for k in range(3)}
# relation between weights and affine trinifications: number of roots of x orthogonal to w
M = np.array([[sum(1 for i in rootsets[x] if abs(w @ G @ roots[i]) < 1e-3) for x in nonnb] for w in weights])
vals, counts = np.unique(M, return_counts=True)
rel = {}
for v in vals:
    B = (M == v).astype(int); rs, cs = B.sum(1), B.sum(0)
    rel[int(v)] = dict(row_sums=sorted(set(rs.tolist())), col_sums=sorted(set(cs.tolist())), is_bijection=bool((rs == 1).all() and (cs == 1).all()))
# if some value gives a bijection, test the 9+9+9 against the four line gradings
match = None
for v, info in rel.items():
    if info["is_bijection"]:
        B = (M == v); perm = {w: int(np.argmax(B[w])) for w in range(27)}
        for normal in [(1, 1, 1), (1, 2, 2), (1, 2, 1), (1, 1, 2), (1, 0, 0), (0, 1, 0), (0, 0, 1)]:
            lab = {}
            ok = True
            for w in range(27):
                c = coords[perm[w]]; g = sum(a * b for a, b in zip(normal, c)) % 3
                lab.setdefault(tuple(wclass[w]), set()).add(g)
            if all(len(s) == 1 for s in lab.values()) and len({next(iter(s)) for s in lab.values()}) == 3: match = dict(value=v, normal=normal); break
        if match: break
out = dict(adjoint_branching_A5A1=branch, weight_class_sizes=class_sizes, weight_x_affine_relation_values={str(int(v)): int(c) for v, c in zip(vals, counts)},
           relation_structure={str(k): v for k, v in rel.items()}, grading_match=match)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12806_e6_matter.json"), "w"), indent=1, default=list)
print("A5xA1 branching:", branch)
print("27 weights by orthogonal A2 factor of the vacuum:", class_sizes)
print("relation values (roots of x orthogonal to w):", out["weight_x_affine_relation_values"])
print("structure per value:", rel)
print("grading match:", match)
# ---- weights <-> axis-parallel affine lines; which coordinate lines are W33 lines
cidx = {c: x for c, x in zip(coords, nonnb)}
def shared_A1_coords_orth(w):
    # for each factor k: indices j of the A1 (positive-root pair) of p's factor k orthogonal to w
    res = []
    for k, c in enumerate(comp):
        pos = sorted({min(i, key[tuple(-roots[i])]) for i in c})
        res.append([j for j, i in enumerate(pos) if abs(w @ G @ roots[i]) < 1e-3])
    return res
w_lines = []
for w in weights:
    o = shared_A1_coords_orth(w)                 # factor blind to w has all 3 orthogonal; others exactly one
    pts = [c for c in itertools.product(range(3), repeat=3) if all(c[k] in o[k] for k in range(3))]
    blind = [k for k in range(3) if len(o[k]) == 3]
    w_lines.append(dict(n_points=len(pts), blind=blind, is_axis_line=(len(pts) == 3 and len(blind) == 1)))
all_axis = all(d["is_axis_line"] for d in w_lines); distinct = len({tuple(sorted(tuple(c) for c in [c for c in itertools.product(range(3), repeat=3) if all(c[k] in shared_A1_coords_orth(w)[k] for k in range(3))])) for w in weights})
# W33-collinearity of affine coordinate lines
dirs = {}
for c0 in itertools.product(range(3), repeat=3):
    for d in itertools.product(range(3), repeat=3):
        if not any(d): continue
        f = next(t for t in d if t); dn = tuple((t * (1 if f == 1 else 2)) % 3 for t in d)
        pts = sorted({tuple((a + s * b) % 3 for a, b in zip(c0, dn)) for s in range(3)})
        xs = [cidx[q] for q in pts]
        col = all(Gdis.has_edge(a, b) for a, b in itertools.combinations(xs, 2))
        dirs.setdefault(dn, set()).add((tuple(pts), col))
dir_summary = {str(d): sum(1 for _, col in v if col) for d, v in dirs.items()}
out.update(dict(weights_are_axis_lines=all_axis, distinct_weight_lines=distinct, w33_collinear_lines_per_direction=dir_summary))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12806_e6_matter.json"), "w"), indent=1, default=list)
print("each weight <-> an axis-parallel affine line:", all_axis, " distinct lines:", distinct)
print("W33-collinear affine lines per direction:", dir_summary)
