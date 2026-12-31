#!/usr/bin/env python3
"""Annealed shape graph and coherent dimer resonance, actual tetrahedral qutrit metrics."""
import itertools as it, json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,block_diag,kron,eye
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
G=np.full((3,3),3.);np.fill_diagonal(G,9)
AA=[np.array(s,float) for s in [[[-2,-1,-1],[0,0,1],[0,1,0]],[[0,0,1],[-1,-2,-1],[1,0,0]],[[0,1,0],[1,0,0],[-1,-1,-2]]]]
ev,u=np.linalg.eigh(G);M=(u*np.sqrt(ev))@u.T
A=[M@a@np.linalg.inv(M) for a in AA];I=np.eye(3)
h=sum((np.kron(a,I)-np.kron(I,a))@(np.kron(a,I)-np.kron(I,a))/6 for a in A)
h=(h+h.T)/2
def embed(n,i,j):
    dim=3**n
    inds=np.array(np.unravel_index(np.arange(dim),(3,)*n)).T
    rr=[];cc=[];vv=[]
    for a,b in zip(*np.where(abs(h)>1e-13)):
        ia,ja=divmod(a,3);ib,jb=divmod(b,3)
        c=np.flatnonzero((inds[:,i]==ib)&(inds[:,j]==jb))
        k=inds[c].copy();k[:,i]=ia;k[:,j]=ja
        r=np.ravel_multi_index(k.T,(3,)*n);rr.extend(r);cc.extend(c);vv.extend([h[a,b]]*len(c))
    return csr_matrix((vv,(rr,cc)),shape=(dim,dim))
def graphs(n):
    pairs=list(it.combinations(range(n),2));idx={e:i for i,e in enumerate(pairs)}
    perm_maps=[[idx[tuple(sorted((p[i],p[j])))] for i,j in pairs] for p in it.permutations(range(n))]
    unseen=set(range(1<<len(pairs)))
    while unseen:
        mask=min(unseen);bits=[i for i in range(len(pairs)) if mask>>i&1]
        unseen.difference_update(sum(1<<p[i] for i in bits) for p in perm_maps)
        yield mask,[pairs[i] for i in bits]
def degree_components(n,es):
    ns=[set() for _ in range(n)]
    for i,j in es:ns[i].add(j);ns[j].add(i)
    seen=set();c=0
    for i in range(n):
        if i in seen:continue
        c+=1;stack=[i];seen.add(i)
        while stack:
            j=stack.pop()
            for k in ns[j]-seen:seen.add(k);stack.append(k)
    return sorted(map(len,ns)),c
records=[]
for n in range(2,7):
    print("atlas",n,flush=True)
    mats={ij:embed(n,*ij) for ij in it.combinations(range(n),2)}
    groups={}
    for mask,es in graphs(n):
        degree,components=degree_components(n,es)
        if not es:e=0.
        elif max(degree)<=1:e=0.
        elif n<=5 or components>1:e=float(eigh(sum(mats[ij] for ij in es).toarray(),subset_by_index=[0,0],eigvals_only=True)[0])
        else:
            H=sum(mats[ij] for ij in es);shift=4*len(es);e=float(eigsh(H-shift*eye(3**n),k=1,which='SA',tol=1e-12,v0=np.random.default_rng(19).normal(size=3**n),return_eigenvectors=False)[0]+shift)
        if abs(e)<1e-10:e=0.
        assert e>=sum(max(d-1,0) for d in degree)/9-1e-8
        info=dict(nodes=n,edges=len(es),mask=mask,degree=degree,components=components,glue_energy=e)
        groups.setdefault(len(es),[]).append(info)
    best=[min(x,key=lambda z:z['glue_energy']) for _,x in sorted(groups.items())]
    # Validate each winning topology by independent dense diagonalization.
    for z in best:
        es=[ij for j,ij in enumerate(mats) if z["mask"]>>j&1]
        if es:
            d=float(eigh(sum(mats[ij] for ij in es).toarray(),subset_by_index=[0,0],eigvals_only=True)[0]);assert abs(d-z["glue_energy"])<1e-8
    # lower envelope in x=4/3−mu, all exact topology representatives found numerically
    cuts=sorted(set([0.,1.]+[float((b['glue_energy']-a['glue_energy'])/(b['edges']-a['edges'])) for a,b in it.combinations(best,2) if 0<(b['glue_energy']-a['glue_energy'])/(b['edges']-a['edges'])<1]))
    envelope=[]
    for l,r in zip(cuts,cuts[1:]):
        x=(l+r)/2;z=min(best,key=lambda t:t['glue_energy']-x*t['edges'])
        if envelope and envelope[-1]['edges']==z['edges']:envelope[-1]['upper']=r
        else:envelope.append(dict(lower=l,upper=r,**z))
    records.append(dict(n=n,topologies=sum(map(len,groups.values())),minimum_by_edges=best,envelope=envelope))
