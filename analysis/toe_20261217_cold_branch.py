"""One-loop comparison on the fixed-support tensor slice. Reduced dimensionless units."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from collections import defaultdict
from itertools import combinations
import numpy as np
import json
from pathlib import Path
from scipy.optimize import minimize

def read(name):return json.loads(Path(__file__).with_name(name).read_text())
def run():
    d=read('toe_20261217_cubic_oscillator.json')
    T=d['lines']
    A=np.array([[int(i in t) for i in range(27)] for t in T])
    U=np.linalg.svd(A,full_matrices=True)[0][:,21:]
    assert np.allclose(U.T@A,0)
    site=defaultdict(list)
    for a,t in enumerate(T):
        for i in t:
            for j in range(27):
                if i!=j:site[tuple(sorted([v for v in t if i!=v]+[j]))].append((27*i+j,a))
    edge={(x,y):(a,b) for v in site.values() for x,a in v for y,b in v if x!=y}
    groups=sorted({tuple(sorted({i}|{y for x,y in edge if x==i})) for i,j in edge})
    assert len(groups)==72
    mask=np.zeros((72,6,6,45),dtype=np.int8)
    for k,h in enumerate(groups):
        for i,j in combinations(range(6),2):
            a,b=edge[h[i],h[j]]
            mask[k,i,j,b]=1
            mask[k,i,j,a]=-1
            mask[k,j,i]=-mask[k,i,j]
    # A diagonal gauge within each block makes the reference edges -1.
    R=mask.reshape(-1,45).astype(float)
    phase=np.array(read('toe_20261217_standard_flats.json')['phase_lifts_times_30'][0])/30
    def spec(t):
        e=-np.exp(1j*(R@t).reshape(-1,6,6))
        x,v=np.linalg.eigh(e+6*np.eye(6))
        return np.maximum(0.,x),v,e
    from scipy.optimize import brentq,minimize_scalar
    from scipy.special import roots_legendre
    raw=read('toe_20261216_cubic_memory.json')
    anti=np.pi*np.array([s<0 for t,s in zip(raw['blocks'],raw['signs']) if 27 in t])
    B=R@U
    def trace(x,order):
        x=x.astype(np.longdouble)
        def f(y):
            l=np.log(np.maximum(y,1e-30))
            return (y*y*l,y*(1+2*l),3+2*l)[order]
        return np.array((f(x)-3*f(x+delta)+3*f(x+2*delta)-f(x+3*delta))/c-f(x+delta),float)
    def val(t):
        x,_,_=spec(t)
        return float(trace(x,0).sum()-base)
    def grad(t):
        x,v,e=spec(t)
        k=(v*trace(x,1)[:,None,:])@v.conj().transpose(0,2,1)
        return R.T@(-k.conj()*e).imag.flatten()
    def analytic(t):
        x,v,e=spec(t)
        F=trace(x,1)
        K=(v*F[:,None,:])@v.conj().transpose(0,2,1)
        H=B.T@((-K.conj()*e).real.reshape(-1,1)*B)
        for i in range(72):
            D=B[36*i:36*i+36].T.reshape(24,6,6)
            Y=(v[i].conj().T@(1j*e[i]*D)@v[i]).reshape(24,36)
            gaps=x[i,:,None]-x[i,None,:]
            G=trace((x[i,:,None]+x[i,None,:])/2,2)
            np.divide(F[i,:,None]-F[i,None,:],gaps,out=G,where=abs(gaps)>1e-7)
            if x[i,0]<1e-10:
                assert np.linalg.norm(Y[:,0])<1e-10
                G[0,0]=0
            H+=((Y*G.flatten())@Y.conj().T).real
        return (H+H.T)/2
    z=lambda a:phase@(np.pi+np.array([-a,0,a]))
    def test():
        a=brentq(lambda u:grad(z(u))@(phase[:,2]-phase[:,0]),.5,1.5)
        t=z(a)
        mat=analytic(t)
        vals=np.linalg.eigvalsh(mat)
        h=2e-5
        fd=np.array([U.T@(grad(t+h*j)-grad(t-h*j))/(2*h) for j in U.T])
        return dict(d=delta,c=c,a=a,gradient=np.linalg.norm(grad(t)),minimum=vals[0],
                    curvature=vals.tolist(),fd_error=np.linalg.norm(mat-fd,2),
                    energy=val(t),competitor=val(anti))
    results=[]
    for delta in [.003,.005,.007,.01]:
        for c in [.000025,.00005,.000075,.0001,.000125,.00015,.0002,.00025]:
            base=0.
            base=val(np.zeros(45))
            try:results.append(test())
            except ValueError:continue
    delta=.005
    c=.0001
    base=0.
    base=val(np.zeros(45))
    ref=test()
    print('ref',ref,flush=True)
    assert ref['minimum']>.8 and ref['fd_error']<.05 and ref['gradient']<1e-6
    t=z(ref['a'])
    Q=U@U.T
    # Shorten a representative of the endpoint by periodic coordinate shifts.
    y=Q@(anti-t)
    for _ in range(200):
        j=np.argmax(abs(y))
        if abs(y[j])<=np.pi*Q[j,j]:break
        y-=np.sign(y[j])*2*np.pi*Q[:,j]
    assert abs(val(t+y)-val(anti))<1e-6
    grid=np.linspace(0,1,101)
    profile=[val(t+s*y)-ref['energy'] for s in grid]
    # Four-ball trial with a constant core and a linear shell of width w.
    trials=[]
    for w in [.1,.25,.5,1.,2.,4.]:
        k=np.pi**2*(y@y)*((1+w)**4-1)/(4*w*w)
        for n in [48,96]:
            nodes,weights=roots_legendre(n)
            us=(nodes+1)/2
            p=2*np.pi**2*(profile[-1]/4+w/2*sum(a*(1+w*b)**3*(val(t+(1-b)*y)-ref['energy'])
                           for a,b in zip(weights,us)))
            trials.append(dict(width=w,n=n,K=k,P=p,scale_max=-k*k/(4*p) if p<0 else None))
    print('stable',[(v['d'],v['c']) for v in results if v['minimum']>0])
    return dict(reference=ref,scan=results,direction=y.tolist(),line=profile,trials=trials)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
