"""Canonical metric cotangent transport and nonlinear ADM Fourier-Galerkin bracket."""
import numpy as np
from itertools import product
from scipy.sparse import coo_matrix
import json

def tensor_transport():
    rng=np.random.default_rng(301);out=[];pairs=[(i,j) for i in range(3) for j in range(i,3)]
    E=[]
    for i,j in pairs:
        a=np.zeros((3,3),int);a[i,j]=a[j,i]=1;E.append(a)
    for K in (3,5):
        pts=list(product(range(-K,K+1),repeat=3));ix={a:i for i,a in enumerate(pts)};D=6*len(pts)
        def V(a,u):
            rr=[];cc=[];vv=[]
            for j,k in enumerate(pts):
                l=tuple(x+y for x,y in zip(k,a))
                if l not in ix:continue
                A=np.outer(a,u)
                for v,h in enumerate(E):
                    z=np.dot(u,k)*h+A@h+h@A.T
                    for b,(i,m) in enumerate(pairs):
                        if z[i,m]:rr.append(6*ix[l]+b);cc.append(6*j+v);vv.append(z[i,m])
            return coo_matrix((np.array(vv,np.int64),(rr,cc)),shape=(D,D)).tocsr()
        low=[6*i+b for i,k in enumerate(pts) if max(map(abs,k))<=K-2 for b in range(6)]
        bd=0
        for _ in range(12):
            a,b=rng.integers(-1,2,(2,3));u,v=rng.integers(-2,3,(2,3));A,B=V(a,u),V(b,v)
            z=A@B-B@A-V(a+b,np.dot(u,b)*v-np.dot(v,a)*u)
            assert z[:,low].nnz==0;bd+=z.nnz
            # Cotangent lift D_A=p^T A q gives exact Poisson bracket D_[A,B].
            q=rng.integers(-2,3,D);p=rng.integers(-2,3,D)
            assert (A.T@p)@(B@q)-(B.T@p)@(A@q)==p@((A@B-B@A)@q)
        out.append(dict(K=K,dimension=D,interior_dimension=len(low),checks=12,boundary_nnz=bd))
    return out

def adm():
    L=256;x=2*np.pi*np.arange(L)/L;freq=np.fft.fftfreq(L)*L
    def derivative(a):
        shape=(L,)+(1,)*(a.ndim-1);return np.fft.ifft(1j*freq.reshape(shape)*np.fft.fft(a,axis=0),axis=0).real
    def proj(a,K):
        f=np.fft.fft(a,axis=0);f[abs(freq)>K]=0;return np.fft.ifft(f,axis=0).real
    def run(amplitude):
        g=np.broadcast_to(np.eye(3),(L,3,3)).copy();p=np.zeros_like(g)
        for i in range(3):
            for j in range(i,3):
                g[:,i,j]+=amplitude*(np.cos(x+(i+2*j)*.7)+.25*np.sin(2*x+(2*i+j)*.3))
                g[:,j,i]=g[:,i,j]
                p[:,i,j]=p[:,j,i]=.3*np.sin(x+(i+3*j)*.6)+.2*np.cos(2*x+(i+j)*.4)
        assert np.min(np.linalg.eigvalsh(g))>0
        inv=np.linalg.inv(g);vol=np.sqrt(np.linalg.det(g));dg=derivative(g)
        G=np.zeros((L,3,3,3))
        for i,j,k in product(range(3),repeat=3):
            G[:,i,j,k]=.5*sum(inv[:,i,l]*((dg[:,l,k] if j==0 else 0)+(dg[:,l,j] if k==0 else 0)-(dg[:,j,k] if l==0 else 0)) for l in range(3))
        dG=derivative(G);Ric=np.zeros_like(g)
        for i,j in product(range(3),repeat=2):
            Ric[:,i,j]=dG[:,0,i,j]- (sum(dG[:,k,i,k] for k in range(3)) if j==0 else 0)
            Ric[:,i,j]+=sum(G[:,k,k,l]*G[:,l,i,j]-G[:,k,j,l]*G[:,l,i,k] for k,l in product(range(3),repeat=2))
        scalar=np.einsum('xij,xij->x',inv,Ric);Ru=inv@Ric@inv
        tr=np.einsum('xij,xij->x',g,p);pl=g@p@g
        kin=np.einsum('xij,xij->x',p,pl)-.5*tr**2
        def variations(N):
            dN=derivative(N);ddN=derivative(dN);hess=-G[:,0]*dN[:,None,None];hess[:,0,0]+=ddN
            lap=np.einsum('xij,xij->x',inv,hess)
            A=N[:,None,None]/vol[:,None,None]*(2*p@g@p-tr[:,None,None]*p-.5*inv*kin[:,None,None])
            A+=vol[:,None,None]*(N[:,None,None]*(Ru-.5*inv*scalar[:,None,None])+inv*lap[:,None,None]-inv@hess@inv)
            B=2*N[:,None,None]/vol[:,None,None]*(pl-.5*tr[:,None,None]*g)
            return A,B
        N=1+.4*np.cos(x);M=.3+np.sin(x)+.2*np.cos(2*x);A,B=variations(N);C,D=variations(M)
        shift=inv[:,:,0]*(N*derivative(M)-M*derivative(N))[:,None];ds=derivative(shift)
        Lie=shift[:,0,None,None]*dg
        Lie[:,0,:]+=np.einsum('xi,xij->xj',ds,g);Lie[:,:,0]+=np.einsum('xi,xij->xj',ds,g)
        want=float(np.mean(np.einsum('xij,xij->x',p,Lie)))
        full=float(np.mean(np.einsum('xij,xij->x',A,D)-np.einsum('xij,xij->x',C,B)))
        assert abs(full-want)<1e-10,(full,want)
        rows=[]
        for K in (2,3,4,6,8,12,16,24):
            v=float(np.mean(np.einsum('xij,xij->x',proj(A,K),proj(D,K))-np.einsum('xij,xij->x',proj(C,K),proj(B,K))))
            rows.append(dict(K=K,bracket=v,defect=abs(v-want)))
        assert rows[-1]['defect']<1e-9
        return dict(amplitude=amplitude,continuum_bracket=full,momentum_constraint=want,min_metric_eigenvalue=float(np.min(np.linalg.eigvalsh(g))),rows=rows)
    return [run(a) for a in (.07,.15,.23)]
if __name__=='__main__':print(json.dumps(dict(tensor=tensor_transport(),ADM=adm()),indent=2))
