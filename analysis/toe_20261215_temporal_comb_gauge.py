import numpy as np
from scipy.linalg import eigh
from scipy.sparse.linalg import eigsh, LinearOperator, cg
from scipy.sparse import diags, eye, kron, csr_matrix
from numpy.polynomial.legendre import leggauss
from itertools import product
import json

def comb():
    S=np.eye(9).reshape(3,3,3,3).transpose(1,0,2,3).reshape(9,9)
    def apply(psi,U,i,j):
        a=np.moveaxis(psi,(i,j),(0,1));a=(U@a.reshape(9,-1)).reshape(a.shape);return np.moveaxis(a,(0,1),(i,j))
    psi=np.zeros((3,)*5,complex)
    for a,b in product(range(3),repeat=2):psi[a,a,b,b,0]=1/3
    rows=[]
    for t in [0,.1,.25,.5,.75,1]:
        U=np.sqrt(1-t)*np.eye(9)+1j*np.sqrt(t)*S
        v=apply(apply(psi,U,1,4),U.conj().T,3,4).reshape(81,3)
        J=v@v.conj().T; A=J.reshape((3,)*8)
        tr=np.trace(A,axis1=3,axis2=7).reshape(27,27);j1=np.trace(tr.reshape(9,3,9,3),axis1=1,axis2=3)
        err=np.max(abs(tr-np.kron(j1,np.eye(3)/3)))
        err=max(err,np.max(abs(np.trace(j1.reshape(3,3,3,3),axis1=1,axis2=3)-np.eye(3)/3)))
        neg=-np.minimum(np.linalg.eigvalsh(A.transpose(4,5,2,3,0,1,6,7).reshape(81,81)),0).sum()
        s=np.zeros((3,3,3),complex)
        for a in range(3):s[a,a,0]=1/np.sqrt(3)
        s=apply(s,U,1,2);rho=np.einsum('ase,bsf->aebf',s,s.conj())
        v2=np.zeros((3,3,3,3,3,3),complex);v2[:,0,:,:,0,:]=rho
        UU=np.kron(np.eye(3),U.conj().T);r2=UU@v2.reshape(27,27)@UU.conj().T
        Jb=np.trace(r2.reshape((3,)*6),axis1=2,axis2=5).reshape(9,9);phi=np.eye(3).ravel()/np.sqrt(3)
        F=float(np.real(phi@Jb@phi));nb=-np.minimum(np.linalg.eigvalsh(Jb.reshape((3,)*4).transpose(0,3,2,1).reshape(9,9)),0).sum()
        assert err<1e-12 and abs(F-(1+2*t)**2/9)<1e-12 and abs(nb-t*t)<1e-12
        rows.append(dict(swap_probability=t,causal_error=float(err),comb_temporal_negativity=float(neg),break_fidelity=F,break_negativity=float(nb),choi_rank=int(np.linalg.matrix_rank(J,tol=1e-10))))
    return rows

def rotor():
    rows=[]
    for lam in [1,2,3,4,6]:
        for N in [27,81]:
            n=np.arange(N)-N//2; a,b=np.meshgrid(n,n,indexing='ij'); c=(a-b+N//2)%N-N//2;r=(lam/N)**2
            S=csr_matrix((np.ones(N),(np.arange(N),(np.arange(N)+1)%N)),shape=(N,N));B=eye(N)*1-(S+S.T)/2;H=(kron(B,eye(N))+kron(eye(N),B))/r+diags((r/2*(3*a*a+3*b*b+c*c)).ravel())
            E,v=eigsh(H,k=1,which='SA',tol=1e-11,v0=np.ones(N*N));v=v[:,0];out=[]
            for f in [a,c]:
                d=(((f+1+N//2)%N-N//2)**2-f*f).ravel();s=0;nodes,weights=leggauss(8);vv=v
                for t,w in zip((nodes+1)/2,weights/2):
                    e,u=eigsh(H+diags(r*t*d/2),k=1,which='SA',tol=1e-11,v0=vv);vv=u[:,0];s+=w*np.dot(d,vv*vv)/2
                out.append(float(s))
            rows.append(dict(lam=lam,N=N,exterior=out[0],shared=out[1]))
        N=81;n=np.arange(N)-N//2;x,y=np.meshgrid(n/N,n/N,indexing='ij');z=(x-y+.5)%1-.5
        p=np.fft.fftfreq(N)*N;K=2*np.pi**2*(p[:,None]**2+p[None,:]**2)/lam**2;pot=lam**2*(3*x*x+3*y*y+z*z)/2
        def h(v):a=v.reshape(N,N);return (np.fft.ifft2(K*np.fft.fft2(a)).real+pot*a).ravel()
        op=LinearOperator((N*N,N*N),matvec=h,dtype=float);ev,u=eigsh(op,k=1,which='SA',tol=1e-10,v0=np.ones(N*N));v=u[:,0];E=ev[0];vv=v.reshape(N,N)
        ft=np.fft.fft(vv,axis=0)/N
        for name,f,target in [('exterior',x,np.full(N,.5)),('shared',z,(n/N+.5))]:
            phase=np.exp(2j*np.pi*p[:,None]*(target[None,:]+(N//2)/N));density=float(N*np.sum(abs(np.sum(ft*phase,axis=0))**2))
            rhs=(f.ravel()*v);rhs-=v*np.dot(v,rhs)
            A=LinearOperator((N*N,N*N),matvec=lambda q:h(q)-E*q+v*np.dot(v,q),dtype=float)
            pre=LinearOperator((N*N,N*N),matvec=lambda q:np.fft.ifft2(np.fft.fft2(q.reshape(N,N))/(K+1)).real.ravel(),dtype=float)
            sol,info=cg(A,rhs,M=pre,rtol=1e-10,maxiter=1000);assert info==0
            virtual=float(lam**2*np.dot(rhs,sol));rows.append(dict(lam=lam,continuum=name,boundary=density,virtual=virtual,susceptibility=(1-density)/2-virtual))
    return rows
if __name__=='__main__':print(json.dumps(dict(comb=comb(),rotor=rotor()),indent=2))
