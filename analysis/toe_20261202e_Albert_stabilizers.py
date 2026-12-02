import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,json
from scipy.linalg import svd
# Real Albert algebra via Cayley-Dickson octonions, symmetric Hermitian coordinates.
def conj(x):
    y=x.copy();y[1:]*=-1;return y
def mul(x,y):
    if len(x)==1:return x*y
    n=len(x)//2;a,b=x[:n],x[n:];c,d=y[:n],y[n:]
    return np.r_[mul(a,c)-mul(conj(d),b),mul(d,a)+mul(b,conj(c))]
O=np.eye(8);T=np.array([[mul(a,b) for b in O] for a in O])
assert np.allclose(T[1:,0],O[1:])
def mm(A,B):return np.einsum('ija,jkb,abc->ikc',A,B,T,optimize=True)
E=np.zeros((27,3,3,8))
for i in range(3):E[i,i,i,0]=1
n=3
for i,j in [(0,1),(0,2),(1,2)]:
    for a in O:
        E[n,i,j]=a/np.sqrt(2);E[n,j,i]=conj(a)/np.sqrt(2);n+=1
L=np.array([[np.einsum('kabd,abd->k',E,(mm(A,B)+mm(B,A))/2) for B in E] for A in E]).transpose(0,2,1)
# Derivations [L_a,L_b] generate f4; traceless multiplications complete e6(-26).
D=np.array([(a@b-b@a).ravel() for i,a in enumerate(L) for b in L[i+1:]])
u,s,v=svd(D,full_matrices=False);F=v[s>1e-9].reshape(-1,27,27);assert len(F)==52
unit=np.r_[np.ones(3),np.zeros(24)]
assert max(np.linalg.norm(a@unit) for a in F)<1e-10
G=np.concatenate([F,L[3:],[(L[0]-L[1])/np.sqrt(2),(L[0]+L[1]-2*L[2])/np.sqrt(6)]])
assert len(G)==78
rng=np.random.default_rng(41226)
rows=[]
for trial in range(5):
    Q=[unit,np.r_[1.,2.,3.,np.zeros(24)],rng.normal(size=27),rng.normal(size=27)]
    for n in range(1,5):
        M=np.concatenate([np.einsum('aij,j->ia',G,q) for q in Q[:n]],axis=0)
        _,s,v=svd(M,full_matrices=True);r=int(sum(s>1e-9));K=v[r:]
        rows.append(dict(trial=trial,vectors=n,stabilizer_dimension=78-r,min_nonzero=float(s[r-1]),residual=float(np.linalg.norm(M@K.T))))
print('RESULT '+json.dumps(dict(rows=rows,derivations=52,scope='Actual real Albert algebra E6(-26) infinitesimal stabilizers of independent Jordan vectors. Not D-flat multi-E8 sectors or complex quantum vacuum; complexification of real rank at these examples.')),flush=True)
