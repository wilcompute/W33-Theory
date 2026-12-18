"""Spectral subspaces of the order Hessian, projected rotations and discrete loops."""
from pathlib import Path
import json,numpy as np
from scipy.linalg import null_space
D=json.loads(Path(__file__).with_name('toe_20261217_e6_frame.json').read_text())
R=np.array(D['roots_in_ovoid_order'])
H=R@D['cartan']@R.T
M=(3*H**2-2)/10
w,U=np.linalg.eigh(M)
Y=U[:,-20:]*np.sqrt(1.8)
x=np.poly1d([1,0])
f=(x+.2)**2*(x-.1)**2*(1-x)
g,h=np.polyder(f),np.polyder(f,2)
def bands(i):
    s=M[:,i]
    Q=null_space(Y[i:i+1])
    K=Y.T@(h(s)[:,None]*Y)-np.eye(20)*(s@g(s))
    w,V=np.linalg.eigh(Q.T@K@Q)
    return Q@V
B=np.array([bands(i) for i in range(36)])
rows=[]
for a,b in [(0,5),(5,14),(14,19),(0,14),(5,19),(0,19)]:
    for t in [-.2,.1]:
        L={}
        spec=[]
        for i,j in zip(*np.where(M==t)):
            u,s,v=np.linalg.svd(B[j,:,a:b].T@B[i,:,a:b])
            spec.append(s)
            if s.min()>1e-7:L[i,j]=u@v
        assert np.allclose(spec,spec[0])
        loops=[L[k,0]@L[j,k]@L[0,j] for i,j in L if i==0 for k in range(36) if (j,k) in L and (k,0) in L]
        row=dict(band=[a,b],edge=t,singular=spec[0].tolist(),loops=len(loops))
        if loops:
            A=loops[0]
            row['max_comm']=max(float(np.linalg.norm(A@C-C@A)) for A in loops for C in loops)
            row['traces']=np.unique(np.trace(loops,axis1=1,axis2=2).round(8)).tolist()
            row['skew_span']=int(np.linalg.matrix_rank(np.array([(C-C.T).ravel() for C in loops]),tol=1e-7))
        rows.append(row)
        print(a,b,t,spec[0].min(),len(loops),row.get('max_comm'),row.get('skew_span'))
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
