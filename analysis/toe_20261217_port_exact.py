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
    # Equal-off-diagonal phase convention via the left null vector
    S=frame(y)
    R=S[ids[0]]
    _,_,vh=np.linalg.svd(R.conj().T)
    u=vh[-1].conj()*2
    assert np.allclose(abs(u),1)
    g=R*u.conj()[:,None]
    assert np.allclose(g@g.conj().T,(4*np.eye(4)-1)/3)
    LUT=np.zeros((4,3),complex)
    LUT[assignment[incidence>0][ids[0]]]=g
    def measure(Z):
        L=Z[assignment[incidence>0]][ids]
        W=P@L
        M=np.einsum('vij,vkj->ik',W,W.conj())
        local=L.conj().transpose(0,2,1)@L
        assert np.allclose(M,np.eye(24)*320/24)
        return dict(shared_residual=float(np.linalg.norm(M-np.eye(24)*320/24)),
                    local_deficit=float(240*np.sqrt(1+4/3)-np.sqrt(1+np.linalg.eigvalsh(local)).sum()))
    result=dict(tetra=measure(LUT),parallel=measure(np.tile([1.,0,0],(4,1))),LUT=LUT.tolist())
    print(result['tetra'],result['parallel'])
    return result
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2,default=lambda z:[z.real,z.imag])+'\n')
