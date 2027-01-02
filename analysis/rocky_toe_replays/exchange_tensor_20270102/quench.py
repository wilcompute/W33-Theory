import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/n) for n in ('record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101','clock_covariance_20270102')]
import numpy as np
def relax(N,seed,steps=3000):
    rng=np.random.default_rng(seed)
    z=np.exp(2j*np.pi*rng.random((N,N)))
    for j in range(steps):
        z=5*z+np.roll(z,1,0)+np.roll(z,-1,0)+np.roll(z,1,1)+np.roll(z,-1,1)
        z/=abs(z)
    a,b=[np.angle(np.roll(z,-1,i)*z.conj()) for i in range(2)]
    w=np.rint((a+np.roll(b,-1,0)-np.roll(a,-1,1)-b)/(2*np.pi)).astype(int)
    return z,w
sys.path.insert(0,str(root.parent/"clock_covariance_20270102"))
from defect import C,s,t,X,k,key,reps,tilt
def line(N,texture,cores):
    from scipy.sparse import bsr_matrix,diags,coo_matrix
    from scipy.sparse.linalg import eigsh
    # even-even at B and odd-odd at A, coefficients at physical coordinates
    def part(odd):
        aa=[]
        for i in range(N):
            for j in range(N):
                val=texture[2*i+odd,2*j+odd];x,y=val.real,val.imag
                a,b=tilt(s+.145*x,.125*y)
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
    if np.all(texture==1):return dict(chords=np.sqrt(abs(e[:4])*2).tolist())
    V=V[:,:len(cores)]
    xy=2*np.indices((N,N)).reshape(2,-1).T
    ds=(xy[:,None,:]-(cores+.5)+N)%(2*N)-N
    scores=np.sum(ds**2,axis=2)
    mark=np.repeat(scores[:,1]-scores[:,0],12)
    _,R=np.linalg.eigh(V.T@(mark[:,None]*V))
    L=(V@R)[:,::-1]
    vel=np.diag(L.T@(T.T.conj()@D)@L).real
    weight=(L**2).reshape(-1,12,2).sum(axis=1)
    frac=((scores<64)*weight).sum(0)
    return dict(chords=np.sqrt(abs(e[:4])*2).tolist(),vel=vel.tolist(),fraction=frac.tolist())
if __name__=='__main__':
    texture,w=relax(40,0,1200)
    cores=np.argwhere(w)
    assert len(cores)==2
    out=dict(cores=cores.tolist(),sign=w[w!=0].tolist())
    for name,z in [('direct',texture),('reverse',texture.conj()),('uniform',np.ones_like(texture))]:
        out[name]=line(20,z,cores)
    sys.path.insert(0,str(root.parent/"clock_covariance_20270102"))
    from charge import frame
    from defect import W
    def holonomy(x,y):
        frames=[]
        for i,j in [(0,0),(1,0),(1,1),(0,1)]:
            z=texture[(x+i)%40,(y+j)%40]
            u=.145*z.real;v=.125*z.imag
            par=[0,0,0,u,v]
            F,_=frame(par)
            b=np.kron(C(tilt(s+u,v)[1]),np.eye(3))
            lam=np.sqrt(np.trace(F.conj().T@W(par)@F)/2)
            frames.append(np.vstack([F,b@F/lam])/np.sqrt(2))
        H=np.eye(2)
        for i,F in enumerate(frames):
            U,d,V=np.linalg.svd(F.conj().T@frames[(i+1)%4])
            assert min(d)>.05
            H=H@U@V
        return float(np.trace(H).real/2)
    out['half_trace']=[holonomy(*site) for site in cores]+[holonomy(0,0)]
    out['seeds']=[int(abs(relax(40,seed,1200)[1]).sum()) for seed in range(8)]
    assert np.allclose(out['half_trace'],[-1,-1,1])
    for name,sign in [('direct',-1),('reverse',1)]:
        result=out[name]
        assert np.all(np.sign(result['vel'])==sign*w[w!=0])
        assert min(result['fraction'])>.95 and result['chords'][1]<.001
    print(out)
    (root/'quench.json').write_text(json.dumps(out,indent=1)+'\n')
