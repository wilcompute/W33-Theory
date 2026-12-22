"""Degree-three, unit signed bipartite graph with the same parity kernel as Witt."""
import numpy as np, json
from pathlib import Path
ns={}
exec(Path(__file__).with_name('witt_genus_hamiltonian.py').read_text().split('P=1000003;')[0],ns)
parts,diff,rank=ns['parts'],ns['diff'],ns['rank']
def primal(w):
    ev=[p for p in parts(w) if len(p)%2==0];od=[p for p in parts(w) if len(p)%2]
    ri={p:i for i,p in enumerate(od)};ci={p:j for j,p in enumerate(ev)}
    D=np.zeros((len(od),len(ev)),dtype=int)
    for j,p in enumerate(ev):
        for q,c in diff(p,'witt').items():D[ri[q],j]+=c
    for i,p in enumerate(od):
        for q,c in diff(p,'witt').items():D[i,ci[q]]+=c
    return D,ev,od
def bounded(D):
    m,n=D.shape;cols=[];rows=[];occ=[[] for i in range(m)];root=[]
    for j in range(n):
        prev=None;root.append(len(cols))
        for i in np.flatnonzero(D[:,j]):
            a=int(D[i,j])
            for _ in range(abs(a)):
                k=len(cols);cols.append(j)
                if prev is not None:rows.append({prev:1,k:-1})
                prev=k;occ[i].append((k,1 if a>0 else -1))
        if prev is None:cols.append(j)
    accum=[]
    for rr in occ:
        prev=None
        if not rr:rows.append({});continue
        for k,(x,s) in enumerate(rr):
            d={x:s}
            if prev is not None:d[prev]=1
            if k+1<len(rr):
                new=len(cols);cols.append(None);d[new]=-1;accum.append((new,prev,x,s));prev=new
            rows.append(d)
    cc=[{} for _ in cols]
    for i,r in enumerate(rows):
        for j,a in r.items():cc[j][i]=a
    assert max([len(r) for r in rows] or [0])<=3
    assert max([len(c) for c in cc] or [0])<=3
    assert len(cc)-len(rows)==n-m
    return rows,cc,cols,accum,root
def lift(x,cols,accum):
    y=np.zeros(len(cols))
    for j,c in enumerate(cols):
        if c is not None:y[j]=x[c]
    for new,prev,p,s in accum:y[new]=(y[prev] if prev is not None else 0)+s*y[p]
    return y
summary=[];lift_checks=0
for w in range(27):
    D,ev,od=primal(w);m,n=D.shape
    rows,cc,cols,acc,root=bounded(D)
    r=rank([{i:int(D[i,j]) for i in np.flatnonzero(D[:,j])} for j in range(n)],1000003)
    # Rank of augmented matrix exact from elimination by unit pivots.
    augmented_rank=r+len(cc)-n
    # Direct independent modular replay on all through w=20.
    direct=None
    if w<=20:
        direct=rank(cc,1000003);assert direct==augmented_rank
    rec={'weight':w,'original':[m,n],'expanded':[len(rows),len(cc)],'rank':augmented_rank,
         'right_null':n-r,'left_null':m-r,'direct_rank':direct,
         'nonzero_unit_links':sum(map(len,rows))}
    # Every original basis x lifts uniquely, making clone and sum rows zero, leaving Dx.
    # check resulting residual norms and equality to original rows on several inputs.
    rng=np.random.default_rng(w)
    for _ in range(4):
        x=rng.integers(-3,4,size=n);y=lift(x,cols,acc);v=np.array([sum(t*y[j] for j,t in row.items()) for row in rows]);assert sorted(v[v!=0])==sorted((D@x)[D@x!=0]);lift_checks+=1
    if w<=12 and min(m,n):
        B=np.zeros((len(rows),len(cc)))
        for i,row in enumerate(rows):
            for j,t in row.items():B[i,j]=t
        orig=np.linalg.svd(D,compute_uv=False);s=np.linalg.svd(B,compute_uv=False)
        assert sum(s>1e-8)==augmented_rank
        rec['original_positive_singular_gap']=float(min(orig[orig>1e-8])) if r else None
        rec['expanded_positive_singular_gap']=float(min(s[s>1e-8])) if augmented_rank else None
    summary.append(rec)
print(json.dumps({'weights':summary,'lift_checks':lift_checks},indent=2))
