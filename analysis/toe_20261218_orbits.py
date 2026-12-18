from toe_20261218_golay_bridge import *
from sympy.combinatorics import Permutation,PermutationGroup
from collections import deque
generators=[]
for perm in read('lattice_sym')['signed']['generators']:
    E=np.hstack([Z,-Z])[:,perm[:120]]
    perm40=[int(np.argmax(abs(Z@v))) for v in E]
    assert sorted(perm40)==list(range(40)) and np.all(abs(Z@E.T).max(0)==36)
    generators.append(Permutation(perm40))
group=PermutationGroup(generators)
print('group',group.order())
def key(t):return tuple(sorted(t))
cut=key(np.flatnonzero(v+w).tolist())
orbit=group.orbit(list(cut),action='sets')
print(len(orbit))
stab=[p for p in group.generate_schreier_sims() if key(p(i) for i in cut)==cut]
coords=[j for j in range(40) if j not in cut]
small=PermutationGroup([Permutation([coords.index(p(i)) for i in coords]) for p in stab])
print('stab',len(stab),small.order())
assert group.order()==51840 and len(orbit)==270 and small.order()==192
gens=[]
for p in small.generators:
    if not gens or not PermutationGroup(gens).contains(p):gens.append(p)
small=PermutationGroup(gens)
def orbits(objects):
    states={m.tobytes():m for m in objects}
    while states:
        key0=next(iter(states))
        q=deque([states.pop(key0)])
        paths=[key0]
        while q:
            m0=q.popleft()
            for p in small.generators:
                t=basis(m0[:,p.array_form]).tobytes()
                if t in states:
                    paths.append(t)
                    q.append(states.pop(t))
        yield paths
codebook={m.tobytes():(m,h) for m,h in codes}
out=[]
for orbit0 in orbits([m for m,h in codes]):
    m,h=codebook[orbit0[0]]
    d=int(min(span(kernel(h))[1:].sum(1)))
    ng=sum(np.array_equal(h,q) for mm,q in codes)
    assert all(t in codebook for t in orbit0)
    out.append(dict(count=len(orbit0),distance=d,extensions=ng))
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(group=51840,cuts=270,stabilizer=[p.array_form for p in gens],orbits=out),indent=1)+'\n')
assert sorted(x['count'] for x in out)==[4]+[12]*7+[16,24]
