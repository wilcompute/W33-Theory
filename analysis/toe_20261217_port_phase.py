"""Can relative phases restore tetrahedral order with a shared exchange band?"""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
import os

def run():
    from scipy.optimize import linear_sum_assignment
    data=json.loads(Path(__file__).with_name("toe_20261217_dark_tetra.json").read_text())
    lines=data['lines']
    assignment=np.array(data['assignment'])
    incidence=(assignment>=0).astype(int)
    A=incidence@incidence.T-4*np.eye(40)
    e,U=np.linalg.eigh(A)
    U=U[:,np.isclose(e,2)]
    assert U.shape==(40,24)
    # Four projected clique indicators at a point or four sites on a clique.
    P=[]
    for v in range(80):
        R=incidence[:,incidence[v]>0] if v<40 else np.eye(40)[:,lines[v-40]]
        Y=U.T@R
        w,V=np.linalg.eigh(Y.T@Y)
        assert w.min()>1e-8
        P.append(Y@(V/np.sqrt(w))@V.T)
    P=np.array(P)
    assert np.allclose(P.transpose(0,2,1)@P,np.eye(4))
    assert np.allclose(np.einsum('vij,vkj->ik',P,P),np.eye(24)*320/24)
    edges=np.argwhere(incidence)
    ids=[[n for n,(i,j) in enumerate(edges) if i==v or j+40==v] for v in range(80)]
    t=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    vec=t[assignment[incidence>0]]
    def angles(q):return np.stack([np.arccos(q[:,2]),np.arctan2(q[:,1],q[:,0])]).flatten()
    def frame(y):
        a,b=y.reshape(2,-1)
        z=np.exp(1j*b)
        return np.stack([np.cos(a/2)**2,np.sin(a)*z/np.sqrt(2),np.sin(a/2)**2*z**2],axis=1)
    y=angles(vec)
    rng=np.random.default_rng(32)
    from scipy.optimize import minimize
    def calc(x,t):
        a,b=x.reshape(2,-1)
        z=np.exp(1j*b)
        ph=np.exp(1j*t[:,None])
        S=frame(x)*ph
        W=P@S[ids]
        G=np.einsum('via,vja->ij',W,W.conj())
        g,U=np.linalg.eigh(G)
        M=(U/np.sqrt(1+g))@U.conj().T
        J=np.zeros_like(S)
        np.add.at(J,np.array(ids),-P.transpose(0,2,1)@M@W)
        da=ph*np.stack([-np.sin(a)/2,np.cos(a)*z/np.sqrt(2),np.sin(a)*z**2/2],axis=1)
        db=S*np.array([0,1j,2j])
        grad=lambda v:(J.conj()*v).sum(axis=1).real
        return float(24*np.sqrt(1+320/24)-np.sqrt(1+g).sum()),grad(1j*S),np.r_[grad(da),grad(db)]
    rows=[]
    for k in range(8):
        initial=rng.uniform(-np.pi,np.pi,160)
        sol=minimize(lambda t:calc(y,t)[:2],initial,jac=True,method='L-BFGS-B',options=dict(ftol=1e-14,maxiter=700))
        val,g,h=calc(y,sol.x)
        def full(v):
            r,a,b=calc(v[:320],v[320:])
            return r,np.r_[b,a]
        alt=minimize(full,np.r_[y,sol.x],jac=True,method='L-BFGS-B',options=dict(ftol=1e-14,maxiter=1200))
        print(k,val,np.linalg.norm(h),alt.fun,flush=True)
        rows.append(dict(value=val,phase_grad=np.linalg.norm(g),shape_grad=np.linalg.norm(h),
                         relaxed=alt.fun,phase=sol.x.tolist(),free=alt.x.tolist()))
    return rows
if __name__=='__main__':

    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
