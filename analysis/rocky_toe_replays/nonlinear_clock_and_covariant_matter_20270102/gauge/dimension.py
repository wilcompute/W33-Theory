"""Odd cubic doubled complex in arbitrary dimension: check dimensional non-selection."""
import itertools, numpy as np,json
from pathlib import Path
out=[]
for n in (1,2,3,4,5,6):
 D=np.vstack([np.zeros(n,dtype=int),np.eye(n,dtype=int),-np.eye(n,dtype=int)])
 N=2*n+1
 def canon(edges):
    return min(tuple(sorted((tuple(np.array(x)-shift),i,s*a)for x,i,a in edges))for s in (1,-1)for shift,_,_ in edges)
 loops=set();lookup={tuple(v):i for i,v in enumerate(D)}
 for i,j,k in itertools.product(range(N),repeat=3):
    a=D[i]-D[j];l=lookup.get(tuple(a+D[k]))
    if l is None or i==j or j==k or k==l or l==i:continue
    loops.add(canon([(tuple([0]*n),i,1),(tuple(a),j,-1),(tuple(a),k,1),(tuple([0]*n),l,-1)]))
 assert len(loops)==n*n
 err=0
 for q in np.random.default_rng(n).uniform(-np.pi,np.pi,(64,n)):
    F=np.zeros((len(loops),N),complex)
    for r,edges in enumerate(loops):
      for x,i,a in edges:F[r,i]+=a*np.exp(1j*np.dot(q,x))
    ak=2*np.sum(1-np.cos(q))
    v=np.linalg.eigvalsh(F.conj().T@F)
    expected=sorted([0,0]+[ak]*(n-1)+[2*N-ak]*n)
    err=max(err,float(np.max(np.abs(v-expected))))
 assert err<1e-10
 out.append(dict(spatial_dimension=n,coordination=N,loop_classes=len(loops),maximum_spectrum_difference=err))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
