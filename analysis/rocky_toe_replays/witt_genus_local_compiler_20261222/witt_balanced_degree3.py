"""Balanced binary copy and addition gadgets, same zero modes with improved finite gaps."""
import numpy as np,json
from pathlib import Path
ns={'__file__':__file__}
exec(Path(__file__).with_name('witt_degree3.py').read_text().split('summary=[];')[0],ns)
primal,chain=ns['primal'],ns['bounded']
def tree(D):
    m,n=D.shape;rows=[];cols=list(range(n));occ=[[] for _ in range(m)]
    def new():cols.append(None);return len(cols)-1
    def copy(root,items):
        if len(items)==1:
            i,s=items[0];occ[i].append((root,s));return
        k=len(items)//2
        for seq in (items[:k],items[k:]):
            ch=new();rows.append({root:1,ch:-1});copy(ch,seq)
    for j in range(n):
        items=[(i,1 if D[i,j]>0 else -1) for i in range(m) for _ in range(abs(int(D[i,j])))]
        if items:copy(j,items)
    def sumtree(items):
        if len(items)==1:return items[0]
        k=len(items)//2;a,u=sumtree(items[:k]);b,v=sumtree(items[k:]);c=new();rows.append({a:u,b:v,c:-1});return (c,1)
    for items in occ:
        if not items:rows.append({});continue
        if len(items)==1:
            a,u=items[0];rows.append({a:u});continue
        k=len(items)//2;a,u=sumtree(items[:k]);b,v=sumtree(items[k:]);rows.append({a:u,b:v})
    B=np.zeros((len(rows),len(cols)))
    for i,r in enumerate(rows):
        for j,v in r.items():B[i,j]=v
    assert max(np.count_nonzero(B,axis=0),default=0)<=3 and max(np.count_nonzero(B,axis=1),default=0)<=3
    assert len(cols)-len(rows)==n-m
    return B
out=[]
for w in range(3,17):
    D,*_=primal(w);B=tree(D);R,C,*_=chain(D);A=np.zeros((len(R),len(C)))
    for i,row in enumerate(R):
        for j,t in row.items():A[i,j]=t
    if not min(D.shape):continue
    s=np.linalg.svd(D,compute_uv=False);a=np.linalg.svd(A,compute_uv=False);b=np.linalg.svd(B,compute_uv=False)
    r=sum(s>1e-8);assert sum(b>1e-8)==r+B.shape[1]-D.shape[1]
    assert sum(a>1e-8)==r+A.shape[1]-D.shape[1]
    if not r:continue
    out.append({'weight':w,'chain_nodes':sum(A.shape),'tree_nodes':sum(B.shape),'chain_gap':float(min(a[a>1e-8])),'tree_gap':float(min(b[b>1e-8])),'gain':float(min(b[b>1e-8])/min(a[a>1e-8]))})
print(json.dumps(out,indent=2))
