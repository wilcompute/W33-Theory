"""Full 3D nonlinear ADM spectral bracket and adaptive paired-mode selection."""
import numpy as np
from itertools import product
import json

def run(N=24):
    shape=(N,)*3;X=np.stack(np.meshgrid(*[2*np.pi*np.arange(N)/N]*3,indexing='ij'),axis=-1)
    K=np.stack(np.meshgrid(*[np.fft.fftfreq(N)*N]*3,indexing='ij'),axis=-1)
    axes=(0,1,2);D=N**3
    def der(a,i):
        f=np.fft.fftn(a,axes=axes);v=K[...,i].reshape(shape+(1,)*(a.ndim-3))
        return np.fft.ifftn(1j*v*f,axes=axes).real
    def fft(a):return np.fft.fftn(a,axes=axes).reshape(D,-1)/D
    g=np.broadcast_to(np.eye(3),shape+(3,3)).copy();p=np.zeros_like(g)
    for i in range(3):
        for j in range(i,3):
            h=.12*(np.cos(X[...,0]+X[...,1]+.6*(i+j))+.5*np.sin(X[...,1]+X[...,2]+.3*(i+2*j))+.3*np.cos(X[...,2]-X[...,0]+.5*j))
            g[...,i,j]+=h;g[...,j,i]=g[...,i,j]
            p[...,i,j]=p[...,j,i]=.3*np.sin(X[...,0]+X[...,2]+.6*(i+3*j))+.2*np.cos(X[...,1]-.5*(i+j))
    inv=np.linalg.inv(g);vol=np.sqrt(np.linalg.det(g));dg=np.stack([der(g,i) for i in range(3)],axis=-3)
    G=np.zeros(shape+(3,3,3))
    for i,j,k in product(range(3),repeat=3):
        G[...,i,j,k]=.5*sum(inv[...,i,l]*(dg[...,j,l,k]+dg[...,k,l,j]-dg[...,l,j,k]) for l in range(3))
    dG=np.stack([der(G,i) for i in range(3)],axis=-4);Ric=np.zeros_like(g)
    for i,j in product(range(3),repeat=2):
        Ric[...,i,j]=sum(dG[...,k,k,i,j]-dG[...,j,k,i,k] for k in range(3))
        Ric[...,i,j]+=sum(G[...,k,k,l]*G[...,l,i,j]-G[...,k,j,l]*G[...,l,i,k] for k,l in product(range(3),repeat=2))
    scalar=np.einsum('...ij,...ij->...',inv,Ric);Ru=inv@Ric@inv
    tr=np.einsum('...ij,...ij->...',g,p);pl=g@p@g;kin=np.einsum('...ij,...ij->...',p,pl)-.5*tr**2
    def variations(n):
        dn=np.stack([der(n,i) for i in range(3)],axis=-1)
        hes=np.stack([np.stack([der(dn[...,j],i) for j in range(3)],axis=-1) for i in range(3)],axis=-2)-np.einsum('...kij,...k->...ij',G,dn)
        lap=np.einsum('...ij,...ij->...',inv,hes)
        A=n[...,None,None]/vol[...,None,None]*(2*p@g@p-tr[...,None,None]*p-.5*inv*kin[...,None,None])
        A+=vol[...,None,None]*(n[...,None,None]*(Ru-.5*inv*scalar[...,None,None])+inv*lap[...,None,None]-inv@hes@inv)
        B=2*n[...,None,None]/vol[...,None,None]*(pl-.5*tr[...,None,None]*g)
        return A,B,dn
    lapses=[1+.4*np.cos(X[...,0]+X[...,1]),.3+np.sin(X[...,1]+X[...,2]),.2+np.cos(X[...,2]-X[...,0]),.5+np.sin(X[...,0]-X[...,1]+X[...,2])]
    data=[variations(n) for n in lapses];F=[(fft(a),fft(b)) for a,b,_ in data];terms=[];wanted=[]
    for i,j in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
        a,b,dn=data[i];c,d,dm=data[j];s=np.einsum('...ij,...j->...i',inv,lapses[i][...,None]*dm-lapses[j][...,None]*dn)
        ds=np.stack([der(s,i) for i in range(3)],axis=-2)
        Lie=np.einsum('...k,...kij->...ij',s,dg)+ds@g+g@np.swapaxes(ds,-1,-2)
        want=float(np.mean(np.einsum('...ij,...ij->...',p,Lie)))
        A,B=F[i];C,Dd=F[j];z=np.sum((A.conj()*Dd-C.conj()*B).real,axis=1);terms.append(z);wanted.append(want)
        assert abs(z.sum()-want)<1e-7,(z.sum(),want)
    terms=np.array(terms);km=K.reshape(-1,3);rad=np.max(abs(km),axis=1)
    # Rigorous (up to numerical quadrature) Cauchy tail estimates, fixed sample.
    def stat(mask):
        err=np.max(abs(terms[:,mask].sum(axis=1)-wanted))
        tail=np.max(np.sum(abs(terms[:,~mask]),axis=1))
        return dict(modes=int(mask.sum()),max_defect=float(err),max_abs_tail=float(tail))
    rows=[]
    # preserve reality by selecting conjugate pairs; rank by maximum aggregate magnitude
    idx=np.arange(N**3).reshape(shape);neg=idx[np.ix_(*[(-np.arange(N))%N]*3)].ravel()
    groups=[(i,int(neg[i])) for i in range(N**3) if i<=neg[i]]
    groups.sort(key=lambda g:-float(np.sum(abs(terms[:,list(set(g))]))))
    for cutoff in (1,2,3,4,5):
        mask=rad<=cutoff;adaptive=np.zeros(N**3,bool)
        for i,j in groups:
            if adaptive.sum()>=mask.sum()-1:break
            adaptive[i]=adaptive[j]=True
        rows.append(dict(K=cutoff,box=stat(mask),adaptive=stat(adaptive)))
    return dict(grid=N,min_metric_eigenvalue=float(np.min(np.linalg.eigvalsh(g))),lapse_pairs=6,continuum_max_residual=float(np.max(abs(terms.sum(axis=1)-wanted))),rows=rows,scope='three dimensional smooth metrics and all tensor components, fixed sample adaptive mask, not state-independent canonical regulator')
if __name__=='__main__':print(json.dumps(run(),indent=2))
