import numpy as np,itertools,json
from pathlib import Path
from scipy.linalg import eigh
from scipy.signal import fftconvolve

def strip(N,M,p,t,charge=0):
    B=np.zeros((3*N+1,N),int);G=np.zeros((2*(N+1),3*N+1),int)
    for j in range(N):
        B[j,j]=1;B[N+j,j]=-1;B[2*N+j,j]=-1;B[2*N+j+1,j]=1
        G[j,j]=1;G[j+1,j]=-1;G[N+1+j,N+j]=1;G[N+2+j,N+j]=-1
    for j in range(N+1):G[j,2*N+j]=1;G[N+1+j,2*N+j]=-1
    assert np.max(abs(G@B))==0
    rows=list(itertools.product(range(-M,M+1),repeat=N));ix={r:i for i,r in enumerate(rows)}
    e=np.array(rows)@B.T
    path=np.zeros(3*N+1);path[:charge]=1
    E=e+path
    assert np.all(E@G.T==path@G.T)
    cost=t*np.sum(abs(E)**p,axis=1);weight=np.exp(-(cost-cost.min()));prob=weight/weight.sum();psi=np.sqrt(prob)
    H=np.zeros((len(rows),len(rows)))
    for l,r in enumerate(rows):
        for j in range(N):
            for a in (-1,1):
                nr=list(r);nr[j]+=a;nr=tuple(nr)
                if nr not in ix:continue
                m=ix[nr];dc=cost[m]-cost[l];rate=np.exp(-max(0,dc))
                H[l,l]+=rate;H[l,m]-=np.exp(-abs(dc)/2)
    assert np.max(abs(H-H.T))<1e-13
    assert np.linalg.norm(H@psi)<1e-10
    vals,V=eigh(H);assert abs(vals[0])<1e-10
    # magnetic coupling spectral sum rule, arbitrary normalised test on links
    eig,U=eigh(B@B.T);u=U[:,np.where(eig>1e-8)[0][0]]
    f=E@u;f=f-np.dot(prob,f);exc=psi*f;m0=np.dot(exc,exc);m1=np.dot(exc,H@exc)
    weights=abs(V.T@exc)**2;dirich=0.
    for l,r in enumerate(rows):
        for j in range(N):
            for a in (-1,1):
                nr=list(r);nr[j]+=a;nr=tuple(nr)
                if nr not in ix:continue
                m=ix[nr];dirich+=.5*prob[l]*np.exp(-max(0,cost[m]-cost[l]))*(f[m]-f[l])**2
    bound=np.dot(B.T@u,B.T@u)
    assert abs(m1-dirich)<1e-10 and abs(m1-np.dot(vals,weights))<1e-9 and m1<=bound+1e-10
    Zlog=float(np.log(weight.sum())-cost.min())
    return dict(N=N,M=M,p=p,t=t,charge=charge,dim=len(rows),ground=float(vals[0]),gap=float(vals[1]),log_partition=Zlog,variance=float(m0),first_moment=float(m1),dirichlet=float(dirich),bound=float(bound),mean_freq=float(m1/m0),dominant_freq=float(vals[np.argmax(weights)]),dominant_fraction=float(max(weights)/m0))

def mobility(N,M,p,t):
    B=np.zeros((3*N+1,N))
    for j in range(N):
        B[j,j]=1;B[N+j,j]=-1;B[2*N+j,j]=-1;B[2*N+j+1,j]=1
    E=np.array(list(itertools.product(range(-M,M+1),repeat=N)))@B.T
    amps=[];Z=[]
    for r in range(N+1):
        path=np.zeros(3*N+1);path[:r]=1
        c=t*np.sum(abs(E+path)**p,axis=1);w=np.exp(-(c-c.min()));Z.append(float(np.log(w.sum())-c.min()));amps.append(np.sqrt(w/w.sum()))
    overlap=[float(np.dot(amps[r],amps[r+1])) for r in range(N)]
    assert all(0<a<=1+1e-13 for a in overlap)
    midpoint=[]
    if p==2:
        for r in range(N):
            path=np.zeros(3*N+1);path[:r]=1;path[r]=.5
            c=t*np.sum((E+path)**2,axis=1);logz=np.log(np.exp(-(c-c.min())).sum())-c.min()
            val=np.exp(logz-t/4-(Z[r]+Z[r+1])/2);midpoint.append(float(val))
        assert np.max(abs(np.array(overlap)-midpoint))<1e-12
    return dict(N=N,M=M,p=p,t=t,mobility=overlap,midpoint=midpoint,classical_costs=(Z[0]-np.array(Z)).tolist())

def bundle(p,t,N):
    n=np.arange(-40,41);w=np.exp(-t*abs(n)**p);w/=w.sum();var=np.dot(w,n*n)
    # FFT convolution of independently summed repair costs, central values only
    out=np.array([1.])
    for j in range(N):
        out=fftconvolve(out,w);out=np.maximum(out,0);out/=out.sum()
    c=N*40
    q=max(1,int(round(np.sqrt(N*var))));f1=-np.log(out[c+1]/out[c]);fq=-np.log(out[c+q]/out[c])
    return dict(p=p,t=t,N=N,variance=float(var),central_curvature_ratio=float(f1*2*N*var),Q=q,scaled_Q=float(q/np.sqrt(N*var)),cost=float(fq),gaussian_cost=float(q*q/(2*N*var)))

def dual(p,t):
    n=np.arange(-50,51);v=np.dot((-1.)**n,np.exp(-t*abs(n)**p))
    return dict(p=p,t=t,F_pi=float(v))
if __name__=='__main__':
    rk=[strip(N,M,p,t,c) for N,M in [(2,3),(3,2),(4,1)] for p in (1,2,4) for t in (.2,.7) for c in (0,N)]
    for j in range(0,len(rk),2):
        rk[j+1]['classical_source_cost']=rk[j]['log_partition']-rk[j+1]['log_partition']
        assert abs(rk[j+1]['ground']-rk[j]['ground'])<1e-10
    agg=[bundle(p,t,N) for p in (1,2,3,4,6) for t in (.2,.7) for N in (1,4,16,64,256)]
    duals=[dual(p,t) for p in (1,2,4) for t in (.1,.2,.5,1.)]
    assert next(d['F_pi'] for d in duals if d['p']==4 and d['t']==.2)<-.55
    # exact OU/RK noncompact Gaussian control, fixed classical variance
    gaussian=[]
    for L in (8,16,32,64,128,256,512,1024):
        lam=4*np.sin(np.pi/L)**2;t=.7
        gaussian.append(dict(L=L,lambda_=lam,variance=1/(2*t),rk_pole=2*t*lam,maxwell_pole=np.sqrt(lam),ratio=2*t*np.sqrt(lam)))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(rk=rk,aggregation=agg,dual=duals,gaussian=gaussian,mobility=[mobility(4,3,p,t) for p in (1,2,4) for t in (.2,.7)]),indent=2)+'\n')
    print('PASS',len(rk),len(agg),len(duals),len(gaussian));print(rk[0]);print(rk[1]);print(agg[-1]);print(gaussian[-1])
