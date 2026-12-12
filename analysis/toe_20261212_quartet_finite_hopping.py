"""Exact eighth order quartet transfer and finite-hopping spectral fixed points."""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import root
import json
def setup():
    U=np.zeros((256,16),np.int64);W=U.copy()
    for x in range(16):U[x,x]=U[x+240,x]=1;W[x,x]=1;W[x+240,x]=-1
    T=np.zeros((256,256),np.int64)
    for m in range(256):
        for i in range(4):
            if ((m>>i)^(m>>(i+4)))&1:
                T[m^(1<<i)^(1<<(i+4)),m]=(-1)**((m&((1<<(i+4))-(1<<(i+1)))).bit_count())
    return U,W,T
def gaps(M):
    return [M[1,1]-M[0,0]-M[0,15],M[3,3]-M[0,0]-M[0,15],-2*M[0,15]]
def exact():
    U,W,T=setup();R=np.diag([16 if (m>>4).bit_count()%2 else 14 if (m>>4).bit_count()==2 else 0 for m in range(256)])+7*(W@W.T)
    assert not (R@U).any()
    # W_n = V_n/16^n, E_n = K_n/16^(n-1)
    V=[U];K=[np.zeros((16,16),np.int64)]
    rows=[]
    for n in range(1,9):
        A=U.T@T@V[n-1];assert not (A%2).any();K.append(A//2)
        # exact integer recurrence; norms small enough for int64
        B=T@V[n-1]
        for k in range(1,n):B-=V[n-k]@K[k]
        assert np.max(abs(B))*np.max(abs(R))*256<2**63
        V.append(-R@B)
        assert not (U.T@V[-1]).any()
        assert np.array_equal(K[n],K[n].T)
        if n%2:assert not K[n].any()
        rows.append(dict(order=n,gaps=[str(F(int(v),16**(n-1))) for v in gaps(K[n])],scalar=str(F(int(K[n][0,0]+K[n][0,15]),16**(n-1)))))
    assert rows[3]['gaps']==['147/8','21','21']
    return rows
def spectral(b,c,t):
    U,W,T=setup()
    diag=np.array([[c/2,1,b,1,c/2][(m>>4).bit_count()] for m in range(256)])
    H=np.diag(diag)-c/2*(np.abs(W@W.T)-W@W.T)/2+t*T
    # matrix offdiag desired -c/2; abs-W=2 offdiag
    e,v=eigh(H,subset_by_index=[0,16])
    # symmetry projectors from overlaps with probe Fock sectors
    P=U.T@v/np.sqrt(2);assert min(np.linalg.svd(P[:,:16],compute_uv=False))>.5
    # projected exact effective Hermitian via polar decomposition.
    u,s,w=np.linalg.svd(P[:,:16]);Q=u@w
    M=(Q*e[:16])@Q.T
    g=np.array(gaps(M));assert min(g)>0
    return g,float(e[16]-e[15])
def run():
    rows=exact();scan=[]
    for t in (.025,.05,.1,.15,.2,.3,.4):
        def fun(x):
            g,_=spectral(*x,t);return g[1:]/g[0]-x
        sol=root(fun,[8/7,8/7],tol=1e-8)
        x=sol.x;g,sep=spectral(*x,t)
        assert np.linalg.norm(fun(x))<1e-7
        h=1e-4;J=np.eye(2)+np.column_stack([(fun(x+h*v)-fun(x-h*v))/(2*h) for v in np.eye(2)])
        scan.append(dict(t=t,shape=x.tolist(),gaps=g.tolist(),gap_over_t4=float(g[0]/t**4),band_separation=sep,jacobian_eigenvalues=np.linalg.eigvals(J).real.tolist()))
    # compare fourth/sixth/eighth series with exact gaps
    convergence=[]
    for t in (.025,.05,.1,.2):
        g,_=spectral(8/7,8/7,t)
        approx=np.zeros(3);err=[]
        for k in (4,6,8):
            approx+=np.array([float(F(v)) for v in rows[k-1]['gaps']])*t**k
            err.append(float(np.linalg.norm(g-approx)))
        convergence.append(dict(t=t,errors=err))
    return dict(series=rows,finite_hopping_fixed_shapes=scan,convergence=convergence,scope='exact four-flavor two-cell model; finite hopping shapes numerical, no full Spin10 sixth order')
if __name__=='__main__':print(json.dumps(run(),indent=2))
