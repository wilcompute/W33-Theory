r"""Pass 12900f -- exact factorisation theorem of the single-channel (1_23) class-B quark texture.
For each class-B pattern, M^f = tree + 1_23 corrections with Higgs labels (12900a).  Claim: there is a row ordering (a, b, c) in which
  (M M^dag)_{ac} (M M^dag)_{bb} = (M M^dag)_{ab} (M M^dag)_{bc}
holds identically for every coupling and every Higgs vector, in both the up and the down sector: the left-handed Hermitian
matrix has a 'rank-one off-diagonal' (nearest-neighbour) structure, theta_ac ~ theta_ab theta_bc.  Checked symbolically (sympy,
conjugates as independent symbols).  Also checked: the identity fails once the 1_31 and 1_12 channel entries are added."""
import json, os, itertools
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def entries(ms):
    return sorted({(a, c, b) for a, b, c in itertools.permutations(ms)})
CH = {'tree': entries((0, 1, 2)), '1_23': entries((0, 2, 2)), '1_31': entries((0, 0, 1)), '1_12': entries((1, 1, 2))}
patterns = {'P1': [(0, 1), (1, 2), (2, 0)], 'P2': [(0, 2), (1, 0), (2, 1)]}
v = sp.symbols('v1:4'); vb = sp.symbols('vb1:4')
def build(pat, chans):
    M = sp.zeros(3); Mb = sp.zeros(3)
    def add(e, name):
        a, c, b = e; s, sb = sp.symbols(f'{name}_{a}{c}{b} {name}b_{a}{c}{b}')
        M[a, c] += s * v[b]; Mb[a, c] += sb * vb[b]
    for e in CH['tree']:
        if (e[0], e[1]) in pat: add(e, 'y')
    for ch in chans:
        for e in CH[ch]: add(e, 'c' + ch[2:])
    return M, Mb
res = {}
for pn, pat in patterns.items():
    for chans in (['1_23'], ['1_23', '1_31', '1_12']):
        M, Mb = build(pat, chans)
        H = M * Mb.T
        found = []
        for a, b, c in itertools.permutations(range(3)):
            if a > c: continue
            if sp.expand(H[a, c] * H[b, b] - H[a, b] * H[b, c]) == 0: found.append(f'rows ({a+1},{b+1},{c+1})')
        zeros = [f'H{a+1}{c+1}' for a in range(3) for c in range(a + 1, 3) if sp.expand(H[a, c]) == 0]
        found = found + [f'zero {z}' for z in zeros]
        res[f'{pn}:{"+".join(chans)}'] = found
        print(pn, chans, found, flush=True)
res['reading'] = ('single-channel texture: H_ac H_bb = H_ab H_bc identically for the listed middle row b, in up and down sectors '
                  'separately (same structure, independent Higgs vectors); this is the origin of the |V_ub| ~ |V_us||V_cb|-type '
                  'relation found in the fits. With all three channels no ordering satisfies it. '
                  'P2: instead (M M^dag)_12 = 0 identically in both sectors (a left-handed texture zero).')
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12900f_single_channel_factorisation.json'), 'w'), indent=1)
