"""E8 D4xD4 pinned cell: exact quartet symmetry and virtual entangling phase.
Standalone, Python 3 + numpy/scipy. All formal energies rational."""
import collections,itertools,json
from fractions import Fraction as Q
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
def canon(x):return x if next(a for a in x if a)!=abs(next(a for a in x if a)) else tuple(-a for a in x)
# use canonical first nonzero NEGATIVE, for deterministic antipodal labels.
def dot(x,y):return sum(a*b for a,b in zip(x,y))
R=set()
for i,j in itertools.combinations(range(8),2):
    for a,b in itertools.product((-2,2),repeat=2):
        x=[0]*8;x[i]=a;x[j]=b;R.add(canon(tuple(x)))
for x in itertools.product((-1,1),repeat=8):
    if x.count(-1)%2==0:R.add(canon(x))
R=sorted(R);assert len(R)==120;idx={r:i for i,r in enumerate(R)}
orth=[sum(1<<j for j,b in enumerate(R) if dot(a,b)==0) for a in R]
F=[]
def dfs(cur,avail):
    if cur.bit_count()==8:F.append(cur);return
    while avail.bit_count()>=8-cur.bit_count():
        l=avail&-avail;avail^=l;dfs(cur|l,avail&orth[l.bit_length()-1])
dfs(0,(1<<120)-1);assert len(F)==2025
lookup={f:i for i,f in enumerate(F)}
adj=[[] for _ in F]
for i,j in itertools.combinations(range(len(F)),2):
    if (F[i]&F[j]).bit_count()==4:adj[i].append(j);adj[j].append(i)
assert all(len(v)==28 for v in adj)
C=sum(1<<i for i,v in enumerate(R) if not any(v[4:]))
D=sum(1<<i for i,v in enumerate(R) if not any(v[:4]))
assert C.bit_count()==D.bit_count()==12
M=C|D;V=[(f&~M).bit_count() for f in F]
X=sorted(set(f&C for f,v in zip(F,V) if v==0));Y=sorted(set(f&D for f,v in zip(F,V) if v==0));assert len(X)==len(Y)==3
ids=[lookup[x|y] for x in X for y in Y];P=set(ids)
def transform(mask,p):
    return sum(1<<p[i] for i in range(120) if mask>>i&1)
def cellperm(p):
    assert transform(M,p)==M
    return tuple(ids.index(lookup[transform(F[i],p)]) for i in ids)
checks=0;side_perms=[]
for B in (C,D):
    perms=collections.Counter()
    for i,a in enumerate(R):
        if not B>>i&1:continue
        p=[idx[canon(tuple(x-dot(a,b)//4*y for x,y in zip(b,a)))] for b in R]
        assert transform(B,p)==B
        cp=cellperm(p);perms[cp]+=1
        for n,f in enumerate(F):
            t=lookup[transform(f,p)];assert V[t]==V[n];checks+=1
    assert len(perms)==3 and set(perms.values())=={4}
    side_perms.append(list(perms))
swap=[idx[canon(a[4:]+a[:4])] for a in R];sp=cellperm(swap)
# generate actual action on nine states
I=tuple(range(9));G={I};todo=[I]
while todo:
    g=todo.pop()
    for p in side_perms[0]+side_perms[1]+[sp]:
        z=tuple(p[g[i]] for i in range(9))
        if z not in G:G.add(z);todo.append(z)
assert len(G)==72
orbitals=collections.Counter()
for j in range(9):
    orb=tuple(sorted({g[j] for g in G if g[0]==0}));orbitals[orb]+=1
assert sorted(orbitals.values())==[1,4,4]
# zero potential shell graph and outside return sums
first=np.array([[int(j in adj[i]) for j in ids] for i in ids])
assert np.all(first.sum(axis=1)==4)
paths={}
for j in (0,1,4):
    n=(set(adj[ids[0]])&set(adj[ids[j]]))-P
    paths[str(j)]={str(k):v for k,v in collections.Counter(V[i] for i in n).items()}
assert paths=={'0':{'4':24},'1':{},'4':{}}
# Intermediate normalization, V_Q=outside occupation count; E0=0.
# E_n=-<v0,A v_(n-1)>/<v0,v0>; v_n=Q V^-1 (A v_(n-1)+sum E_k v_(n-k)).
# The cell projection is checked at each order, not assumed.
def series(x,y,K=8):
    v0=[Q(0)]*len(F)
    for i,(a,b) in enumerate(itertools.product(x,y)):v0[ids[i]]=Q(a*b)
    norm=sum(a*a for a in v0);v=[v0];E=[Q(0)]
    for n in range(1,K+1):
        Av=[sum(v[n-1][j] for j in neighbors) for neighbors in adj]
        En=-sum(v0[i]*Av[i] for i in ids)/norm;E.append(En)
        assert all(Av[i]+En*v0[i]==0 for i in ids)
        v.append([(Av[i]+sum(E[k]*v[n-k][i] for k in range(1,n+1)))/V[i] if V[i] else Q(0) for i in range(len(F))])
    return E
s0=series([1,1,1],[1,1,1]);s1=series([1,1,1],[1,-1,0]);s2=series([1,-1,0],[1,-1,0])
d=[a+c-2*b for a,b,c in zip(s0,s1,s2)]
assert d[:5]==[0,0,0,0,Q(-81,8)]
# exact H_eff eigenphases define invariant nonlocal term.
# H_eff = const + J(A3⊗I + I⊗A3) + K A3⊗A3; 9K=d.
# At leading K=-9/8*kappa^4/lambda^3. Eigenstates dressed by adiabatic spectral map.
row=[i for i,n in enumerate(adj) for j in n];col=[j for i,n in enumerate(adj) for j in n]
A=coo_matrix((np.ones(len(row)),(row,col)),shape=(len(F),len(F))).tocsr()
num=[]
for k in (.005,.01,.02,.04):
    E,U=eigsh(diags(V,dtype=float)-k*A,k=20,ncv=120,which='SA',tol=1e-12)
    order=np.argsort(E);E=E[order];U=U[:,order]
    a=float(E[0]);b=float(np.mean(E[1:5]));c=float(np.mean(E[5:9]));det=a+c-2*b
    assert np.ptp(E[1:5])<1e-9 and np.ptp(E[5:9])<1e-9
    assert E[9]>E[8]
    num.append({'kappa_over_lambda':k,'singlet':a,'quartet1':b,'quartet2':c,'quartet_residual':float(max(np.ptp(E[1:5]),np.ptp(E[5:9]))),'nonadditive_phase_energy':det,'ratio_to_leading':det/(-81/8*k**4),'phase_pi_dwell_lambda':float(np.pi/abs(det)),'next_band_gap':float(E[9]-E[8]),'total_cell_overlap':float(np.sum(U[ids,:9]**2)/9)})
print(json.dumps({'root_lines':len(R),'frames':len(F),'chosen_cell_indices':ids,'outside_occupation_histogram':dict(collections.Counter(V)),'symmetry_group_order_on_cell':len(G),'symmetry_checks':checks,'orbital_sizes':sorted(orbitals.values()),'second_order_virtual_returns':paths,'series':[[str(a) for a in s] for s in (s0,s1,s2)],'nonadditive_series':[str(a) for a in d],'leading_interaction_coefficient':'-9/8','numeric':num},indent=2))
