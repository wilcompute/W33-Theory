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
    U=comp(b,kernel(b));A=basis(np.vstack([b,U]))
    def key(x):return np.packbits(x).tobytes()
    def quotient(x):
        x=x.copy()
        for y in b:
            if x[y.argmax()]:x^=y
        return key(x)
    Z=span(U);lookup={quotient(x):k for k,x in enumerate(Z)}
    def image(p):return Permutation([lookup[quotient(x[p])] for x in Z])
    gens=[p[:24] for p in g.automorphism_group(color=c)]
    Q=PermutationGroup([image(p) for p in gens])
    assert not (np.diag(U@U.T)%2).any() and len(basis(U@U.T%2))==4
    counts=Counter(quotient(x) for x in span(kernel(b)) if x.sum()==4)
    q=[int(x.sum()//2%2) for x in Z]
    freq=[counts[quotient(x)] for x in Z]
    assert all(freq[p(k)]==freq[k] and q[p(k)]==q[k] for p in Q.generators for k in range(16))
    # Exact flagged-erasure events via upward closure in Boolean lattice.
    bad=np.zeros(1<<24,dtype=bool)
    X=span(kernel(b))
    bad[X@(1<<np.arange(24))]=True
    bad[W@(1<<np.arange(24))]=False
    for h in range(24):
        z=bad.reshape(-1,2,1<<h);z[:,1]|=z[:,0]
    if not out:
        weight=np.zeros(1<<24,dtype=np.uint8)
        for h in range(24):weight[1<<h:2<<h]=weight[:1<<h]+1
    fail=np.bincount(weight[bad],minlength=25).tolist()
    r=dict(index=i,order=order,logical=int(Q.order()),orbits=sorted(map(len,Q.orbits())),q=q,weight4=freq,loss=fail,logical_basis=U.tolist(),permutations=gens)
    print(i,order,r['logical'],r['orbits'],Counter(freq),fail[4:10])
    out.append(r)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
