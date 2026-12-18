"""Coordinate stabilizers in each marked Golay realization, plus Parker lifts."""
from toe_20261218_golay_bridge import *
import igraph as ig
from mmgroup import mat24
from sympy.combinatorics import PermutationGroup,Permutation
from toe_20261218_monster import test
C=np.array(read('golay_bridge')['hull'])
check=kernel(C)
piv=np.setdiff1d(np.arange(24),np.argmax(basis(C),1))
v=np.zeros((6,24),int)
v[:,piv]=np.array([list(x) for x in read('tomo')['vertices']],int)
S=span(C)
blocks=[S^x for x in v]
assert all(not (a@C.T%2).any() for a in blocks)
def graph(layers):
    words=np.vstack(layers)
    return ig.Graph(24+len(words),[(int(i)+24,int(j)) for i,j in zip(*np.where(words))]),[0]*24+sum(([k+1]*len(t) for k,t in enumerate(layers)),[])
def size(layers):
    g,c=graph(layers)
    return g.count_automorphisms(color=c)
out=[]
for row in read('mathieu'):
    i=row['index'];m,b=codes[i]
    W=span(m);O=W[W.sum(1)==8]
    base=[O,S]
    g,c=graph(base+[np.vstack(blocks)])
    gens=[a[:24] for a in g.automorphism_group(color=c)]
    P=PermutationGroup([Permutation(a) for a in gens])
    phi=row['phi']
    nums=sorted(int(mat24.perm_to_m24num([phi[p(phi.index(j))] for j in range(24)])) for p in P.generate_schreier_sims())
    assert set(row['stabilizer'])<=set(nums)
    r=dict(index=i,ambient=size(base),setwise=len(nums),pointwise=size(base+blocks),with_checks=size(base+[np.vstack(blocks),span(b)]),generators=gens)
    print(i,len(row['stabilizer']),list(r.values())[:5])
    if len(nums)<=768:r['lift']=test(dict(index=i,size=row['size'],stabilizer=nums))
    out.append(r)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
