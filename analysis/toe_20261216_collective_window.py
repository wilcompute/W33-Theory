"""Search for small integer witnesses. Only verify_window decides acceptance."""
import json
from pathlib import Path
from toe_20261216_verify_window import verify,source,limits
import numpy as np
from scipy.linalg import eigh
P=Path(__file__).parent

def search(row):
    V=[i for i,j,x,y in row['intervals'] if i==j]
    Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
    D=np.zeros((74,74))
    A=D.copy()
    for i,j,x,y in row['intervals']:
        u,v=V.index(i),V.index(j)
        if i==j:D[u,u]=y
        else:A[u,v]=A[v,u]=x
    # Generalized eigenvector only proposes an integer field.
    ev,U=eigh(Q.T@A@Q,Q.T@D@Q)
    z=Q@U[:,0]
    z/=max(abs(z))
    for norm in range(1,513):
        t=z*norm
        k=np.floor(t).astype(int)
        k[np.argsort(k-t)[:-sum(k)]]+=1
        q=dict(zip(V,map(int,k)))
        a,b=limits(row,q)
        if b<0 and 91*b+100*a<0:
            return dict(deleted=row['deleted'],charge=[q.get(i,0) for i in range(80)])
    raise ValueError(row['deleted'])

if __name__=='__main__':
    data=source()
    rows=[search(r) for r in data]
    result=verify(data,rows)
    (P/'toe_20261216_collective_window_results.json').write_text(json.dumps(dict(summary=result,witnesses=rows),indent=2)+'\n')
    print(result)
