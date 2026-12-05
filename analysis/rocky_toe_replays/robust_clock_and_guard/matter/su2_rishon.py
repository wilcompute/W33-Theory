"""Independent reduced-Hilbert-space verification of equal-gap SU(2) rishons."""
import itertools as it
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix,diags,kron
from scipy.sparse.linalg import eigsh
import sympy as sp
I=sp.I; half=sp.Rational(1,2); K=sp.Rational(3,4)
J=[sp.Matrix([[0,1],[1,0]])*half,sp.Matrix([[0,-I],[I,0]])*half,sp.diag(half,-half)]
kp=sp.kronecker_product
def site_exact():
    # Orthogonal basis for four half-spins coupled to a gauge singlet.
    # p=(12 singlet)(34 singlet); q is its orthogonal complement.
    sing=sp.Matrix([0,1,-1,0])/sp.sqrt(2)
    p=kp(sing,sing)
    raw=kp(sing,sing)
    # exchange spins 2 and 3
    perm=lambda b:[b[0],b[2],b[1],b[3]]
    bits=list(it.product(range(2),repeat=4))
    r=sp.Matrix([raw[bits.index(tuple(perm(b)))] for b in bits])
    q=sp.simplify(r-p*(p.T*r)[0])*2/sp.sqrt(3)
    B=p.row_join(q)
    assert B.T*B==sp.eye(2)
    j=lambda n,a:kp(*[J[a] if t==n else sp.eye(2) for t in range(4)])
    for a in range(3):
        assert sum((j(t,a) for t in range(4)),sp.zeros(16))*B==sp.zeros(16,2)
    O=[sp.simplify(B.T*sum((j(0,a)*j(t,a) for a in range(3)),sp.zeros(16))*B/K)
       for t in (1,2,3)]
    assert sum(O,sp.zeros(2))==-sp.eye(2)
    assert all(z.eigenvals()=={-1:1,sp.Rational(1,3):1} for z in O)
    assert sum((z*z for z in O),sp.zeros(2))==sp.eye(2)*sp.Rational(5,3)
    squares=[kp(z,z) for z in O]
    comm=squares[0]*squares[1]-squares[1]*squares[0]
    assert comm!=sp.zeros(4)
    HF=-sp.Rational(7,12)*sp.eye(4)-sp.Rational(5,2)*sum(squares,sp.zeros(4))
    e=HF.eigenvals()
    assert e=={-sp.Rational(19,4):1,-sp.Rational(17,12):2,sp.Rational(23,12):1}
    print('joint plaquette commutator Frobenius norm squared',sp.simplify(sp.trace(comm.T*comm)))
    print('exact theta graph H4 spectrum',e)
    return np.sort(np.array([float(k) for k,v in e.items() for _ in range(v)]))

def loc(k):
    # matter basis vacuum, then real Cartesian triplet; spin-1 generators.
    Jm=[]; T=[]
    for a in range(3):
        R=np.zeros((4,4),complex)
        for b,c in it.product(range(3),repeat=2):
            R[1+b,1+c]=-1j*int(sp.LeviCivita(a,b,c))
        Jm.append(R)
        Y=np.zeros((4,4));Y[0,1+a]=Y[1+a,0]=1.;T.append(Y)
    stack=lambda mats:np.asarray(kp(*mats),complex)
    l=lambda j,a,Y:stack([J[a] if t==j else sp.eye(2) for t in range(k)]+[sp.Matrix(Y)])
    G=[sum(l(j,a,np.eye(4)) for j in range(k)) + np.kron(np.eye(2**k),Jm[a]) for a in range(3)]
    A=sum(g@g for g in G)
    E=np.kron(np.eye(2**k),np.diag([0,1,1,1]))
    p=[]
    for occ in (0,1):
        inds=np.flatnonzero(np.diag(E)==occ)
        g,b=eigh(A[np.ix_(inds,inds)])
        B=np.zeros((len(A),np.sum(g<1e-10)),complex);B[inds,:]=b[:,g<1e-10]
        p.append(B)
    B=np.concatenate(p,axis=1)
    assert tuple(x.shape[1] for x in p)==((1,1) if k==2 else (2,3))
    mats=[]
    for j in range(k):
        op=sum(l(j,a,T[a]) for a in range(3))/np.sqrt(.75)
        assert max(np.linalg.norm(op@g-g@op) for g in G)<1e-12
        mats.append(csr_matrix(B.conj().T@op@B))
    return mats,np.diag(B.conj().T@E@B).real

def verification(target):
    edges=[(0,1)]+[(a,b) for j in (2,4,6) for a,b in ((0,j),(j,j+1),(j+1,1))]
    eds=[[i for i,e in enumerate(edges) if n in e] for n in range(8)]
    variant={k:loc(k) for k in (2,4)}
    M=[];d=[]
    for e in eds:
        b,e1=variant[len(e)];M.append(dict(zip(e,b)));d.append(e1)
    shape=[len(x) for x in d]
    H0=sum(x.reshape((1,)*i+(len(x),)+(1,)*(7-i)) for i,x in enumerate(d)).reshape(-1)
    V=csr_matrix((len(H0),len(H0)),dtype=complex)
    for i,e in enumerate(edges):
        A=csr_matrix([[1.]])
        for n,b in enumerate(M):
            A=kron(A,b[i] if n in e else diags(np.ones(shape[n])),format='csr')
        V-=A
    assert V.shape==(1600,1600)
    assert np.linalg.norm((V-V.getH()).data)<1e-12
    errors=[]
    for h in (.06,.03,.015):
        ev=np.sort(eigsh(diags(H0)+h*V,k=6,which='SA',tol=1e-13,return_eigenvectors=False))
        e4=(ev[:4]+5*h*h)/h**4
        errors.append(np.max(abs(e4-target)))
        print('theta graph physical dim',len(H0),'h',h,'scaled energies',e4.tolist(),'error',errors[-1])
    assert all(a>3.8*b for a,b in zip(errors,errors[1:]))
if __name__=='__main__':verification(site_exact())
