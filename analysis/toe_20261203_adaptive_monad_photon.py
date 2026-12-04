"""Long-range guide and independent magnetic insertion controls for adaptive_monad_dressed."""
import itertools as it,math,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from numba import njit
from toe_20261203_wilson_flip_sum_dynamics import lattice
ROOT=Path(__file__).resolve().parents[1]
def kernel(L,kind,b):
    sites=np.array(list(it.product(range(L),repeat=3)));q=2*np.pi*sites/L
    w=np.sqrt(np.sum(4*np.sin(q/2)**2,axis=1));f=np.zeros(len(w))
    if kind=='local':f[1:]=2*b
    else:f[1:]=2*b*math.sqrt(6)/w[1:]
    K=np.zeros((3*L**3,3*L**3))
    G=(np.cos((sites[:,None,:]-sites[None,:,:])@q.T)*f).sum(axis=2)/L**3
    for a in range(3):K[a::3,a::3]=G
    assert np.max(abs(K-K.T))<1e-12
    return K
@njit
def rates(x,u,es,selfs,rt):
    R=0.
    for j in range(len(es)):
        df=u[es[j,0]]+u[es[j,1]]-u[es[j,2]]-u[es[j,3]]
        for si in range(2):
            s=2*si-1;w=1.;z=0
            for k in range(4):
                i=es[j,k];m=x[i];n=m+(s if k<2 else -s)
                if abs(n)>2:w=0.;break
                w*=math.sqrt(1-m*n/6);z+=int(m==0)+int(n==0)
            R+=w*(1-z/(324*64**2))*math.exp(-s*df-selfs[j]);rt[2*j+si]=R
    D=0.
    for m in x:D+=m*m/6-(1/(27*64)-1/(486*64**2))*int(m==0)
    return R,D-R
@njit
def evolve(x,u,es,kv,selfs,rt,tau):
    left=tau;logw=0.
    while left>0:
        R,E=rates(x,u,es,selfs,rt);dt=-math.log(max(1e-300,np.random.random()))/R if R>0 else left+1
        logw-=E*min(dt,left)
        if dt>=left:break
        p=np.searchsorted(rt,np.random.random()*R,side='right');j=p//2;s=2*(p%2)-1
        for k in range(4):x[es[j,k]]+=s if k<2 else -s
        u+=s*kv[j]
        left-=dt
    return logw
@njit
def run_mc(es,c,K,kv,selfs,L,seed,M,ng,r):
    np.random.seed(seed);N=c.shape[1];x=np.zeros((M,N),np.int8);u=np.zeros((M,N))
    for j in range(r):x[:,3*j*L*L]=1
    for i in range(M):u[i]=K@x[i].astype(np.float64)
    rt=np.zeros(2*len(es));fw=25;lags=np.array([0,2,6,12]);hist=np.zeros((M,fw+13,2));corr=np.zeros((4,2));samples=0
    energy=0.;ess=0.;unique=0.;tau=.1
    for gen in range(ng):
        logs=np.empty(M)
        for i in range(M):
            logs[i]=evolve(x[i],u[i],es,kv,selfs,rt,tau)
            for j in range(fw+12,0,-1):hist[i,j]=hist[i,j-1]
            for a in range(2):hist[i,0,a]=np.sum(c[a]*x[i])
        mx=np.max(logs);w=np.exp(logs-mx);cum=np.cumsum(w);tot=cum[-1]
        ids=np.searchsorted(cum,(np.random.random()+np.arange(M))/M*tot)
        x=x[ids].copy();u=u[ids].copy();hist=hist[ids].copy()
        if gen>=ng//2:
            energy-=(mx+math.log(tot/M))/tau;ess+=tot*tot/np.sum(w*w)/M;unique+=len(np.unique(ids))/M
            if gen%2==0:
                for i in range(M):
                    for j in range(4):
                        for a in range(2):corr[j,a]+=hist[i,fw,a]*hist[i,fw+lags[j],a]/M
                samples+=1
    assert np.max(np.abs(u[0]-K@x[0].astype(np.float64)))<1e-8
    den=ng-ng//2
    return energy/den,corr/samples,ess/den,unique/den,x
