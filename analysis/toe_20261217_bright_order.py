"""Collective versus separate bright mediators in the exchange Hamiltonian."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize

def run():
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
    def evals(y):
        S=frame(y)[ids]
        W=P@S
        G=np.einsum('via,vja->ij',W,W.conj())
        return G,np.linalg.eigvalsh(S.conj().transpose(0,2,1)@S)
    def value(y):
        G,w=evals(y)
        g=np.linalg.eigvalsh(G)
        return dict(separate=float(240*np.sqrt(1+4/3)-np.sqrt(1+w).sum()),
                    collective=float(24*np.sqrt(1+320/24)-np.sqrt(1+g).sum()),spectrum=g.tolist())
    def cost(y):
        a,b=y.reshape(2,-1)
        z=np.exp(1j*b)
        S=frame(y)
        W=P@S[ids]
        G=np.einsum('via,vja->ij',W,W.conj())
        g,V=np.linalg.eigh(G)
        M=(V/np.sqrt(1+g))@V.conj().T
        J=np.zeros_like(S)
        np.add.at(J,np.array(ids),-P.transpose(0,2,1)@M@W)
        da=np.stack([-np.sin(a)/2,np.cos(a)*z/np.sqrt(2),np.sin(a)*z**2/2],axis=1)
        db=S*np.array([0,1j,2j])
        return float(24*np.sqrt(1+320/24)-np.sqrt(1+g).sum()),np.r_[np.sum(J.conj()*da,1).real,np.sum(J.conj()*db,1).real]
    y=angles(vec)
    assert abs(value(y)['separate'])<1e-9
    rng=np.random.default_rng(230)
    rows=[]
    for k in range(6):
        x=y if k==0 else rng.uniform(-np.pi,np.pi,320)
        ini=value(x)
        d=rng.normal(size=320)
        assert abs(cost(x)[1]@d-(cost(x+1e-5*d)[0]-cost(x-1e-5*d)[0])/2e-5)<1e-6
        opt=minimize(cost,x,method='L-BFGS-B',jac=True,options=dict(maxiter=1200,ftol=1e-14))
        final=value(opt.x)
        print(k,ini['collective'],final['collective'],final['separate'],flush=True)
        rows.append(dict(initial=ini,final=final,nit=opt.nit,gradient=float(np.linalg.norm(cost(x)[1])),angles=opt.x.tolist()))
    return rows
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
