"""Illustrative finite scalar threshold on the five-mediator pencil. Masses in a common unit."""
import numpy as np,json
from scipy.special import xlogy
def calc(alpha,c,g,ms,mu):
    D=np.diag([1.,1,1,-1,-1]);W=np.array([[1,0],[0,1],[0,0],[1,0],[0,1]])
    Y=-1j*D@W@np.array([[0,1],[-1,0]])@W.T@D/c**2
    M=D/c+alpha*Y
    assert np.allclose(Y@D@Y,0)
    # MS-bar finite B0 at zero momentum, one neutral scalar with vertex gY
    w,V=np.linalg.eigh(M);a=w*w;b=ms**2
    F=-np.log(a/mu**2);ix=abs(a-b)>1e-9*b
    F[ix]=1-(xlogy(a[ix],a[ix]/mu**2)-xlogy(b,b/mu**2))/(a[ix]-b)
    delta=g*g/(16*np.pi**2)*Y@((V*(w*F))@V.conj().T)@Y
    da=(np.vdot(Y,delta)/np.vdot(Y,Y)).real
    assert np.allclose(delta,da*Y,atol=1e-10)
    assert np.allclose(np.linalg.inv(M+delta),c*D-c*c*(alpha+da)*D@Y@D)
    # Allowed under any constant left/right unitaries preserving both D and Y.
    danger=D@Y.conj().T@D
    assert np.linalg.norm(Y@D@danger+danger@D@Y)>0
    bad=Y+1e-3*danger
    err=np.linalg.inv(D/c+alpha*bad)[:3,:3]-np.linalg.inv(M)[:3,:3]
    return dict(c=c,g=g,scalar=ms,scale=mu,delta_alpha=da,fraction=da/alpha,
        wrong_block_relative=np.linalg.norm(err)/np.linalg.norm(np.linalg.inv(M)[:3,:3]))
def run():
    a=json.load(open('affine_partner.json'))[0]['alpha']
    return [calc(a,c,g,ms,mu) for c in [1,3] for g in [.3,1] for ms in [.3,1,3] for mu in [.5,1,2]]
if __name__=='__main__':print(json.dumps(run(),indent=2))
