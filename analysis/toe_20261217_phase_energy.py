"""Continuous one-particle exchange flux. Minimize fourth spectral moment."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import numpy as np
import json
from scipy.optimize import minimize

def run():
    def read(name):return json.loads(Path(__file__).with_name('toe_20261217_'+name+'.json').read_text())
    code=read('holocycle')['stats']['phase_gate']
    masks=list(code['triads'].values())
    def phase(v):return sum((u&v)==u for u in code['monomials'])%2
    A=np.array([[phase(x^y) for x in masks] for y in masks])
    i,j=np.where(np.repeat(A,3,axis=1))
    X=np.zeros((40,120),complex)
    def objective(t):
        X[i,j]=np.exp(1j*t)
        R=X@X.conj().T-36*np.eye(40)
        return float(np.vdot(R,R).real),4*((R@X)[i,j]*X[i,j].conj()).imag
    zero=objective(np.zeros(len(i)))[0]
    rng=np.random.default_rng(445)
    rows=[]
    for seed in range(12):
        sol=minimize(objective,rng.uniform(-np.pi,np.pi,len(i)),jac=True,method='L-BFGS-B',
                    options=dict(maxiter=1600,ftol=1e-14,gtol=1e-8))
        value,g=objective(sol.x)
        rows.append([value,np.linalg.norm(g),sol.nit])
        print(seed,rows[-1],flush=True)
        if seed==0 or value<best:
            best=value
            angles=sol.x
    value,g=objective(angles)
    # Gram variation differential and cycle rank
    p,q=np.triu_indices(40,1)
    J=np.zeros((40,40,len(i)),complex)
    J[i,:,np.arange(len(i))]=1j*X[i,j,None]*X[:,j].T.conj()
    J=J+J.conj().transpose(1,0,2)
    M=J[p,q]
    s=np.linalg.svd(np.vstack([M.real,M.imag]),compute_uv=False)
    # Residual breaks row phase invariance of the Gram matrix itself.
    # The objective Hessian includes its second-derivative term.
    Hess=4*M.real.T@M.real+4*M.imag.T@M.imag
    R=X@X.conj().T-36*np.eye(40)
    for col in range(120):
        ix=np.flatnonzero(j==col)
        a=i[ix]
        v=X[a,col]
        Y=(R[np.ix_(a,a)].conj()*np.outer(v,v.conj())).real
        Hess[np.ix_(ix,ix)]+=4*(Y-np.diag(Y.sum(1)))
    D=np.eye(160)[i]-np.eye(160)[40+j]
    assert np.linalg.norm(Hess@D)<1e-7
    w=np.linalg.eigvalsh(Hess)
    assert min(w)>-1e-4
    rank=int(sum(w>1e-6))
    print('rank',rank,'remaining',1281-rank)
    return dict(initial=zero,results=rows,best=best,angles=angles.tolist(),rank=rank,
                gram_rank=int(sum(s>1e-6)),cycle_null=1281-rank,hessian=w.tolist(),small_singular=s[1260:1285].tolist(),
                bright=np.linalg.eigvalsh(X@X.conj().T).tolist())
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
