r"""Pass 12859b -- the three-generation Z3 model W2_13 (pass 12858) and the one-Wilson-line SU(3)^4 model, from the E8 x E8
lattice directly.
(a) Untwisted matter: roots p with p.V = 1/3 mod 1 and p.A, p.B in Z (multiplicity 3: the three internal planes, a triplet of
    the holonomy SU(3)).  Are the three U(1)-neutral trinification 27s untwisted, i.e. are the generations the holonomy triplet?
(b) Exotics: net chirality under SU(3)^3 (U(1)s ignored) of the full Orbifolder spectrum minus 3 x the cyclic 27.
(c) Tetracode: in the one-Wilson-line model the first E8 breaks to A2^4; E8 / A2^4-root lattice = F_3^2 glue classes =
    the ternary tetracode [4,2,3]; nonzero words have one zero coordinate, and the pair +-c with zero at i is the (27,3)+c.c.
    of the E6 commuting with the i-th A2.  Match to the four sectors of the model."""
import json, os, itertools, re
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R8 = [v for v in itertools.product([-1, 0, 1], repeat=8) if sum(abs(x) for x in v) == 2]
R8 += [tuple(s * 0.5 for s in sg) for sg in itertools.product([1, -1], repeat=8) if np.prod(sg) == 1]
R8 = np.array(R8, float)
Z8 = np.zeros((240, 8))
R16 = np.vstack([np.hstack([R8, Z8]), np.hstack([Z8, R8])])
t = 1 / 3
V = np.array([t, t, -2 * t] + [0] * 13); A = np.array([0] * 5 + [t, t, 2 * t] + [0] * 8)
B = np.array([0, 0, 0, t, 2 * t, 2 * t, 2 * t, t, 2 * t] + [0] * 7)
isint = lambda x: np.abs(x - np.round(x)) < 1e-9
res = {}
gauge = R16[isint(R16 @ V) & isint(R16 @ A) & isint(R16 @ B)]
unt = R16[isint(R16 @ V - t) & isint(R16 @ A) & isint(R16 @ B)]
res['unbroken_roots'] = len(gauge); res['untwisted_states_per_plane'] = len(unt)
# simple components of the unbroken root system (first E8, SU(3)'s)
g1 = [r for r in gauge if not r[8:].any()]
comps = []
for r in g1:
    hit = [i for i, c in enumerate(comps) if any(abs(r @ s) > 1e-9 for s in c)]
    new = [x for i in hit for x in comps[i]] + [r]
    comps = [c for i, c in enumerate(comps) if i not in hit] + [new]
comps = [c for c in comps]
res['first_E8_components'] = sorted(len(c) for c in comps)
su3 = [c for c in comps if len(c) == 6]
# irreps of untwisted states: connect states differing by an unbroken root
def irreps(states, roots):
    S = [tuple(np.round(s * 6).astype(int)) for s in states]; Ss = set(S)
    Rk = [tuple(np.round(r * 6).astype(int)) for r in roots]
    seen, out = set(), []
    for s in S:
        if s in seen: continue
        comp, fr = {s}, [s]
        while fr:
            x = fr.pop()
            for r in Rk:
                y = tuple(a + b for a, b in zip(x, r))
                if y in Ss and y not in comp: comp.add(y); fr.append(y)
        seen |= comp; out.append(comp)
    return out
ir = irreps(unt, gauge)
def su3_dims(comp):
    # dimension of the projection onto each SU(3) factor: number of distinct weights under that factor's roots
    out = []
    for c in su3:
        w = {tuple(round(float(np.array(s) / 6 @ r), 3) for r in c[:2]) for s in comp}
        out.append(len(w))
    return tuple(out)
res['untwisted_irreps(dim, su3 factor dims)'] = sorted([(len(c), su3_dims(c)) for c in ir], reverse=True)
nine = [c for c in ir if len(c) == 9 and sorted(su3_dims(c)).count(3) == 2]
res['untwisted_bifundamentals'] = len(nine)
# (b) exotics from the Orbifolder spectrum
spec = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12858b_cycle_test_and_orbifolds.json')))['two_wilson_lines_W2_13']['spectrum']
net = Counter()
for s in spec:
    m = re.match(r'(\d+) \(([^)]*)\)', s); n = int(m.group(1)); r = tuple(int(x) for x in m.group(2).split(',')[:3])
    key = tuple(abs(x) for x in r); conj = tuple(-x if abs(x) == 3 else x for x in r)
    canon = max(r, conj); net[canon] += n if canon == r else -n
net = {k: v for k, v in net.items() if v and k != (1, 1, 1)}
res['net_chiral_SU3^3'] = {str(k): v for k, v in sorted(net.items())}
cyc = {(3, -3, 1): 3, (1, 3, -3): 3, (-3, 1, 3): 3}
rest = dict(net)
for k, v in cyc.items():
    ck = max(k, tuple(-x if abs(x) == 3 else x for x in k)); sgn = 1 if ck == k else -1
    rest[ck] = rest.get(ck, 0) - sgn * v
rest = {str(k): v for k, v in rest.items() if v}
res['net_chiral_after_removing_3_x_27'] = rest
# anomaly check per SU(3): A(3) = 1
anom = [0, 0, 0]
for s in spec:
    m = re.match(r'(\d+) \(([^)]*)\)', s); n = int(m.group(1)); r = [int(x) for x in m.group(2).split(',')[:4]]
    dim = lambda i: np.prod([abs(r[j]) for j in range(4) if j != i])
    for i in range(3):
        if abs(r[i]) == 3: anom[i] += n * np.sign(r[i]) * dim(i)
res['SU3_cubic_anomalies'] = [int(a) for a in anom]
# (c) tetracode in the one-Wilson-line model (V, A)
g = R16[isint(R16 @ V) & isint(R16 @ A)]
gA = [r for r in g if not r[8:].any()]
cs = []
for r in gA:
    hit = [i for i, c in enumerate(cs) if any(abs(r @ s) > 1e-9 for s in c)]
    new = [x for i in hit for x in cs[i]] + [r]
    cs = [c for i, c in enumerate(cs) if i not in hit] + [new]
res['one_WL_first_E8_components'] = sorted(len(c) for c in cs)
# for each A2 factor, a basis of 2 simple roots; the class of a weight mod the root lattice = (lambda.(a1 + 2 a2)) mod 3 style
def simple(c):
    for a in c:
        for b in c:
            if abs(a @ b + 1) < 1e-9: return a, b
S = [simple(c) for c in cs]
def word(r):
    w = []
    for a, b in S:
        x, y = r @ a, r @ b                 # Dynkin labels w.r.t. this A2
        w.append(int(round(x + 2 * y)) % 3)  # triality of the A2 weight
    return tuple(w)
E8r = [r[:8] for r in R16[:240]]
words = Counter(word(np.concatenate([r, np.zeros(8)])) for r in E8r)
res['glue_words'] = {str(k): v for k, v in sorted(words.items())}
W9 = list(words)
lin = all(tuple((a + b) % 3 for a, b in zip(u, v)) in words for u in W9 for v in W9)
res['tetracode'] = dict(n_words=len(W9), linear=lin, min_weight=min(sum(1 for x in w if x) for w in W9 if any(w)),
                        roots_per_nonzero_word=sorted(set(v for k, v in words.items() if any(k))))
res['zero_position_of_word_pairs'] = sorted(Counter(next(i for i in range(4) if w[i] == 0) for w in W9 if any(w)).items())
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12859b_orbifold_generations_tetracode.json'), 'w'), indent=1, default=str)
