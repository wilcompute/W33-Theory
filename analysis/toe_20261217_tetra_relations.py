"""Test necessary second moment conditions for 3D native spins."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from pathlib import Path
from scipy.linalg import null_space
from itertools import combinations_with_replacement
lines=json.loads(Path(__file__).with_name('toe_20261217_dark_tetra.json').read_text())['lines']
B=np.array([[int(a in c) for c in lines] for a in range(40)])
A=B@B.T-4*np.eye(40)
N=null_space(B.T)
S=[]
for i,j in combinations_with_replacement(range(15),2):
    x=np.outer(N[:,i],N[:,j])
    S.append(x+x.T)
S=np.array(S)
D=null_space(S[:,(A+np.eye(40))>0].T)
F=np.concatenate([((8*np.eye(40)-4*A+1)/9)[None],np.einsum('am,aij->mij',D,S)])
assert len(F)==21
L=[]
for c in lines:
    W=np.einsum('aij,bjk->abik',F[:,:,c],F[:,c,:])
    W[0]-=4*F/3
    W=W+W.transpose(1,0,2,3)
    W[np.arange(21),np.arange(21)]*=.5
    L.append(W[np.triu_indices(len(F))].reshape(231,-1))
Y=np.hstack(L)
u=np.linalg.svd(Y@Y.T,compute_uv=False)
x=np.linalg.lstsq(Y[1:].T,-Y[0],rcond=1e-9)[0]
res=np.linalg.norm(x@Y[1:]+Y[0])
print('residual',res,'rank',sum(u>1e-8),flush=True)
# Independent S3 on each of two single dark doublets
a=np.array([[0,1],[1,0]])
b=np.array([[1,0],[-1,-1]])
I=np.eye(2,dtype=int)
assert np.array_equal(np.linalg.matrix_power(a@b,3),I)
def dim(gens):
    return int(16-np.linalg.matrix_rank(np.vstack([np.kron(g,np.eye(4))-np.kron(np.eye(4),g.T) for g in gens])))
dims=[dim([np.kron(t,I) for t in (a,b)]+[np.kron(I,t) for t in (a,b)]),dim([np.kron(t,t) for t in (a,b)])]
assert dims==[1,3]
Q=null_space(Y@Y.T,rcond=1e-10)
R=np.zeros((21,21,Q.shape[1]))
i,j=np.triu_indices(21)
R[i,j]=R[j,i]=Q
A=np.einsum('ijl,ka->ijkla',R,np.eye(21))
v=np.linalg.svd((A-A.swapaxes(1,2)).reshape(21**3,-1),compute_uv=False)
print(v.shape,v[-8:])
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cubic=v.tolist(),commutants=dims,residual=res,singular_squared=u.tolist()),indent=2)+'\n')
