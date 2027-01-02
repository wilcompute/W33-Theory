from pathlib import Path
import sys,json,numpy as np
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parent/x) for x in ('record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101')]
from sectors import step,dims,C,t,reps,key,X
from vacuum import coins

s=.41219632116696925
k=np.array([1,1,0])*np.pi/2
def U(x):return step(2,*coins(s+x[3],0),k+x[:3])
I=np.zeros(4)
a,b,V=np.linalg.svd(U(I)-np.eye(12))
F=V.conj().T[:,b<1e-7]
M=[1j*F.conj().T@(U(x)-U(-x))@F/2e-6 for x in np.eye(4)*1e-6]

def tilt(t,u):
    a,b=coins(t,0)
    d=np.array([1,1,-2])/np.sqrt(6)
    v=(a+u*d,b-u*d)
    return tuple(x/np.linalg.norm(x) for x in v)
def W(x):return step(2,*tilt(s+x[3],x[4]),k+x[:3])
def line(N,orient=1):
    from scipy.sparse import bsr_matrix,diags,coo_matrix
    from scipy.sparse.linalg import eigsh
    # even-even at B and odd-odd at A, coefficients at physical coordinates
    def part(odd):
        aa=[]
        for i in range(N):
            for j in range(N):
                x,y=np.sin(2*np.pi*(np.array([i,j])+odd/2)/N)
                a,b=tilt(s+.145*x,.125*y*orient)
                if odd:aa.append(np.block([[C(a)[l,h]*reps[key(t[l]@t[h])][2] for h in range(4)]for l in range(4)]))
                else:aa.append(np.kron(C(b),np.eye(3)))
        return bsr_matrix((np.array(aa),np.arange(N*N),np.arange(N*N+1)),shape=(12*N*N,)*2).tocsr()
    def shift(odd):
        idx=np.arange(N*N*12)
        x,y,l=idx//(N*12),idx//12%N,idx%12//3
        u,v=(X[l,:2].T+2*odd-1)//2
        dst=(((x+u)%N)*N+(y+v)%N)*12+idx%12
        return coo_matrix((np.sign(np.cos(X[l]@k)),(dst,idx)),shape=(len(idx),)*2).tocsr()
    A=part(1);B=part(0)
    T=shift(1)@A@shift(0)@B
    Z=diags(np.tile(np.repeat(X[:,2],3),N*N).astype(float))
    D=Z@T+shift(1)@A@Z@shift(0)@B
    # Use real folded spectrum for stability
    H=diags(np.ones(T.shape[0]))-(T.real+T.real.T)/2
    e,V=eigsh(H,k=9,sigma=-1e-7,v0=np.random.default_rng(1).normal(size=T.shape[0]),tol=1e-10)
    print(N,np.sqrt(abs(e)*2),flush=True)
    V=V[:,:4]
    # resolve four near-zero modes via quadrant projectors
    z=np.arange(N)*2*np.pi/N
    mark=np.repeat((np.cos(z)[:,None]+2*np.cos(z)).ravel(),12)
    m,R=np.linalg.eigh(V.T@(mark[:,None]*V))
    L=V@R
    vel=np.diag(L.T@(T.T.conj()@D)@L).real
    print(m,vel,flush=True)
    assert np.allclose(T.imag.data,0) and np.all(np.sign(vel)==orient*np.array([-1,1,1,-1]))
    assert e[4]>100*e[3] and np.linalg.norm((T.T.conj()@T-diags(np.ones(T.shape[0]))).data)<1.e-10
    return dict(orientation=orient,N=N,chord=np.sqrt(abs(e)*2).tolist(),mark=m.tolist(),velocity=vel.tolist())
def charge():
    G=[1j*F.conj().T@(W(x)-W(-x))@F/2.e-6 for x in np.eye(5)*1.e-6]
    speeds=[float(np.linalg.norm(g)/2) for g in G]
    L=[g/v for g,v in zip(G,speeds)]
    err=max(np.linalg.norm(x@y+y@x-2*(i==j)*np.eye(4)) for i,x in enumerate(L) for j,y in enumerate(L))
    chi=np.linalg.eigvalsh(1j*L[0]@L[1]@L[2])
    sign=float(np.trace(np.linalg.multi_dot(L)).real/4)
    assert err<1.e-7 and abs(sign+1)<1.e-7 and np.allclose(chi,[-1,-1,1,1])
    return dict(speeds=speeds,clifford=float(err),orientation=sign,chirality=chi.tolist())
if __name__=='__main__':
    out=dict(local=charge(),line=[line(n) for n in [14,22,30]]+[line(22,-1)])
    (p/'defect.json').write_text(json.dumps(out,indent=1)+'\n')
