"""Identify all ten orbit representatives with the Golay coordinates of mmgroup."""
from toe_20261218_golay_bridge import *
from sympy.combinatorics import Permutation,PermutationGroup
from mmgroup import mat24
import igraph as ig
def labeling(words):
    octads=words[words.sum(1)==8]
    g=ig.Graph(n=783,edges=[(int(i)+24,int(j)) for i,j in zip(*np.where(octads))])
    return np.argsort(g.canonical_permutation(color=[0]*24+[1]*759)).tolist()
g24=np.array([mat24.gcode_to_vect(i) for i in range(4096)])[:,None]>>np.arange(24)&1
canonical=labeling(g24)
P=PermutationGroup([Permutation(p) for p in read('orbits')['stabilizer']])
group=[p.array_form for p in P.generate_schreier_sims()]
seen=set()
out=[]
for i,(m0,h0) in enumerate(codes):
    if m0.tobytes() in seen:continue
    keys=[basis(m0[:,p]).tobytes() for p in group]
    seen.update(keys)
    perms=[p for p,k in zip(group,keys) if k==m0.tobytes()]
    lab=labeling(span(m0))
    phi=[canonical.index(t) for t in lab[:24]]
    assert np.array_equal(basis(m0[:,np.argsort(phi)]),basis(g24))
    numbers=[]
    for p in perms:
        q=[phi[p[phi.index(j)]] for j in range(24)]
        numbers.append(int(mat24.perm_to_m24num(q)))
    print(i,len(perms),phi[:4])
    out.append(dict(index=i,size=len(set(keys)),phi=phi,stabilizer=sorted(numbers)))
assert len(seen)==128 and len(out)==10
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')

