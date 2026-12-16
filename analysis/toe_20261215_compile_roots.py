"""Compile an even product of roots from distinct E8 frames into real
single-edge rotations. Optimize in the projected model. Verify the stored
schedule independently by multiplying explicit 24x24 rotations.
"""
from pathlib import Path
import numpy as np
import ctypes,tempfile,subprocess,sys,json
from scipy.optimize import minimize
from toe_20261215_minimal_control import graph_model
from toe_20261215_two_e8 import lift
from toe_20261215_spectral_w33 import read,iso,edges
from toe_20261215_fermat_weights import construction
P=Path(__file__).parent
def model():
    E,A,U,ids=graph_model()
    d=read('spectral_channel_bridge')
    left=np.linalg.qr(np.array(d['left_kernel_frame'],float).T)[0]
    right=np.linalg.qr(np.array(d['right_kernel_frame'],float))[0]
    W=np.zeros((80,24))
    W[:40,:12]=left
    W[40:,12:]=right
    assert np.linalg.norm(A@W)<1e-12
    graph_full=abs(A[:40,40:]).copy()
    for a,b in E:graph_full[a,b-40]=1
    P24=24*np.eye(40,dtype=int)-4*graph_full.T@graph_full+np.ones((40,40),int)
    _,_,D,_,R=construction()
    cert=read('two_e8')
    comp=[]
    for ch,n in zip(cert['surviving_charts'],cert['reflection_tests'][0]['initial_pair']):
        f=iso(edges(),E,ch['line']);x,y,_=lift(f,f.index(ch['point']),P24,D,R)
        r=(x[n]+np.sqrt(2)*y[n])/72
        assert np.linalg.norm(right@right.T@r-r)<1e-12
        comp.append(r)
    assert abs(abs(comp[0]@comp[1])-1/3)<1e-12
    target=np.eye(24)
    for r in comp:
        v=right.T@r
        target[12:,12:]=(np.eye(12)-np.outer(v,v))@target[12:,12:]
    assert np.linalg.norm(target.T@target-np.eye(24))<1e-12
    l,r=[np.array([W[E[e][j]] for e in ids]) for j in (0,1)]
    gl=np.linalg.norm(l,axis=1);gr=np.linalg.norm(r,axis=1)
    return W,target,l/gl[:,None],r/gr[:,None],gl*gr,ids,comp

def replay(order,angles,l,r):
    Y=np.eye(24)
    for i,t in zip(order,angles):
        a,b=l[i],r[i]
        U=np.eye(24)+(np.cos(t)-1)*(np.outer(a,a)+np.outer(b,b))+np.sin(t)*(np.outer(a,b)-np.outer(b,a))
        Y=U@Y
    return Y

def solve(l,r,target,order,seed):
    n=24;m=len(order)
    with tempfile.TemporaryDirectory() as tmp:
        file=Path(tmp)/'cost.so'
        subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(P/'toe_20261215_compile_roots.cpp'),'-o',str(file)],check=True)
        lib=ctypes.CDLL(str(file));fn=lib.loss
        fn.restype=ctypes.c_double
        fn.argtypes=[ctypes.c_int,ctypes.c_int]+[np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')]*7
        u=np.ascontiguousarray(l[order]);v=np.ascontiguousarray(r[order])
        state=np.empty((m+1,n,n));adj=np.empty((n,n))
        def fun(x):
            g=np.empty(m)
            f=fn(n,m,u,v,np.ascontiguousarray(x),target,g,state,adj)
            return f,g
        rng=np.random.default_rng(seed)
        x=rng.normal(size=m)*0.55
        t=rng.normal(size=m)
        f,g=fun(x)
        assert np.linalg.norm(state[-1]-replay(order,x,l,r))<1e-11
        assert abs((fun(x+t*1e-6)[0]-fun(x-t*1e-6)[0])/2e-6-t@g)<1e-6
        record=[]
        def callback(x):
            if not record or len(record)%200==0:print(len(record),fun(x)[0],flush=True)
            record.append(1)
        ans=minimize(fun,x,jac=True,method='L-BFGS-B',callback=callback,
                     options=dict(maxiter=4500,maxcor=24,ftol=1e-24,gtol=1e-12))
        return (ans.x+np.pi)%(2*np.pi)-np.pi,ans.nit
def main():
    W,target,l,r,g,ids,comp=model()
    seed=65131;cycles=40
    rng=np.random.default_rng(seed)
    order=np.hstack([rng.permutation(12) for _ in range(cycles)])
    path=P/'toe_20261215_compile_roots_results.json'
    if '--optimize' in sys.argv:
        angles,n=solve(l,r,target,order,seed+1)
    else:
        prev=json.loads(path.read_text())
        angles=np.array(prev['angles'])
        order=np.array([ids.index(e) for e in prev['edge_ids']])
        n=prev['optimization_iterations']
    Y=replay(order,angles,l,r)
    err=np.linalg.norm(Y-target,2)
    result=dict(target='First reflect in the first root, then in the second. Identity on the left band.',
                right_roots=[v.tolist() for v in comp],root_inner_product=float(comp[0]@comp[1]),
                angle_cosine='-17/18',edge_ids=[ids[i] for i in order],angles=angles.tolist(),
                pulse_count=len(order),maximum_abs_angle=float(max(abs(angles))),
                sum_abs_area=float(np.sum(abs(angles)/g[order])),optimization_iterations=n,
                projected_spectral_norm_error=float(err),projected_frobenius_error=float(np.linalg.norm(Y-target)),
                scope='Floating point compilation in the projected subspace with real signed link rotations. The full graph requires a finite-duration replay.')
    print('projected',n,err,'max angle',max(abs(angles)),flush=True)
    if '--optimize' in sys.argv:path.write_text(json.dumps(result,indent=2)+'\n')
    assert err<1e-6
if __name__=='__main__':main()
