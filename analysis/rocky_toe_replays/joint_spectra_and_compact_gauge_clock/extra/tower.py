"""Exact census via sparse cyclotomic normal form; real band cross-check."""
from itertools import product
from collections import Counter
import numpy as np

def normal(term, n):
    counts=Counter()
    h=n//17
    for exp, coeff in term:
        j=exp%n
        if j>=16*h:
            for k in range(16): counts[(j%h)+k*h]-=coeff
        else:
            counts[j]+=coeff
    return tuple(sorted((j,x%3) for j,x in counts.items() if x%3))

def lap(a):
    return [(0,2),(a,-1),(-a,-1)]

def neg(form):
    return tuple((j,3-x) for j,x in form)

def run():
    assert pow(3,8,17)==16 and pow(3,16,289)==171
    for n in (17,289):
        lap_terms=[lap(a) for a in range(n)]
        yz=Counter(normal(lap_terms[b]+lap_terms[c],n) for b,c in product(range(n),repeat=2))
        for s in (0,1,5): # s=0 is a sentinel for the standard L, not the family member D=1.
            x=[normal(lap_terms[a]+(lap(pow(3,s)*a) if s else []),n) for a in range(n)]
            count=sum(yz[neg(p)] for p in x)
            print(f'n={n} s={s} zero count (including origin)={count}')
            assert count==(4*n-3 if not s else 1)
            if s:
                # m=1+lambda_1^(3^s-1) is zero iff lambda+lambda^(3^s)=0 for lambda!=0.
                assert all(x[a] for a in range(1,n))
    # Out-of-tower exact failure: z=(-1,-1,1) modulo 3.
    lam=np.array([1,1,0])
    assert (sum(lam)+lam[0]**3)%3==0
    d=np.array([1,1,0]); M=np.diag([2,1,1]); w=M@d
    bad=(-np.outer(w,w))%3
    assert bad.any() and np.all((bad@d)%3==0)
    rng=np.random.default_rng(20261205); maxerr=0; max_tick_err=0; dt=1/(4*(1+4**3))
    for p in rng.uniform(-np.pi,np.pi,(1024,3)):
        z=np.exp(1j*p); d=z-1; lam=abs(d)**2
        L=sum(lam)+lam[0]**3; m=1+lam[0]**2
        M=np.diag([m,1.,1.]); w=M@d; K=L*M-np.outer(w,w.conj())
        golden=np.sort([0,L,m*sum(lam)])
        C=np.array([[-d[1],d[0],0],[-d[2],0,d[0]],[0,-d[2],d[1]]])
        assert np.allclose(C.conj().T@np.diag([m,m,1.])@C,K,atol=1e-11)
        N=np.diag([1.,m,m]); W=np.diag(np.sqrt(np.diag(N)))
        assert np.allclose(N@K,m*(L*np.eye(3)-np.outer(d,w.conj())),atol=1e-11)
        assert np.allclose(np.linalg.eigvalsh(W@K@W),[0,m*L,m*L],atol=1e-11)
        P=np.linalg.svd(d.conj()[None,:])[2].conj().T[:,1:]
        Kp=P.conj().T@K@P; Np=P.conj().T@N@P; I=np.eye(2)
        U=np.block([[I-dt**2*Np@Kp,dt*Np],[-dt*Kp,I]])
        ev=np.linalg.eigvals(U)
        max_tick_err=max(max_tick_err,np.max(np.abs(np.abs(ev)-1)),np.max(np.abs(ev.real-(1-dt**2*m*L/2))))
        maxerr=max(maxerr,np.max(np.abs(np.linalg.eigvalsh(K)-golden)),np.linalg.norm(K@d))
    print(f'max real Ward/eigenvalue absolute residual = {maxerr:.3g}')
    print(f'max stable tick eigenvalue residual = {max_tick_err:.3g}')
    assert maxerr<1e-10 and max_tick_err<1e-11
if __name__=='__main__':
    run()
