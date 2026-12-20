"""Pointwise Gauss geometry of the three-plane graph and linearized metric test."""
import itertools,numpy as np,json
from cubic_rigidity import rank,sparse
def gauss(B):
    return np.array([[x.T@y-y.T@x for y in B] for x in B])
def jet(B):
    # graph columns (I,X), X(0)=0, d_i X=B_i. Curvature from projector.
    P=np.diag([1]*3+[0]*6)
    d=np.zeros((3,9,9),int);d[:,3:,:3]=B;d[:,:3,3:]=B.transpose(0,2,1)
    R=P@(d[:,None]@d[None,:]-d[None,:]@d[:,None])@P
    assert np.array_equal(gauss(B),R[:,:,:3,:3])
    return gauss(B)
def test():
    e=np.eye(3,dtype=int)
    v=np.vstack([e,e[0]+e[1],e[0]+e[2],e[1]+e[2]])
    H=v[:,:,None]*v[:,None,:]
    B=H.transpose(1,0,2)
    assert not jet(B).any()
    assert rank(map(sparse,H))==6
    assert not (B-B.transpose(2,1,0)).any()
    # Levi-Civita torsion is zero for the induced metric frame. Test normal curl separately.
    D=np.zeros_like(B);D[0,0,1]=1
    assert not jet(D).any() and (D-D.transpose(2,1,0)).any()
    sphere=np.zeros_like(B);sphere[:,0]=e
    R=jet(sphere)
    assert np.einsum('ijij',R)==6
    variations=[np.eye(6,dtype=int)[:,k,None,None]*a for k in range(6) for a in H]
    jac=[jet(B+X)-jet(B)-jet(X) for X in (x.transpose(1,0,2) for x in variations)]
    assert rank(map(sparse,jac))==6
    # linearized ADM at flat metric. Zero shift/lapse perturbations in the spatial evolution operator.
    # 2Gij for h00=h0i=0, spatial Fourier momentum k, frequency w.
    def einstein(h,k,w):
        d=k@k-w*w
        return d*h-np.outer(k,h@k)-np.outer(h@k,k)+np.outer(k,k)*h.trace()+e*(k@h@k-d*h.trace())
    out=[]
    for k,w in [(np.array([0,0,1]),1),(np.array([1,2,2]),3),(np.array([2,3,6]),7),(np.array([1,2,2]),2),(np.array([0,0,1]),0)]:
        F=[einstein(h,k,w) for h in H]
        TT=[np.r_[f.ravel(),h@k,h.trace()] for f,h in zip(F,H)]
        out.append(dict(k=k.tolist(),omega=w,evolution_null=6-rank(map(sparse,F)),tt_null=6-rank(map(sparse,TT))))
    return dict(flat_normal_rank=6,curvature_jacobian_rank=6,sphere_scalar=6,
        plane_coordinates=18,integrable_spatial_jet=36,modes=out)
if __name__=='__main__':print(json.dumps(test(),indent=2))
