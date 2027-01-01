"""From a projective exchange pair to the count cone. No spatial coordinates in the input."""
from pathlib import Path
import numpy as np,json
from itertools import product
rng=np.random.default_rng(31)
def exchange(p):
    x=np.arange(p)
    w=np.exp(2j*np.pi/p)
    # zero-character lines of Z and X Z^m with the symmetric central phase
    X=np.roll(np.eye(p),1,axis=0)
    Z=np.diag(w**x)
    inv2=(p+1)//2
    assert np.allclose(Z@X,w*X@Z)
    reps=[np.eye(p)[:,0]]
    for m in x:
        v=w**((m*x*x*inv2)%p)/np.sqrt(p)
        assert np.allclose(w**(m*inv2)*X@np.linalg.matrix_power(Z,m)@v,v)
        reps.append(v)
    V=np.array(reps).conj()/np.sqrt(2)
    P=V@V.conj().T
    I=np.eye(p+1)
    parity=np.eye(p)[(-x)%p]
    assert np.allclose(V.conj().T@V,(np.eye(p)+parity)/2)
    C=2*P-I
    assert np.allclose(C@C,I) and np.allclose(abs(C)**2,(1-I)/p)
    B=np.linalg.eigh(P)[1][:,-((p+1)//2):]
    obs=np.array([np.outer(b.conj(),b) for b in B])
    gram=(abs(P)**2).real
    assert np.linalg.matrix_rank(gram)==p+1
    # abstract determinant Hessian on observed symbols
    g=(np.outer(P.diagonal(),P.diagonal()).real-gram)/2
    return C,obs,g
def main():
    out={}
    for p in [3,5,7,11,13,17,19,23,29,31]:
        C,E,g=exchange(p)
        d=len(E[0])
        # Hidden Hermitian perturbation from the unmeasured space
        R=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        H=R+R.conj().T
        B=np.einsum('aij,bji->ab',E,E).real
        H-=np.einsum('a,aij->ij',np.linalg.solve(B,np.einsum('aij,ji->a',E,H).real),E)
        assert np.linalg.norm(np.einsum('aij,ji->a',E,H))<1e-9
        assert (np.linalg.norm(H)<1e-8)==(p==3)
        if p>3:
            H/=2*d*np.linalg.norm(H)
            assert min(np.linalg.eigvalsh(np.eye(d)/d-H))>0
            assert min(np.linalg.eigvalsh(np.eye(d)/d+H))>0
        out[p]=[d,len(E),d*d-len(E)]
    C,E,g=exchange(3)
    assert np.allclose(g,(np.ones((4,4))-np.eye(4))/12)
    # axes discovered as the three balanced partitions, up to sign
    X=np.array([x for x in product([1,-1],repeat=4) if sum(x)==0 and x[0]==1]).T
    T=np.column_stack([np.ones(4),X])
    assert np.allclose(T.T@g@T,np.diag([1,-1/3,-1/3,-1/3]))
    # Dual metric on counts is g inverse. Two distinct outputs per two steps.
    assert np.allclose(np.linalg.inv(g),4*np.ones((4,4))-12*np.eye(4))
    err=[]
    for k in rng.normal(size=(200,4)):
        e=np.linalg.det(np.einsum('a,aij->ij',k,E))
        err.append(float(abs(e-k@g@k)))
        assert np.allclose(e,k@g@k)
    # t ticks, no identical adjacent labels. Count all reachable addresses.
    sizes=[]
    for t in range(1,18):
        words={a for a in product(range((t+1)//2+1),repeat=4) if sum(a)==t}
        if t==1: reachable={tuple(a):{i} for i,a in enumerate(np.eye(4,dtype=int))}
        else:
            new={}
            for a,S in reachable.items():
                for i in range(4):
                    if S-{i}:
                        b=tuple(v+(j==i) for j,v in enumerate(a))
                        new.setdefault(b,set()).add(i)
            reachable=new
        assert set(reachable)==words
        sizes.append(len(words))
    # chirality from oriented triple. Real transition probabilities do not fix it.
    trip=np.trace(E[0]@E[1]@E[2])
    assert abs(trip.imag)>1e-4
    res=dict(sector=out,g=g.tolist(),axes=X.tolist(),address_counts=sizes,error=max(err),triple=str(trip))
    print(res)
    Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=1)+'\n')
if __name__=='__main__':main()
