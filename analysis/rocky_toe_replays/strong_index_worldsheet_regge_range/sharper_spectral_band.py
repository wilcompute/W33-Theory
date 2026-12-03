"""Positive spectral lower bounds from Euclidean moments and rational Bernstein checks."""
from fractions import Fraction as Q
from math import comb
import subprocess,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.linalg import eigh

def local_bernstein(d,l,r):
    # Each row evaluates one Bernstein coefficient of the local polynomial
    # in the global monomial coefficient coordinates.
    return [[sum(Q(comb(j,k)*comb(i,k),comb(d,k))*l**(j-k)*(r-l)**k
                    for k in range(min(i,j)+1)) for j in range(d+1)] for i in range(d+1)]
def certificate(M,d,a,b,n=12,noise=0.):
    rows=[]; rhs=[]
    for l,r,lev in [(Q(0),a,0),(a,b,1),(b,Q(1),0)]:
        for j in range(n):
            R=local_bernstein(d,l+(r-l)*Q(j,n),l+(r-l)*Q(j+1,n))
            rows.extend(R);rhs.extend([lev]*(d+1))
    arr=np.array(rows,dtype=float)
    S=np.array([np.trace(A)/np.trace(M[0]) for A in M[:d+1]])
    if noise:
        I=np.eye(d+1)
        arr=np.vstack([np.c_[arr,np.zeros_like(arr)],np.c_[I,-I],np.c_[-I,-I]])
        rhs=np.r_[rhs,np.zeros(2*(d+1))]
        o=linprog(np.r_[-S,np.full(d+1,noise)],A_ub=arr,b_ub=rhs,
                  bounds=[(-1e6,1e6)]*(d+1)+[(0,1e6)]*(d+1),method='highs')
    else:
        o=linprog(-S,A_ub=arr,b_ub=rhs,bounds=[(-1e6,1e6)]*(d+1),method='highs')
    rhs=rhs[:len(rows)]
    assert o.success,o.message
    p=[Q(round(float(x)*10**9),10**9) for x in o.x[:d+1]]
    err=max(sum(c*x for c,x in zip(row,p))-lim for row,lim in zip(rows,rhs))
    p[0]-=max(Q(0),err)
    assert all(sum(c*x for c,x in zip(row,p))<=lim for row,lim in zip(rows,rhs))
    P=sum(float(c)*M[i] for i,c in enumerate(p))
    return eigh(P,M[0],eigvals_only=True),p

def ed(exe,degree):
    lines=subprocess.run([exe],capture_output=True,text=True,check=True).stdout.splitlines()
    rr=[np.fromstring(l,dtype=np.int32,sep=' ') for l in lines]
    a=np.array([r[:3] for r in rr]);cols=np.concatenate([r[3:] for r in rr]);rows=np.repeat(np.arange(len(rr)),[len(r)-3 for r in rr]);del rr
    A=csr_matrix((np.ones(len(cols)),(rows,cols)),shape=(len(a),len(a)))
    assert (A!=A.T).nnz==0
    D=diags(np.asarray(A.sum(axis=1)).ravel())
    q,s,h=2.,.3,.5
    for delta in (0.,1.):
        H=(1-delta)*D-A+.02*diags(a[:,2].astype(float));n=len(a)
        E,g=eigsh(H,k=1,which='SA',tol=2e-12,v0=np.ones(n)/np.sqrt(n));g=g[:,0]
        H=H-E[0]*diags(np.ones(n));p=a[:,:2]/np.sqrt(8)*g[:,None]
        p-=g[:,None]*(g@p)
        f=expm_multiply(-s/q*H,p);f-=expm_multiply(-s/q*H,f)
        R=[f]
        for _ in range(degree//2):R.append(expm_multiply(-h/q*H,R[-1]))
        M=[]
        for i in range(degree+1):
            X=R[i//2].T@R[(i+1)//2]/q
            M.append((X+X.T)/2)
        band=(Q(385,1000),Q(573,1000)) if delta else (Q(560,1000),Q(832,1000))
        z=np.trace(M[1])/np.trace(M[0]);v=eigh(M[2]-2*z*M[1]+z*z*M[0],M[0],eigvals_only=True)[-1]
        lo,hi=band; rr0=min(z-float(lo),float(hi)-z)
        print("delta",delta,"band",tuple(map(float,band)),"chebyshev",max(0,1-v/rr0**2),flush=True)
        for d in range(2,degree+1,2):
            ev,c=certificate(M,d,*band)
            print("degree",d,"all-polarization bound",ev[0],"coeff L1",sum(map(abs,map(float,c))),flush=True)
            print("rational coefficients",*(str(x) for x in c),flush=True)
        for noise in (1e-5,1e-4,1e-3):
            ev,c=certificate(M,degree,*band,noise=noise)
            l1=sum(map(abs,map(float,c)))
            print("uniform hypothetical moment error",noise,"robust bound",max(0,(ev[0]-noise*l1)/(1+noise)),"coeff L1",l1,flush=True)

if __name__=='__main__':
    ed(sys.argv[1],8)
