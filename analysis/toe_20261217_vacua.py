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
    def evaluate(theta,c=1.,beta=1.,details=False):
        e=-np.exp(1j*(R@theta).reshape(-1,6,6))
        x,v=np.linalg.eigh(e+6*np.eye(6))
        x=np.maximum(0.,x)
        log=np.log(np.maximum(x,1e-25))
        # Shifted partition: 3654 states, remove 432 magnetic eigenvalues.
        p=np.exp(-beta*x)
        Z=2931+290*np.exp(-6*beta)+np.exp(-60*beta)+p.sum()
        w=(x*x*log).sum()-72*180*np.log(6)
        if details:return dict(cw=w,partition=Z,roots=int((x<1e-8).sum()),min=float(x.min()),max=float(x.max()))
        f=-np.log(Z)/beta+c*w
        m=p/Z+c*x*(1+2*log)
        K=(v*m[:,None,:])@v.conj().transpose(0,2,1)
        grad=(-K.conj()*e).imag.flatten()
        # Re(conj(K) i e) = -Im(conj(K)e)
        return f,R.T@grad
    phase=np.array(read('toe_20261217_standard_flats.json')['phase_lifts_times_30'][0])/30
    zero=np.zeros(45)
    raw=read('toe_20261216_cubic_memory.json')
    anti=np.array([np.pi if v<0 else 0. for t,v in zip(raw['blocks'],raw['signs']) if 27 in t])
    third=phase@np.array([0.,2*np.pi/3,-2*np.pi/3])
    rng=np.random.default_rng(99)
    test=rng.normal(size=45)
    y=rng.normal(size=45)
    for c in [1.,0.]:
        fd=(evaluate(test+1e-5*y,c)[0]-evaluate(test-1e-5*y,c)[0])/2e-5
        assert abs(fd-y@evaluate(test,c)[1])<1e-5
    out={k:evaluate(x,details=True) for k,x in [('reference',zero),('opposite',anti),('ternary',third)]}
    print(out,flush=True)
    assert out['opposite']['roots']==0 and out['ternary']['roots']==8
    assert np.isclose(out['opposite']['min'],4) and np.isclose(out['opposite']['max'],10)
    assert np.isclose(out['reference']['partition'],3003+650*np.exp(-6)+np.exp(-60))
    results=[]
    beta=.1
    cross=(evaluate(anti,0,beta)[0]-evaluate(zero,0,beta)[0])/out['opposite']['cw']
    offset=evaluate(zero,0,beta)[0]
    for ratio in (.9,1.,1.1):
        c=-cross*ratio
        def obj(x):
            f,g=evaluate(U@x,c,beta)
            return (f-offset)*1e6,(U.T@g)*1e6
        def inspect(x):
            t=U@x
            vals=np.linalg.eigvalsh((-np.exp(1j*(R@t).reshape(-1,6,6)))+6*np.eye(6))[:,0]
            h=1e-4
            H=np.array([(obj(x+h*j)[1]-obj(x-h*j)[1])/(2*h) for j in np.eye(24)])
            gradient=float(np.linalg.norm(obj(x)[1]))
            return dict(delta=obj(x)[0]/1e6,gradient=gradient/1e6,min_curvature=np.linalg.eigvalsh(H).min()/1e6,
                        light_roots=int((vals<1e-7).sum()),mass_floor=float(min(vals)),theta=t.tolist())
        def fit(M,starts):
            def fun(u):
                f,g=obj(M@u)
                return f,M.T@g
            res=min((minimize(fun,x,jac=True,method='L-BFGS-B',
                options=dict(maxiter=500,ftol=1e-14,gtol=1e-8)) for x in starts),key=lambda v:v.fun)
            return inspect(M@res.x)
        free=fit(np.eye(24),[U.T@rng.uniform(-np.pi,np.pi,45) for _ in range(8)]+[U.T@third,U.T@anti, U.T@zero])
        sm=fit(U.T@phase,[np.zeros(3)]+[rng.uniform(-np.pi,np.pi,3) for _ in range(10)])
        print(ratio,[{k:v for k,v in m.items() if k!='theta'} for m in [free,sm]],flush=True)
        results.append(dict(ratio=ratio,free=free,sm=sm))
    return results
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
