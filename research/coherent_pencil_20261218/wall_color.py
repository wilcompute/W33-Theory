"""Reconstruct the common color line and core little algebra from graph data."""
from vacuum_landscape import geometry
from graph_flavor import symmetry,sub
import itertools,json,numpy as np
from collections import Counter
from scipy.linalg import expm

def run():
    _,H,S,C,chi=geometry()
    ps=symmetry(H,S)[0]
    T=ps[:,4:,4:]
    G=sub(ps,ps[:,:4,:4])[:,4:,4:]
    assert len(G)==15
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    pairs=[a+s*1j*b for a,b in itertools.combinations(np.eye(16),2) for s in (1,-1)]
    left,right=[[z for z in pairs if np.allclose(chi@z,s*z) and np.allclose(np.linalg.norm((L@z)@z.conj())**2,8)] for s in (1,-1)]
    assert len(left)==len(right)==24
    def overlap(a,b):
        # Clifford maps the conjugate right representation to the left.
        return np.linalg.norm((C@b.conj())@a.conj())**2/8
    def classify(a,b):
        F=T@(a+b)
        return 21-int(np.linalg.matrix_rank(np.c_[F.real,F.imag],tol=1e-9))
    data=Counter()
    for a,b in itertools.product(left,right):
        s=round(float(overlap(a,b)),8)
        d=classify(a,b)
        K=sub(T,T@(a+b))
        brackets=np.array([(u@v-v@u).ravel() for u,v in itertools.combinations(K,2)])
        m=np.linalg.matrix_rank(np.c_[brackets.real,brackets.imag])
        data[str((s,d,int(m)))]+=1
    rng=np.random.default_rng(47)
    a=left[0]
    for _ in range(80):
        b=expm(np.einsum('a,aij->ij',rng.normal(size=15),G))@right[0]
        R=expm(np.einsum('a,aij->ij',rng.normal(size=21),T))
        assert abs(overlap(R@a,R@b)-overlap(a,b))<1e-9
        assert classify(a,b)==4
    P=np.array([[overlap(a,b) for b in right] for a in left]).round(8)
    _,rows=np.unique(P,axis=0,return_index=True)
    M=P[rows]
    assert np.all((M==1).sum(1)==2)
    Q=M[:,np.argmax(M,axis=1)]
    assert np.allclose(Q,Q.T)
    A=(Q==.5).astype(int)
    assert np.all(A.sum(1)==4) and np.array_equal(A@A,4*np.eye(12)+2*A+4*((Q==0)&(A@A>0)))
    assert np.all((A@A>0).sum(1)==6)
    a=left[0];b=right[int(np.argmax(P[0]))]
    h=(C@(a+b))@(a+b)/2
    assert np.isclose(h@h,0) and np.isclose(np.vdot(h,h),8)
    K=sub(ps,T@(a+b))
    Z=sub(K,np.array([x@K-K@x for x in K]))
    assert len(Z)==1
    unit=max(abs(np.linalg.eigvalsh(1j*Z[0,:4,:4])))
    charges={}
    for name,block in [('H',Z[0,:4,:4]),('S',Z[0,4:,4:])]:
        v=3*np.linalg.eigvalsh(1j*block)/unit
        assert np.allclose(v,np.rint(v))
        charges[name]=np.rint(v).astype(int).tolist()
    assert np.allclose(Z[0,:4,:4]@h,0)
    return dict(sparse_pairs=data,generic=4,overlap=Q.tolist(),triple_charge=charges)
if __name__=='__main__':print(json.dumps(run(),indent=2))