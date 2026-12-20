"""CRT theta module, graph harmonic, and independent actions including cubic tests."""
import numpy as np,itertools,json
from ruling_distance import lifts
def X(n):return np.roll(np.eye(n),1,axis=0)
def Z(n):return np.diag(np.exp(2j*np.pi*np.arange(n)/n))
def key(m):return tuple(np.rint(1e6*np.r_[m.real.ravel(),m.imag.ravel()]).astype(int))
def closure(gens):
    q=[np.eye(len(gens[0]))];seen={key(q[0])}
    for a in q:
        for b in gens:
            t=a@b
            if key(t) not in seen:q.append(t);seen.add(key(t))
        assert len(q)<1000
    return np.array(q)
def run():
    M,_=lifts();C=M.reshape(24,9)/np.sqrt(8)
    E=np.eye(4);n=np.arange(4)
    # n12=9 n4+4 n3. Both generators with exponent 4 are standard on the three-factor.
    R=np.eye(12)[:,[(9*a+4*b)%12 for a,b in itertools.product(range(4),range(3))]]
    for m,t in [(X(12),X(3)),(Z(12),Z(3))]:
        assert np.allclose(R.T@np.linalg.matrix_power(m,4)@R,np.kron(E,t))
    F=1j**np.outer(n,n)/2
    P=np.diag(np.exp(1j*np.pi*n*n/4))
    B=np.column_stack([(E[r]+(-1)**s*E[r+2])/np.sqrt(2) for r,s in itertools.product(range(2),repeat=2)])
    B=B@np.diag([np.exp(-1j*np.pi/4),1,1,1])
    V=B[:,:3]
    assert np.allclose(V@V.conj().T,(E+F@F)/2)
    A=[F,P@F@P.conj().T,-X(4)@X(4),-Z(4)@Z(4)]
    G=closure([V.conj().T@g@V for g in A])
    assert {key(m) for m in G}=={key(m) for m in M}
    Q=closure([X(3),Z(3)])
    W=R@np.kron(V,np.eye(3))@C.T
    assert np.allclose(W.conj().T@W,C@C.T)
    err=0
    for g in A:
        m=V.conj().T@g@V
        # coefficient map of left action M -> m^T M
        T=(m.T@M).reshape(24,9)@C.T/np.sqrt(8)
        err=max(err,float(abs(R@np.kron(g,np.eye(3))@R.T@W-W@T).max()))
    for q in Q:
        T=C@np.kron(np.eye(3),q)@C.T
        err=max(err,float(abs(R@np.kron(E,q)@R.T@W-W@T).max()))
    assert err<1e-11
    both=closure([*G[:5],X(3),Z(3)])
    # for monomial action the common symmetric invariant is xyz
    def traces(group):
        a=group.trace(axis1=1,axis2=2)
        b=(group@group).trace(axis1=1,axis2=2)
        c=(group@group@group).trace(axis1=1,axis2=2)
        return [int(round(t.mean().real)) for t in (a,(a*a+b)/2,(a**3+3*a*b+2*c)/6,a**3)]
    assert len(both)==216 and len(Q)==27
    assert all(np.isclose(np.prod(m.sum(1)),1) for m in both)
    assert len({key(m) for m in G}&{key(m) for m in Q})==3
    # on 9, singlets in the symmetric cube via averaging over the full product
    nine=np.array([np.kron(m,q) for m in G for q in Q])
    assert len(set(map(key,nine)))==648
    return dict(even_dimension=int(np.linalg.matrix_rank(W)),intertwiner_error=err,
      orders=[len(G),len(Q),len(both),len(nine)],counts={k:traces(v) for k,v in
        [('graph',G),('flux',Q),('combined_on_three',both),('product_on_nine',nine)]},
      map_real=W.real.round(12).tolist(),map_imag=W.imag.round(12).tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))