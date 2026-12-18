"""Extrinsic Gauss test for the top-five spectral immersion."""
from toe_20261218_schlafli_transport import H,Q,R,P,j
import numpy as np,json
from pathlib import Path
M=7776*P//24-Q
L=(2*M+3*R)@H@Q/(7776**2*72)
U,s,_=np.linalg.svd(L.reshape(27,-1),full_matrices=False)
def test(A,V):
    w,B=np.linalg.eigh(A)
    T=B[:,-5:]
    N=B[:,:-5]
    gap=w[-5:]-w[:-5,None]
    assert gap.min()>.1
    X=(N.T@V@T)/gap
    G=N.T@V@N
    D=T.T@V@T
    Y=(G[:,None]@X[None,:]-X[None,:]@D[:,None])/gap
    Y+=Y.swapaxes(0,1).copy()
    W=X.reshape(4,-1)
    g=2*W@W.T
    inv=np.linalg.inv(g)
    # Orthogonal normal projection of the second derivative in Sym(40).
    Z=Y.reshape(16,-1)
    off=Z-2*(Z@W.T)@inv@W
    top=-X[:,None].transpose(0,1,3,2)@X[None,:]
    bot=X[:,None]@X[None,:].transpose(0,1,3,2)
    II=np.hstack([np.sqrt(2)*off]+[(q+q.swapaxes(0,1)).reshape(16,-1) for q in (top,bot)])
    b=(II@II.T).reshape(4,4,4,4)
    ric=np.einsum('ij,ijkl->kl',inv,b)-np.einsum('ij,ikjl->kl',inv,b)
    eig=np.linalg.eigvals(inv@ric).real
    def projector(x):
        a=np.linalg.eigh(x)[1][:,-5:]
        return a@a.T
    eps=.0001
    diff=(projector(A+eps*V[0])+projector(A-eps*V[0])-2*T@T.T)/eps**2
    assert np.linalg.norm(N.T@diff@T-Y[0,0])<1e-5
    return dict(gap=gap.min(),ricci=sorted(eig),scalar=eig.sum(),spread=np.ptp(eig))
rows=[]
for inds in [range(1,5),range(10,14)]:
    plane=U[:,inds]@U[:,inds].T
    basis=[]
    for v in plane.T:
        q=v.copy()
        for r in basis:q-=r*(q@r)
        if np.linalg.norm(q)>1e-7:basis.append(q/np.linalg.norm(q))
    assert len(basis)==4
    V=np.einsum("ai,ijk->ajk",np.array(basis),H-P)/72
    # Small admixture of the full-rank barycenter keeps both signs feasible.
    A=.8*(H[0]+H[j])/144+.2*P/72
    for x in (0,.005,.02,.05):
        Z=A+x*V[0]
        assert np.linalg.eigvalsh(Z).min()>-1e-10
        row=test(Z,V)
        rows.append(dict(mode=float(s[inds[0]]),x=x,**row))
        print(x,row['scalar'],row['spread'])
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
