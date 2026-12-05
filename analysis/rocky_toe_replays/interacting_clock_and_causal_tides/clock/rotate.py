"""Gaussian check of cyclic-axis screw-clock identities; compact proof is algebraic."""
import numpy as np
def run(n=256, dt=1/260):
    rng=np.random.default_rng(20261205)
    axes=np.eye(3,dtype=int)[:,[1,2,0]] # direction parent e_i -> e_(i+1)
    R=np.kron(np.eye(2),axes)
    best=[0.]*3
    for p in rng.uniform(-np.pi,np.pi,(n,3)):
        def block(k,i):
            d=np.exp(1j*k)-1; lam=abs(d)**2
            m=1+lam[i]**2; L=lam.sum()+lam[i]**3
            M=np.eye(3); M[i,i]=m; N=m*np.linalg.inv(M)
            w=M@d; K=L*M-np.outer(w,w.conj()); I=np.eye(3)
            return np.block([[I-dt**2*N@K,dt*N],[-dt*K,I]])
        def U(k):
            out=[block(k,i) for i in range(3)]
            return out[2]@out[1]@out[0]
        # p is sent to Rp by rotation; R U(p) R^-1 equals U1(Rp) U(Rp) U1(Rp)^-1.
        rp=axes@p; u1=block(rp,0)
        draw=R@U(p)@R.T-u1@U(rp)@np.linalg.inv(u1)
        best[0]=max(best[0],np.max(abs(draw)))
        rp2=axes@rp
        S=lambda k: np.linalg.solve(block(axes@k,0),R)
        best[1]=max(best[1],np.max(abs(S(rp2)@S(rp)@S(p)-np.linalg.inv(U(p)))))
        # For propagation along a lattice axis, all three stages preserve exact
        # two-polarization degeneracy: at most one stage has a nonzero selected lambda.
        axis=p[0]*np.array([0.,1.,0.])
        s=U(axis)
        ix=[0,3]; iz=[2,5]
        best[2]=max(best[2],np.max(abs(s[np.ix_(ix,ix)]-s[np.ix_(iz,iz)])))
    print('cyclic conjugacy, screw cube, axial degeneracy:',*best)
    assert max(best)<1e-12
if __name__=='__main__':run()
