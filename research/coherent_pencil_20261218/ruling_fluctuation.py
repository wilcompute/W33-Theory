"""Pure chiral potential Hessian and Gaussian alignment of quaternionic angular frames."""
from ruling_distance import lifts
import numpy as np,json
def run():
    M,Y=lifts()
    eig=[]
    for j,T in enumerate(Y.reshape(-1,3,8,8)):
        v=np.eye(8)[j%8]
        z=(v+1j*T[0]@v)/np.sqrt(2)
        def force(w):
            t=T@w
            return (6*np.vdot(w,w).real-2)*w-4*((t@w.conj()).conj()@t)
        def cart(w):return np.r_[w.real,w.imag]
        def J(h):
            return np.array([cart(force(z+h*u)-force(z-h*u))/(2*h) for u in np.vstack([np.eye(8),1j*np.eye(8)])])
        assert np.linalg.norm(force(z))<1e-10
        H=(4*J(.5)-J(1))/3
        eig.append(np.linalg.eigvalsh(H))
    assert np.allclose(eig,eig[0])
    t=M.trace(axis1=1,axis2=2);e=t.argmax();d=np.linalg.det(M).round()
    h=(t*t+(M@M).trace(axis1=1,axis2=2))/2-1-t
    C=np.array([t*0+1,d,h/2,t/3,t*d/3])
    # all pairings of the two lifts averaged, then central projection
    G=np.einsum('uix,bvjx->buvij',Y[e],Y)/8
    s=np.linalg.svd(G,compute_uv=False)**2
    rows=[]
    for lam in [.01,.25,.5,.7,.9,.99,.9999]:
        w=(lam*s/(1-lam*s)).sum(-1).mean((1,2));w[e]=0
        vals=C@w
        rows.append(dict(lam=lam,values=vals.tolist(),winner=int(1+np.argmax(vals[1:]))))
    return dict(hessian=eig[0].round(8).tolist(),angles=rows,features=s.round(8).tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))