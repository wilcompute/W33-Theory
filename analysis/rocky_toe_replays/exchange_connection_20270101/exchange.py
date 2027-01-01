"""Port factorization, loop reconstruction and complementary records."""
from pathlib import Path
import sys,itertools as it,json
import numpy as np
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'record_space_20270101'))
from cone import coin,X
rng=np.random.default_rng(195)
idx=range(4)
def factor(U):
    C=coin(abs(U[0,1:])**2)
    W=np.divide(U,C,out=np.zeros_like(C),where=C!=0)
    L=np.ones(4,complex);R=W[0].copy()
    for i in range(1,4):
        j=1+(i%3)
        L[i]=W[i,j]/R[j]
    R[0]=W[1,0]/L[1]
    return np.max(abs(U-L[:,None]*C*R))
errors=[]
for _ in range(200):
    U=coin(rng.dirichlet([1]*3),rng.choice([-1,1]))
    U=np.exp(1j*rng.normal(size=(4,1)))*U*np.exp(1j*rng.normal(size=4))
    perm=rng.permutation(4)
    errors.append(factor(U[perm][:,perm]))
assert max(errors)<1e-12
def shift(a,i):return np.roll(a,-1,axis=i)
A=rng.normal(size=(4,)+(4,)*4)
g=rng.normal(size=A.shape[1:])
def delta(a,i):return shift(a,i)-a
def curl(A,i,j):return delta(A[j],i)-delta(A[i],j)
B=np.array([a+delta(g,i) for i,a in enumerate(A)])
for i,j in it.combinations(idx,2):
    l,k=sorted(set(idx)-{i,j})
    f=curl(A,i,j)
    assert np.allclose(f,curl(B,i,j))
    assert np.allclose(delta(f,k)+delta(curl(A,j,k),i)+delta(curl(A,k,i),j),0)
    C=coin([.2,.3,.5])
    def path(i,j):
        return C[k,j]*C[j,i]*C[i,l]*np.exp(1j*(A[i]+shift(A[j],i)+shift(shift(A[k],i),j)))
    a,b=path(i,j),path(j,i)
    assert np.allclose(a/b/(C[k,j]*C[j,i]*C[i,l]/(C[k,i]*C[i,j]*C[j,l])),np.exp(1j*f))
def spread(gamma,N=96):
    # Uniform Brillouin-zone grid. Stationary mixed coin at one site.
    k=np.array(list(it.product(np.arange(12)*np.pi/12,repeat=3)))
    U=np.exp(-1j*k@X.T)[:,:,None]*coin([1/3]*3)
    mask=gamma+(1-gamma)*np.eye(4)
    D=np.diag(X[:,0])
    Z=D+0j
    val=np.arange(1,N+1,dtype=float)
    for j in range(1,N):
        Z=(U@Z@U.conj().swapaxes(1,2))*mask
        corr=np.trace(D@Z,axis1=1,axis2=2).real.mean()/4
        val[j:]+=2*np.arange(1,N+1-j)*corr
    if gamma==0:assert abs(val[-1]-sum((N-j)*(-1/3)**j*(2 if j else 1) for j in range(N)))<1.e-9
    return [val[n-1]/n for n in (24,48,96)]
rows=[dict(overlap=g,visibility=g*g,distinguishability=np.sqrt(1-g**4),variance_per_tick=spread(g)) for g in [0,.5,.85,.99,1]]
print(rows)
(p/'exchange.json').write_text(json.dumps(dict(factor_error=float(max(errors)),records=rows),indent=1)+'\n')
