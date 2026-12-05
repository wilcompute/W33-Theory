"""Lower-memory-body controls for the eight K4,4 equality blocks."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import json, sys
import numpy as np

BASE = (Path(sys.argv[1]) if len(sys.argv) > 1 else
        Path(__file__).resolve().parents[2] / 'two_port_pascal_interface')
sys.path.insert(0, str(BASE))
from orbit_activation import table


def isolated_block():
    coords = list(product(range(3), repeat=3))
    lookup = {x:i for i,x in enumerate(coords)}
    ds=np.diag([16-sum(((0,)+x).count(a)**2 for a in range(3)) for x in coords])
    ans=[]
    for t in (.1,.25,.5,.75,1):
        e=[]; leak=[]
        for k in (0,1,2):
            v=np.zeros((27,27),complex)
            for i,x in enumerate(coords):
                for j in range(4):
                    y=list(x)
                    if j<3:y[j]=(y[j]+1)%3
                    else:y=[(a-1)%3 for a in y]
                    v[lookup[tuple(y)],i]+=np.exp(2j*np.pi*k/3) if j==3 else 1
            h=ds-t*(v+v.conj().T)
            ev,vec=np.linalg.eigh(h)
            assert np.linalg.norm(h@vec[:,0]-ev[0]*vec[:,0])<1e-12
            e.append(ev[0]); leak.append(1-abs(vec[0,0])**2)
        assert abs(e[1]-e[2])<1e-12 and e[1]>e[0]
        ans.append(dict(t_over_W=t, gap_over_W=round(float(e[1]-e[0]),12),
            splitting_over_fourth_order=round(float((e[1]-e[0])/(t**4/4)),8),
            max_band_leakage=round(float(max(leak)),8)))
    return ans


def main():
    V, _, A, _ = table()
    w = {int(i): (1 if k == '1' else -1)
         for i, k in (s.split(':') for s in
                      (BASE/'min_weights.txt').read_text().splitlines()[0].split(';')[1].split())}
    rows = [[i for i in w if (r >> i) & 1] for r in A]
    deg2 = [r for r in rows if len(r) == 2]
    non = [r for r in rows if len(r) > 2]
    assert Counter(map(len, non)) == {4:32,8:8}
    adj = {i:set() for i in w}
    for a,b in deg2:
        assert w[a] == -w[b]
        adj[a].add(b); adj[b].add(a)
    unseen = set(w)
    blocks = []
    while unseen:
        a = min(unseen)
        b = set(adj[a])
        ids = b | adj[min(b)]
        unseen -= ids
        p = sorted(i for i in ids if w[i] == 1)
        m = sorted(i for i in ids if w[i] == -1)
        assert len(p) == len(m) == 4
        assert all(adj[i] == set(m) for i in p) and all(adj[i] == set(p) for i in m)
        blocks.append((p,m))
    assert len(blocks) == 8

    def ec(chosen, rows):
        return sum(sum(w[i] for i in row if i in chosen) % 3 != 0 for row in rows)

    result = []
    for p,m in blocks:
        hist = Counter()
        records = []
        for mp in permutations(m):
            pairs = list(zip(p,mp))
            for a,b in pairs:
                assert (V[3][a] & V[3][b]).bit_count() == 4
                assert ec({a,b}, rows) == 12
            energies = []
            for mask in range(16):
                chosen = {i for j,pair in enumerate(pairs) if (mask>>j)&1 for i in pair}
                k = mask.bit_count()
                assert ec(chosen,deg2) == 2*k*(4-k)
                energies.append(ec(chosen,non))
            assert energies == [(0,6,10,12,12)[i.bit_count()] for i in range(16)]
            e0 = [2*i.bit_count()*(4-i.bit_count()) for i in range(16)]
            def coefficient(W,D):
                return sum(Fraction(1,(W*e0[1<<a]+D*energies[1<<a]) *
                                     (W*e0[(1<<a)|(1<<b)]+D*energies[(1<<a)|(1<<b)]) *
                                     (W*e0[15^(1<<e)]+D*energies[15^(1<<e)]))
                           for a,b,_,e in permutations(range(4)))
            assert coefficient(1,0) == Fraction(1,12)
            c = coefficient(1,1)
            hist[c] += 1
            records.append((c,mp,energies))
        c, mp, energies = max(records)
        result.append(dict(plus=p, minus=list(mp), non_equality_costs=energies,
            same_penalty_coefficients={str(c):n for c,n in sorted(hist.items())},
            selected_coefficient_equal_penalty=str(c)))

    # Whole-block subset paths are the only paths with seven low-cost prefixes.
    # Their reduced DP provides the numerator of the scale-separated amplitude.
    whole = [[*p,*m] for p,m in blocks]
    f=[Fraction(1)]+[Fraction(0)]*255
    for mask in range(1,256):
        f[mask]=sum(f[mask^(1<<i)] for i in range(8) if (mask>>i)&1)
        chosen={i for j,b in enumerate(whole) if (mask>>j)&1 for i in b}
        assert ec(chosen,deg2)==0
        E=ec(chosen,non)
        if mask<255:
            assert E>0
            f[mask]/=E
        else: assert E==0
    assert f[255]==Fraction(19801,199065600)

    # Optimal conjugation schedule in unsigned frame, first four labels +, last four -.
    layers = [[(0,4)], [(0,5),(4,1)], [(0,6),(1,7),(4,2),(5,3)]]
    edges=[e for l in layers for e in l]
    assert all(len({i for e in layer for i in e}) == 2*len(layer) for layer in layers)
    assert all((a<4)!=(b<4) for a,b in edges)
    # Verify every one of 3^8 input states with signs converted by local basis convention.
    sgn=[1]*4+[-1]*4
    for inp in product(range(3),repeat=8):
        x=list(inp)
        for a,b in reversed(edges):x[b]=(x[b]-sgn[a]*sgn[b]*x[a])%3
        x[0]=(x[0]+1)%3
        for a,b in edges:x[b]=(x[b]+sgn[a]*sgn[b]*x[a])%3
        assert x == [(x+s)%3 for x,s in zip(inp,sgn)]
    print(json.dumps(dict(digital=dict(layers=layers, sum_gates=14,
        sum_depth=6, verified_basis_inputs=3**8),
        virtual_equality_gap=6, coefficient_equality_only='1/12',
        same_penalty_blocks=result, isolated_equality_only=isolated_block(),
        multiscale_coefficient_prefactor=str(f[255]/12**8)),indent=2))

if __name__ == '__main__':
    main()