# Quantum 4-vertex system, all 64 graph states and shape qutrits. Edge bit flips act identity on shape.
n=4;edges=list(it.combinations(range(n),2));m=len(edges);D=3**n;N=1<<m;x=0.15
mats=[embed(n,*ij).toarray() for ij in edges]
block=[];matches=[];vectors={}
for state in range(N):
    bit=[i for i in range(m) if state>>i&1]
    H=sum((mats[i]-x*np.eye(D) for i in bit),np.zeros((D,D)));block.append(H)
    degree,components=degree_components(n,[edges[i] for i in bit])
    if len(bit)==2 and all(d==1 for d in degree):
        matches.append(state);T=np.zeros((3,)*4)
        for a,b in it.product(range(3),repeat=2):
            z=[0]*4
            for v in edges[bit[0]]:z[v]=a
            for v in edges[bit[1]]:z[v]=b
            T[tuple(z)]=1/3
        vectors[state]=T.ravel();assert np.linalg.norm(H@vectors[state]+2*x*vectors[state])<1e-12
E0=-2*x
gaps=[]
for state,H in enumerate(block):
    e=eigh(H,eigvals_only=True)
    gaps.append(float(e[1] if state in matches else e[0])-E0)
assert min(gaps)>1e-4
R={s:np.linalg.inv(E0*np.eye(D)-H) for s,H in enumerate(block) if s not in matches}
# each differing edge flipped once; intermediate graph not another perfect matching.
coeff=[]
for start,end in it.combinations(matches,2):
    diff=[i for i in range(m) if (start^end)>>i&1];assert len(diff)==4
    vals=[]
    for p in it.permutations(diff):
        state=start;v=vectors[start]
        for i in p[:-1]:state^=1<<i;v=R[state]@v
        assert state^(1<<p[-1])==end
        vals.append(float(vectors[end]@v))
    coeff.append(sum(vals))
assert max(coeff)-min(coeff)<1e-8 and coeff[0]<0
T=np.zeros((N,N))
for s in range(N):
    for i in range(m):T[s,s^(1<<i)]=1
H0=block_diag([csr_matrix(h) for h in block]);V=kron(csr_matrix(T),eye(D),format='csr')
# Permutation sectors avoid resolving an exponentially tiny splitting inside one numerical eigensolve.
# Permutation on complete graph bitmask and four qutrit coordinates.
def perm_basis(p):
    emap=[edges.index(tuple(sorted((p[i],p[j])))) for i,j in edges]
    masks=np.array([sum(1<<emap[i] for i in range(m) if s>>i&1) for s in range(N)])
    coords=np.array(np.unravel_index(np.arange(D),(3,)*4)).T
    remap=np.ravel_multi_index(coords[:,np.argsort(p)].T,(3,)*4)
    return (masks[:,None]*D+remap[None,:]).ravel()
perms=[perm_basis(p) for p in it.permutations(range(4))]
unseen=set(range(N*D));rr=[];cc=[];vv=[];k=0
while unseen:
    a=min(unseen);orb=sorted(set(int(p[a]) for p in perms));unseen.difference_update(orb)
    rr+=orb;cc += [k]*len(orb);vv += [1/np.sqrt(len(orb))]*len(orb);k+=1
S=csr_matrix((vv,(rr,cc)),shape=(N*D,k))
p=perm_basis((1,0,2,3));rr=[];cc=[];vv=[];k=0
for a,b in enumerate(p):
    if a<b:rr.extend([a,b]);cc.extend([k,k]);vv.extend([1/np.sqrt(2),-1/np.sqrt(2)]);k+=1
O=csr_matrix((vv,(rr,cc)),shape=(N*D,k))
Hs=S.T@H0@S;Vs=S.T@V@S;Ha=O.T@H0@O;Va=O.T@V@O
replays=[]
for eps in [.001,.002,.004,.008,.016,.032]:
    H1=Hs-eps*Vs;H2=Ha-eps*Va
    e1,v1=eigsh(H1,k=1,which="SA",tol=1e-12,v0=np.random.default_rng(42).normal(size=H1.shape[0]))
    e2=eigsh(H2,k=1,which="SA",tol=1e-12,v0=np.random.default_rng(43).normal(size=H2.shape[0]),return_eigenvectors=False)
    v=S@v1[:,0]
    overlaps=[float(abs(vectors[s]@v[s*D:(s+1)*D])**2) for s in matches]
    gap=float(e2[0]-e1[0]);leading=-3*coeff[0]*eps**4
    replays.append(dict(eps=eps,symmetric_energy=float(e1[0]),odd_energy=float(e2[0]),gap=gap,leading_gap=leading,ratio=gap/leading,match_weight=sum(overlaps),match_probabilities=overlaps))
    print("quantum",eps,gap,leading,flush=True)
assert abs(replays[1]['ratio']-1)<.03
out=dict(atlas=records,quantum=dict(dimension=N*D,reward=x,matching_states=matches,absolute_rest_gap=min(gaps),fourth_order_offdiag=coeff,symmetric_dimension=S.shape[1],odd_dimension=O.shape[1],tests=replays))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(envelopes=[r['envelope'] for r in records],quantum=out['quantum']),indent=2))
