"""Nonperturbative magnetic Z3 ground energy for two six-vertex S3 triangulations."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,itertools,json
from pathlib import Path
from scipy.sparse.linalg import LinearOperator,eigsh
R=Path(__file__).resolve().parent.parent
low=[t for t in itertools.combinations(range(5),4) if t!=(0,1,2,3)]+[tuple(t)+(5,) for t in itertools.combinations(range(4),3)]
high=[a+b for a in itertools.combinations(range(3),2) for b in itertools.combinations(range(3,6),2)]
def run(tets,series):
    edges=sorted(set(e for t in tets for e in itertools.combinations(t,2)));faces=sorted(set(f for t in tets for f in itertools.combinations(t,3)))
    tree=[];seen={0}
    while len(seen)<6:
        a,b=next((a,b) if a in seen else (b,a) for a,b in edges if (a in seen)!=(b in seen))
        tree.append((a,b));seen.add(b)
    chords=[e for e in edges if e not in [tuple(sorted(t)) for t in tree]];n=len(chords);N=3**n
    digits=(np.arange(N)[:,None]//3**np.arange(n)[None,:])%3
    C=np.zeros((len(faces),n),int)
    for i,(a,b,c) in enumerate(faces):
        for e,s in [((a,b),1),((b,c),1),((a,c),-1)]:
            if e in chords:C[i,chords.index(e)]=s
    diag=np.sum((digits@C.T)%3!=0,axis=1).astype(float);assert sum(diag==0)==1
    perms=[]
    for e in edges:
        p=np.zeros(6,int)
        for a,b in tree:p[b]=p[a]-(1 if (a,b)==e else -1 if (b,a)==e else 0)
        w=np.array([(int((a,b)==e)+p[b]-p[a])%3 for a,b in chords])
        for s in [1,2]:perms.append(((digits+s*w)%3@3**np.arange(n)).astype(np.int32))
    P=np.array(perms);rows=[];v=np.zeros(N);v[0]=1
    for h in [.025,.05,.1,.15,.2,.25,.3,.4,.6]:
        def apply(x):return diag*x-h*np.sum(x[P],axis=0)
        op=LinearOperator((N,N),matvec=apply,dtype=np.float64)
        e,U=eigsh(op,k=1,which='SA',v0=v,tol=1e-10);v=U[:,0]
        E=float(e[0]);res=float(np.linalg.norm(apply(v)-E*v))
        row=dict(h=h,E=E,series=sum(c*h**(k+2) for k,c in enumerate(series)),residual=res)
        rows.append(row);print(len(tets),json.dumps(row),flush=True)
    return dict(tetra=len(tets),N=N,rows=rows)
rows=[run(low,[-25/3,-91/36,-4.810383597883526]),run(high,[-8.5,-59/24,-1.7933531746031512])]
out=dict(rows=rows,differences=[dict(h=a['h'],E9_minus_E8=b['E']-a['E'],series=b['series']-a['series']) for a,b in zip(rows[0]['rows'],rows[1]['rows'])])
print(json.dumps(out['differences']),flush=True)
(R/'data'/'toe_20261201_pachner_nonperturbative_magnetic.json').write_text(json.dumps(out,indent=2)+'\n')
