"""Rebuild prior 2025-frame reflection graph; couple it to actual grade-2 contraction energies."""
from pathlib import Path
import itertools,collections,json,math,numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
# previous source copied into packet as an explicit shared basis helper.
ns={}
exec(Path(__file__).with_name('e8_basis.py').read_text().split('B=modes(4);')[0],ns)
R,A,modes,bracket,rootadd=ns['R'],ns['A'],ns['modes'],ns['bracket'],ns['add']
def dot(a,b):return sum(a[i]*A[i][j]*b[j] for i in range(8) for j in range(8))
lines=sorted(a for a in R if sum(a)>0);idx={p:i for i,p in enumerate(lines)}
def rp(a):return a if sum(a)>0 else tuple(-x for x in a)
orth=[sum(1<<j for j,b in enumerate(lines) if i!=j and dot(a,b)==0) for i,a in enumerate(lines)]
F=[]
def dfs(cur,avail):
    if len(cur)==8:F.append(sum(1<<i for i in cur));return
    while avail.bit_count()>=8-len(cur):
        l=avail&-avail;i=l.bit_length()-1;avail^=l;dfs(cur+[i],avail&orth[i])
dfs([],(1<<120)-1);assert len(F)==2025
lookup={x:i for i,x in enumerate(F)}
adj=[[] for _ in F];intersection=collections.Counter()
for i,j in itertools.combinations(range(len(F)),2):
    k=(F[i]&F[j]).bit_count();intersection[k]+=1
    if k==4:adj[i].append(j);adj[j].append(i)
assert all(len(x)==28 for x in adj) and max(intersection)==4
# verify original graph root reflection yields same neighbors with multiplicity four.
reflection_checks=0
for a in lines:
    T=[idx[rp(tuple(x-dot(a,b)*y for x,y in zip(b,a)))] for b in lines]
    for i,s in enumerate(F):
        b=sum(1<<T[j] for j in range(120) if s>>j&1);k=lookup[b]
        assert k==i or k in adj[i];reflection_checks+=1
# grade2 actual edge channel exponent for each frame
B=modes(2);G1=[p for p in B if sum(p[0])+31*p[1]==1];pairs=[]
for i,j in itertools.combinations(G1,2):
    c,k=bracket(i,j)
    if k:pairs.append(tuple(idx[rp(p[0])] for p in (i,j,c)))
assert len(pairs)==7
counts=[]
for f in F:
    p=[int(not f>>i&1)+int(not f>>j&1)-int(not f>>k&1) for i,j,k in pairs]
    counts.append(tuple(p.count(a) for a in range(3)))
hard=[i for i,c in enumerate(counts) if c==(7,0,0)]
soft=[i for i,c in enumerate(counts) if c==(0,3,4)]
assert len(hard)==2 and len(soft)==3
def bfs(i):
    d=[-1]*len(F);n=[0]*len(F);d[i]=0;n[i]=1;q=collections.deque([i])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if d[v]<0:d[v]=d[u]+1;q.append(v)
            if d[v]==d[u]+1:n[v]+=n[u]
    return d,n
D,N=bfs(0);assert max(D)==4 and min(D)==0
def pairs_stats(v):
    out=[]
    for i,j in itertools.combinations(v,2):
        d,n=bfs(i);out.append([i,j,d[j],n[j]])
    return out
# exact unnormalized graph spectrum from an equitable distance-root refinement, numerical independently on full
row=[];col=[]
for i,v in enumerate(adj):
    for j in v:row.append(i);col.append(j)
G=coo_matrix((np.ones(len(row)),(row,col)),shape=(2025,2025)).tocsr()
vals=eigsh(G,k=6,which='LA',return_eigenvectors=False)
assert abs(max(vals)-28)<1e-9
# independent mediator frequencies for static frame; Δ=1, h=1, t=1/2.
freq=np.sqrt(1+np.array([1,.25,.0625]))
V=np.array(counts)@freq
assert set(np.flatnonzero(abs(V-max(V))<1e-9))==set(hard)
assert set(np.flatnonzero(abs(V-min(V))<1e-9))==set(soft)
def gap_values(V,S):
    lo=min(V);return min(v-lo for j,v in enumerate(V) if j not in S)
def analyze(V,S):
    W=V-min(V);res=[]
    for t in (.0001,.001,.01,.05,.1):
        h=diags(W)-t*G
        e,u=eigsh(h,k=4,which='SA',tol=1e-11);j=np.argsort(e);e=e[j];u=u[:,j]
        res.append({'hop':t,'eigenvalues':e.tolist(),'minima_weight':float(sum(u[S,0]**2))})
    # second-order shifts: when no direct within minima, diagonal and offdiag from length2 paths.
    B=np.zeros((len(S),len(S)))
    for i,a in enumerate(S):
        for j,b in enumerate(S):
            for x in set(adj[a])&set(adj[b]):
                if x not in S:B[i,j]-=1/W[x]
    first=G[S,:][:,S].toarray()
    return {'minima':S,'static_gap':gap_values(V,S),'pairs':[x for x in pairs_stats(S)],'first_order':first.tolist(),'second_order':B.tolist(),'numeric':res}
print(json.dumps({'frames':len(F),'overlap_distribution':intersection,'neighbors':28,'reflection_checks':reflection_checks,'diameter_from_root':max(D),'largest_eigenvalues':vals.tolist(),'frequencies':freq.tolist(),'hard':analyze(-V,hard),'soft':analyze(V,soft)},indent=2))
