"""Optimize the same four-root gate against a common gain error.
Calibrate the sensitivity with the 80-mode dynamics restricted to the
exact active space. Validate with direct, unprojected 80-mode dynamics.
"""
import json,ctypes,sys,tempfile,subprocess
from pathlib import Path
from scipy.optimize import minimize
import numpy as np
from toe_20261215_double_rotation import (target_pair,graph_model,active,phase,calibration,verify,read,replay)
P=Path(__file__).parent
T=384;segments=256

def fit(W,target,g,ids):
    E,A,_,_=graph_model()
    L,s,Rt=np.linalg.svd(A[:40,40:].astype(float))
    blocks=[active(L,s,Rt.T,E[e][0],E[e][1]-40) for e in ids]
    x=3*np.cos((np.arange(15)+.5)*np.pi/15)
    order=np.repeat(np.arange(12),len(x))
    data=W,target,g,ids,order,np.tile(x,12)
    info,fn=calibration(data,T,segments)
    slopes=[]
    for i,z in zip(order,info['calibrated_inputs']):
        h=fn(z,i)
        def alpha(e):return phase(*blocks[i],h*(1+e),T)
        slopes.append((alpha(1e-5)-alpha(-1e-5))/2e-5)
    y=np.array(slopes).reshape(12,-1)
    C=np.polynomial.polynomial.polyfit(x,y.T,8).T
    err=np.max(np.abs(np.polynomial.polynomial.polyval(x,C.T)-y))
    print('phase slope fit residual',err,flush=True)
    return C,float(err)

def optimize(u,v,target,order,C):
    with tempfile.TemporaryDirectory() as t:
        dest=Path(t)/'robust.so'
        subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(P/'toe_20261215_robust.cpp'),'-o',str(dest)],check=True)
        lib=ctypes.CDLL(str(dest))
        fn=lib.robust
        fn.restype=ctypes.c_double
        fn.argtypes=[ctypes.c_int,ctypes.c_double]+[np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')]*8
        a=np.ascontiguousarray(u[order]);b=np.ascontiguousarray(v[order]);coef=C[order].T
        state=np.zeros((len(order)+1,2,24,24))
        def fun(x):
            z=np.polynomial.polynomial.polyval(x,coef,tensor=False)
            dz=np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(coef),tensor=False)
            grad=np.empty_like(x)
            f=fn(len(order),0.015,a,b,x,z,dz,target,grad,state)
            return f,grad
        rng=np.random.default_rng(483)
        x=rng.normal(size=len(order))*.50
        d=rng.normal(size=len(x))
        f,g=fun(x)
        assert np.linalg.norm(state[-1,0]-replay(order,x,u,v))<1e-11
        z=np.polynomial.polynomial.polyval(x,coef,tensor=False)
        test=(replay(order,x+1e-6*z,u,v)-replay(order,x-1e-6*z,u,v))/2e-6
        assert np.linalg.norm(test-state[-1,1])<1e-6
        assert abs((fun(x+1e-6*d)[0]-fun(x-1e-6*d)[0])/2e-6-d@g)<1e-6
        step=[]
        def show(q):
            if len(step)%200==0:print(len(step),fun(q)[0],np.max(abs(q)),flush=True)
            step.append(1)
        r=minimize(fun,x,method='L-BFGS-B',jac=True,bounds=[(-2.95,2.95)]*len(order),
                   callback=show,options=dict(maxiter=5000,ftol=1e-24,gtol=1e-12,maxcor=30))
        fun(r.x)
        return r.x,r.nit,float(np.linalg.norm(state[-1,1],2))

def main():
    W,target,l,r,g,ids,_=target_pair()
    path=P/'toe_20261215_robust_results.json'
    if '--optimize' in sys.argv:
        C,residual=fit(W,target,g,ids)
        rng=np.random.default_rng(14817)
        order=np.hstack([rng.permutation(12) for j in range(72)])
        angles,n,d=optimize(l,r,target,order,C)
        data=dict(edge_ids=[ids[i] for i in order],angles=angles.tolist(),iterations=n,
                  phase_sensitivity_fit=C.tolist(),fit_residual=residual,tangent_operator_norm=d)
    else:
        data=json.loads(path.read_text())
        order=np.array([ids.index(i) for i in data['edge_ids']])
        angles=np.array(data['angles'])
    assert len(angles)==len(order)==864
    err=float(np.linalg.norm(replay(order,angles,l,r)-target,2))
    data['projected_error']=err
    print('optimized',err,data['tangent_operator_norm'],max(abs(angles)),flush=True)
    assert err<1e-7
    if '--optimize' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
    if '--simulate' in sys.argv:
        desc=W,target,g,ids,order,angles
        c,fn=calibration(desc,T,segments)
        c['replays']=[verify(desc,c,fn,s) for s in (1.,1.001,.999)]
        control=read('double_replay')['replays']
        c['improvement_at_offset']=[q['full_state_error']/t['full_state_error'] for q,t in zip(control[1:],c['replays'][1:])]
        c['scope']='Same target and per-pulse time as the 480-link word. 864 pulses. Gain derivative fitted in the active space and verified for both gain offsets on the full graph. No loss or timing noise.'
        (P/'toe_20261215_robust_replay_results.json').write_text(json.dumps(c,indent=2)+'\n')
if __name__=='__main__':main()
