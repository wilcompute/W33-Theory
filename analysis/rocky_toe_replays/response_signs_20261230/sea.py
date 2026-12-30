"""Exact sign of filled-band conformal congruence, with native A15 test.
Run: OPENBLAS_NUM_THREADS=1 python sea.py
"""
import itertools,json
import numpy as np
from numpy.linalg import eigh,eigvalsh
rng=np.random.default_rng(13148)

def neg(H):
    e=eigvalsh(H)
    return float(e[e<0].sum())
def prep(H):
    e,v=eigh(H)
    assert np.min(abs(e))>1e-9
    return e[e<0],e[e>0],v[:,e<0],v[:,e>0]
def kern(H,F):
    a,b,U,V=prep(H); a=-a
    w=abs(V.conj().T@F@U)**2
    z=b[:,None]+a
    h=np.sum(2*b[:,None]*a*w/z)
    chi=np.sum(2*w/z)
    return h,chi
def residual(H,N):
    a,b,U,V=prep(H)
    e,S=eigh(N);r=(S*np.sqrt(e))@S.conj().T
    return neg(r@H@r)-np.trace(N@(U*a)@U.conj().T).real
def random_tests():
    errors=[];mins=[];jensen=[];ratio=[]
    for n in [2,3,4,6,10,20]:
        for k in range(20):
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            V,_=np.linalg.qr(z)
            e=rng.uniform(.4,4,n);e[:n//2]*=-1
            H=(V*e)@V.conj().T
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            F=(Z+Z.conj().T)/2
            F/=np.linalg.norm(F,2)
            f=1e-3
            v1=residual(H,np.eye(n)+f*F);v2=residual(H,np.eye(n)-f*F)
            h,c=kern(H,F)
            err=abs((v1+v2)/f**2-h)
            errors.append(err)
            assert err<2e-5
            assert min(abs(e))**2*c-1e-10<=h<=max(abs(e))**2*c+1e-10
            ratio.append(h/c)
            X=Z@Z.conj().T/n+.1*np.eye(n)
            Y=np.diag(rng.uniform(.1,3,n))
            rX,rY=residual(H,X),residual(H,Y)
            rXY=residual(H,.37*X+.63*Y)
            assert min(rX,rY,rXY)>-1e-10
            mins.extend([rX,rY,rXY])
            d=.37*rX+.63*rY-rXY
            assert d>=-1e-10
            jensen.append(d)
            N=(V*rng.uniform(.1,3,n))@V.conj().T
            assert abs(residual(H,N))<1e-10
            # Matched oscillator vacuum, same single-particle abs frequencies.
            r=np.sqrt(np.diag(Y));hN=H*r[:,None]*r
            bos=.5*np.sum(abs(eigvalsh(hN)))
            ferm=neg(hN)
            assert abs(ferm+bos-.5*np.trace(hN).real)<1e-10
    return dict(count=len(errors),max_hessian_error=max(errors),min_noncommuting_residual=min(mins),min_convexity_deficit=min(jensen),ratio_range=[min(ratio),max(ratio)])
# A15 convention from parallel Pass13144 (coordinates /4, directed bonds).
A=np.array([(0,0,0),(2,2,2),(1,2,0),(3,2,0),(0,1,2),(0,3,2),(2,0,1),(2,0,3)],int)
bonds=[]
for i,j in itertools.product(range(8),repeat=2):
    for g in itertools.product([-1,0,1],repeat=3):
        d=A[j]+4*np.array(g)-A[i];q=int(d@d)
        if 0<q<.65**2*16:bonds.append((i,j,np.array(g),d/4,np.sqrt(q)/4))
K=8
w=6*K/sum(b[-1]**2 for b in bonds)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
al=np.array([np.kron(s[0],x) for x in s]);be=np.kron(s[2],np.eye(2))
def bloch(k,r,m):
    H=np.kron(np.eye(K),m*be).astype(complex)
    for i,j,g,d,l in bonds:
        h=w*(-1j*np.tensordot(d,al,1)-r*l*be)/2
        H[4*i:4*i+4,4*j:4*j+4]+=h*np.exp(1j*d@k)
        H[4*i:4*i+4,4*i:4*i+4]+=r*w*l*be/2
    assert np.max(abs(H-H.conj().T))<1e-12
    return H
def a15():
    out=[];maxerr=0
    # Same fixed transverse twists as Pass13147; a tiny supplied mass avoids exact zero.
    for r in [1.,.5]:
        for L in [8,12,16,24,32]:
            for nq in [1,2]:
                q=2*np.pi*nq/L
                hess=0.;base=0.
                for ky,kz in itertools.product([np.pi/4,3*np.pi/4],repeat=2):
                    for twist in [.5,1.5]:
                        for ix in range(L):
                            k=np.array([(2*np.pi*ix+np.pi*twist)/L,ky,kz])
                            H=bloch(k,r,0)
                            a,b,U,V=prep(H);a=-a
                            base-=sum(a)
                            for sg in [-1,1]:
                                _,bb,_,VV=prep(bloch(k+np.array([sg*q,0,0]),r,0))
                                z=abs(VV.conj().T@U)**2/4
                                hess+=np.sum(2*bb[:,None]*a*z/(bb[:,None]+a))
                # cos potential introduces both signs, correct normalized per text.
                hess/=8*L*K;base/=8*L*K
                out.append(dict(wilson=r,L=L,q=q,sea_E0=base,geometric_E2=hess/2,geometric_E2_over_q2=hess/(2*q*q),boson_geometric_E2=-hess/2))
                assert hess>0
    # Direct native supercell exact nonlinear deformation and derivative for four profiles.
    for r in [1.,.5]:
        L=8;k=np.array([np.pi*.5/L,np.pi/4,np.pi/4])
        H=np.zeros((4*K*L,)*2,complex)
        for i,j,g,d,l in bonds:
            h=w*(-1j*np.tensordot(d,al,1)-r*l*be)/2*np.exp(1j*d@k)
            for c in range(L):
                a=(c*K+i)*4;b=(((c+g[0])%L)*K+j)*4
                H[a:a+4,b:b+4]+=h
                H[a:a+4,a:a+4]+=r*w*l*be/2
        pos=np.concatenate([A[:,0]/4+c for c in range(L)])
        for nq in [1,2]:
            F=np.diag(np.repeat(np.cos(2*np.pi*nq*pos/L),4))
            h,chi=kern(H,F)
            f=2e-3
            plus=residual(H,np.diag(np.exp(f*np.diag(F))))
            minus=residual(H,np.diag(np.exp(-f*np.diag(F))))
            err=abs((plus+minus)/f**2-h)/(K*L)
            assert err<1e-5
            maxerr=max(maxerr,err)
    return dict(directed_bonds=len(bonds),weight=w,rows=out,supercell_hessian_error=maxerr)
if __name__=='__main__':
    print(json.dumps(dict(random=random_tests(),a15=a15()),indent=2))
