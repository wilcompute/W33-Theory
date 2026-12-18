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
T=read('tomo')
V=np.array(T['quotient_basis'])
R=np.zeros((4,24),int);R[:,piv]=V
lab=list(map(tuple,span(V)))
D=span(R)
F=np.array([[0,1,0,0],[1,0,0,1],[0,0,0,1],[0,1,1,0]])
def sym(p):
    M=np.array([[(lab.index(tuple(x))>>j)&1 for j in range(4)] for x in R[:,p]@check.T%2])
    return np.array_equal(M@F@M.T%2,F)
out=[];reps=[]
for row,data in zip(read('mathieu'),read('marked_six')):
    i=row['index'];m,b=codes[i];phi=row['phi']
    W=span(b);g,c=graph([W[W.sum(1)==8]])
    assert len(basis(W[W.sum(1)==8]))==10
    order=g.count_automorphisms(color=c)
    for j,(g0,c0) in enumerate(reps):
        if g.isomorphic_bliss(g0,color1=c,color2=c0):break
    else:j=len(reps);reps.append((g,c))
    P=PermutationGroup([Permutation(a) for a in data['generators']])
    good=[p for p in P.generate_schreier_sims() if sym(p.array_form)]
    keeps=[p for p in good if np.array_equal(basis(b[:,p.array_form]),b)]
    def lift(ps):
        nums=sorted(int(mat24.perm_to_m24num([phi[p(phi.index(j))] for j in range(24)])) for p in ps)
        return test(dict(index=i,size=row['size'],stabilizer=nums))
    r=dict(index=i,class_id=j,aut=order,polar=lift(good),checks=lift(keeps))
    print(i,j,order,len(good),len(keeps),r['polar']['split'],r['checks']['split'])
    out.append(r)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
