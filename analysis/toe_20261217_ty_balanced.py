"""Balanced level (1,1) on Fermat Tian-Yau. HYM Galerkin for O(1,-1)."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.linalg import null_space
import json
from pathlib import Path
M=np.array([[1,0,0,0],[0,2,0,0],[0,0,0,3],[0,0,4,0.]])
rng=np.random.default_rng(884)
def random_plane(n):
    return np.linalg.qr(rng.normal(size=(4,n))+1j*rng.normal(size=(4,n)))[0]
def cubic(L):
    a,b=L.T
    for z in np.roots([sum(b**3),3*sum(b*b*a),3*sum(b*a*a),sum(a**3)]):
        v=a+z*b
        yield v/np.linalg.norm(v)
def generate(n):
    P=null_space(M.reshape(1,16))
    for i in range(n):
        swap=i%2
        for a in cubic(random_plane(2)):
            R=random_plane(3)
            for b in cubic(R@null_space((a@(M.T if swap else M)@R)[None,:])):
                x,y=(b,a) if swap else (a,b)
                assert abs(x@M@y)<1e-9
                X,Y=null_space(x.conj()[None,:]),null_space(y.conj()[None,:])
                J=np.zeros((3,6),complex)
                J[0,:3]=3*x**2@X
                J[1,3:]=3*y**2@Y
                J[2]=np.r_[X.T@M@y,x@M@Y]
                D=null_space(J)
                U,V=X@D[:3],Y@D[3:]
                s=P.T@np.kron(x,y)
                W=P.T@(np.kron(U,y[:,None])+np.kron(x[:,None],V))
                yield s,W,U.conj().T@U,1/np.linalg.det(J@J.conj().T).real,x,y,U,V
def run():
    S,W,G,w,x,y,U,V=map(np.array,zip(*generate(2400)))
    w/=w.mean()
    tr=np.arange(len(S))<int(len(S)*.75)
    def dagger(z):return z.conj().swapaxes(-1,-2)
    def measure(H):
        norm=np.einsum('ni,ij,nj->n',S.conj(),H,S).real
        A=dagger(W)@H
        b=A@S[:,:,None]
        g=(A@W-b@dagger(b)/norm[:,None,None])/norm[:,None,None]
        density=np.linalg.det(g).real/w
        return g,density,norm
    def error(d):
        return [float(np.average(abs(d[t]/np.average(d[t],weights=w[t])-1),weights=w[t])) for t in (tr,~tr)]
    H=np.eye(15)
    start=error(measure(H)[1])
    hist=[]
    for i in range(50):
        norm=np.einsum('ni,ij,nj->n',S.conj(),H,S).real
        T=(S[tr].T*(w[tr]/norm[tr]))@S[tr].conj()*15/w[tr].sum()
        H=np.linalg.inv(T)
        H/=np.linalg.det(H).real**(1/15)
        hist.append(float(np.linalg.norm(np.eye(15)-T@H)))
    g,d,_=measure(H)
    B=np.linalg.inv(g)
    target=np.trace(B@(2*G-np.eye(3)),axis1=1,axis2=2).real
    # Laplacian of normalized projective moment maps
    def basis(z,Z):
        p=Z@B@dagger(Z)
        L=p-np.trace(p,axis1=1,axis2=2)[:,None,None]*(z[:,:,None]*z[:,None,:].conj())
        return np.column_stack([L.real.reshape(len(L),16),L.imag.reshape(len(L),16)])
    F=np.column_stack([basis(x,U),basis(y,V)])
    # invariant diagonal moments under diagonal Z3
    mask=[0,1,4,5,10,15,17,20]
    F=F[:,mask+[32+j for j in mask]]
    wt=np.sqrt(w*d)
    beta=np.linalg.lstsq(F[tr]*wt[tr,None],-target[tr]*wt[tr],rcond=1e-10)[0]
    def rms(v):return [float(np.sqrt(np.average(v[t]**2,weights=wt[t]**2))) for t in (tr,~tr)]
    result=dict(points=len(S),ess=w.sum()**2/(w@w),before=start,balanced=error(d),
        H=H.tolist(),hym_before=rms(target),hym_after=rms(target+F@beta),coeff=beta.tolist())
    print({k:v for k,v in result.items() if k not in ['H','coeff']})
    return result
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2,default=lambda z:[z.real,z.imag])+'\n')
