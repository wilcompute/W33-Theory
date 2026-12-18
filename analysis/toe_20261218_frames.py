"""Decode the complete 2A graph of the rank-13 subgroup."""
import numpy as np,json,itertools,math
from collections import Counter
from pathlib import Path
from scipy.sparse.csgraph import connected_components
d=json.loads(Path(__file__).with_name('toe_20261218_abelian.json').read_text())
S=np.array(d['axes'])
z=np.zeros(8192,int);z[S]=1
from scipy.sparse.csgraph import connected_components
G=z[S[:,None]^S]
_,ix,inv=np.unique(G,axis=0,return_index=True,return_inverse=True)
V=G[np.ix_(ix,ix)]
n,labels=connected_components(V)
def cliques(U,t=()):
 yield t
 for i in U:yield from cliques([j for j in U if j>i and V[i,j]],t+(i,))
for j in range(n):
 I=np.flatnonzero(labels==j)
 print(Counter(map(len,cliques(I))))
print('core',[(k,inv[list(S).index(k)],labels[inv[list(S).index(k)]]) for k in [1024,2048,5120,6144]])
assert n==3 and np.all(np.bincount(inv)==4)
core=[1024,2048,5120,6144]
edge={};frames=[];orth=[]
def r2(A):
    p={}
    for x in A:
        x=int(x)
        while x:
            j=x.bit_length()
            if j not in p:p[j]=x;break
            x^=p[j]
    return len(p)
for j in range(3):
    I=np.flatnonzero(labels==j)
    stars=[t for t in cliques(I) if len(t)==7]
    assert len(stars)==8
    for i in I:
        edge[i]=[a for a,t in enumerate(stars) if i in t]
        assert len(edge[i])==2
    assert all(V[i,k]==int(len(set(edge[i])&set(edge[k]))==1) for i in I for k in I)
    allowed=[i for i in I if any(x in core for x in S[inv==i])]
    match=[p for p in itertools.combinations(I,4) if len(set(sum((edge[i] for i in p),[])))==8]
    frames.append([S[np.isin(inv,p)].tolist() for p in match])
    orth.append([k for k,p in enumerate(match) if set(allowed)<=set(p)])
    print(Counter(r2(p) for p in frames[-1]),len(orth[-1]))
example=sum((frames[j][t[0]] for j,t in enumerate(orth)),[])
assert set(core)<=set(example) and len(example)==48 and not z[np.bitwise_xor.outer(example,example)].any()
def mask(t):
    return (np.array(t)[:,None]>>np.arange(13)&1)
T=mask(example)
D=(mask(range(8192))@T.T)%2
print('code',r2(example),Counter(D.sum(1)),len(set(map(tuple,D))))
print('ranks',Counter(r2(a+b+c) for a,b,c in itertools.product(*[[frames[j][i] for i in t] for j,t in enumerate(orth)])))
for j in range(3):
 u=S[labels[inv]==j]
 print('comp',r2(u),len(set(map(int,u))),Counter(np.count_nonzero(z[u^x]) for x in range(8192)).most_common(5))
out=dict(core=core,witness=example,total=105**3,containing=math.prod(map(len,orth)),components=[dict(duad=edge[i],part=int(labels[i]),elements=S[inv==i].tolist()) for i in range(len(ix))])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')