def mc(configs=None):
    rows=[]
    if configs is None:configs=[(4,'local',.22,64,140,(0,1,2)),(4,'fourier',.22,64,140,(0,1,2)),(4,'fourier',.22,128,140,(0,1,2)),(6,'fourier',.22,32,100,(0,2,3))]
    for L,kind,b,M,ng,separations in configs:
        es,c,G=lattice(L);K=kernel(L,kind,b);P=np.zeros((len(es),K.shape[0]))
        for j,p in enumerate(es):P[j,p]=[1,1,-1,-1]
        kv=P@K;selfs=.5*np.sum(P*kv,axis=1);base=[]
        # Verify incremental guide ratio against direct quadratic form.
        rng=np.random.default_rng(7);x=rng.integers(-2,3,len(K));p=P[1]
        assert abs(-p@K@x-selfs[1]+.5*((x+p)@K@(x+p)-x@K@x))<1e-10
        for r in separations:
            runs=[]
            for seed in (101,202):
                z,C,ess,u,x=run_mc(es,c,K,kv,selfs,L,seed,M,ng,r)
                q=np.zeros(L**3,int)
                if r:q[0]=1;q[r*L*L]=-1
                assert np.all(x@G.T==q) and np.all(x[:,0::3].sum(axis=1)==r)
                runs.append(dict(energy=z,corr=C.tolist(),ess=ess,unique=u))
            a=dict(r=r,runs=runs,mean=float(np.mean([z['energy'] for z in runs])))
            if r:
                dd=np.array([z['energy'] for z in runs])-np.array([z['energy'] for z in base[0]['runs']])
                a.update(delta=float(dd.mean()),seed_se=float(dd.std(ddof=1)/math.sqrt(2)))
            base.append(a)
            print('MC',L,kind,M,r,a['mean'],a.get('delta'),flush=True)
        rows.append(dict(L=L,guide=kind,b=b,M=M,ng=ng,rows=base))
    return dict(scan=rows,scope='pilot at two seeds per point, one nonlocal guide parameter, no forward/time/volume convergence; full integer Gauss and winding constraints')

def magnetic():
    sites=list(it.product(range(2),repeat=2));idx={(v,a):2*i+a for i,v in enumerate(sites) for a in range(2)}
    sh=lambda v,a:tuple((x+(i==a))%2 for i,x in enumerate(v))
    P=np.zeros((8,4),int)
    for j,v in enumerate(sites):
        for i,d in [(idx[v,0],1),(idx[sh(v,0),1],1),(idx[sh(v,1),0],-1),(idx[v,1],-1)]:P[i,j]+=d
    st=sorted({tuple(x) for h in it.product(range(-4,5),repeat=3) if max(abs(x:=P@np.array((0,)+h)))<=2})
    X=np.array(st);ix={x:i for i,x in enumerate(st)};N=len(st);A=np.zeros((N,N));B=np.zeros((N,N),complex);B0=B.copy();B2=B.copy()
    for i,x in enumerate(X):
        for v,p in zip(sites,P.T):
            y=x+p
            if tuple(y) not in ix:continue
            mask=p!=0;z=np.count_nonzero(x[mask]==0)+np.count_nonzero(y[mask]==0)
            a0=np.prod(np.sqrt(1-x[mask]*y[mask]/6));a=a0*(1-z/(324*64**2));j=ix[tuple(y)]
            A[j,i]+=a;A[i,j]+=a
            for M,b in [(B,a),(B0,a0),(B2,a0*(1+np.sum(x[mask]**2+y[mask]**2)/16))]:
                b=b*(-1)**v[0]/(4j);M[j,i]+=b;M[i,j]+=b.conjugate()
    Z=np.count_nonzero(X==0,axis=1);D=np.sum(X*X,axis=1)/6-Z/(27*64)+Z/(486*64**2);H=np.diag(D)-A
    ev,V=eigh(H);E=ev[0];g=V[:,0]
    O=np.diag([sum(x[idx[v,1]]*(-1)**v[0] for v in sites)/2 for x in X])
    assert np.linalg.norm(1j*(H@O-O@H)-4*B)<1e-10
    v=B@g;v0=B0@g;v2=B2@g;z=v2-v*(np.vdot(v,v2)/np.vdot(v,v))
    def spec(x):
        x=x-g*np.vdot(g,x);w=abs(V.T@x)**2;S=w.sum()
        return dict(S=float(S),centroid=float(w@(ev-E)/S),lowest=float(min((ev-E)[w>S*1e-9])),weights=w.tolist())
    return dict(N=N,E=E,commutator_residual=float(np.linalg.norm(1j*(H@O-O@H)-4*B)),bare_magnetic_relative_difference=float(np.linalg.norm(v0-v)/np.linalg.norm(v)),electric=spec(O@g),magnetic=spec(v),bare_magnetic=spec(v0),independent_flux_weighted=spec(z),scope='exact 2D L2 spectral control, corrected magnetic equals electric current, independent flux-weighted insertion not physical continuum B')
if __name__=='__main__':
    p=ROOT/'data/toe_20261203_adaptive_monad_photon.json'
    r=dict(magnetic=magnetic());p.write_text(json.dumps(r,indent=2,default=lambda x:x.item())+'\n')
    print('MAG', {k:v if not isinstance(v,dict) else {a:b for a,b in v.items() if a!='weights'} for k,v in r['magnetic'].items()},flush=True)
    r['mc']=mc();p.write_text(json.dumps(r,indent=2,default=lambda x:x.item())+'\n');print('PASS',len(r),flush=True)
