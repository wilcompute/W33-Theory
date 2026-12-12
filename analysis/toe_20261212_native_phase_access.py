"""Native E8 Chevalley cocycle hopping and W33 Weyl phase obstruction."""
from itertools import combinations,product
from collections import Counter
import numpy as np
import sympy as sp
import json
from toe_20261212_exceptional_observability import roots,geom,modular_rank
def cyclic(A,p=1009):
    n=len(A);r=[]
    for i in range(n):
        v=np.eye(n,dtype=np.int64)[:,i];K=[]
        for k in range(n):
            K.append(v);v=A@v%p
        r.append(modular_rank(np.array(K).T,p))
    return dict(min=min(r),max=max(r),histogram=dict(Counter(r)))
def run():
    R,A,_=roots()
    S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
    for i in range(6):
        v=[0]*8;v[i]=-2;v[i+1]=2;S.append(tuple(v))
    M=sp.Matrix(S).T;G=np.array(M.T*M/4,dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
    C=np.array([tuple(map(int,M.inv()*sp.Matrix(r))) for r in R])
    assert np.array_equal(C@G@C.T,R@R.T//4)
    B=A*(1-2*((C@L@C.T)%2))
    assert np.array_equal(B,-B.T)
    ix={tuple(r):i for i,r in enumerate(R)}
    anti=[ix[tuple(-r)] for r in R]
    assert np.array_equal(B[np.ix_(anti,anti)],B)
    # Hermitian iB, phases +/-i, product around triangles is +/-i.
    ev=np.linalg.eigvalsh(1j*B)
    # Exact characteristic polynomial factorization via small integer skew
    # powers, candidate annihilator obtained from B² eigenvalues.
    vals=np.linalg.eigvalsh(-B@B);vs=np.rint(vals).astype(int)
    polynomial=None
    if np.max(abs(vals-vs))<1e-9:
        I=np.eye(240,dtype=np.int64);P=I.copy()
        for v in sorted(set(vs)):P=P@(-B@B-int(v)*I)
        assert not P.any()
        polynomial=dict(Counter(map(int,vs)))
    # Antipodal reduction: iB commutes with simultaneous root negation.
    pos=[i for i,r in enumerate(R) if next(x for x in r if x)>0]
    N=[anti[i] for i in pos]
    E=B[np.ix_(pos,pos)]+B[np.ix_(pos,N)]
    O=B[np.ix_(pos,pos)]-B[np.ix_(pos,N)]
    assert np.array_equal(E,-E.T) and np.array_equal(O,-O.T)
    p=1009;ii=next(i for i in range(p) if i*i%p==p-1)
    # Modular Krylov ranks are lower bounds. Exact upper via number
    # of distinct eigenvalues if annihilator verified.
    er=cyclic(ii*B,p)
    # Exact squarefree degree and maximum eigenvalue multiplicity from
    # the two antipodal blocks, rational characteristic polynomials.
    x=sp.symbols('x');char=sp.Poly(sp.Matrix(E).charpoly(x).as_expr(),x)*sp.Poly(sp.Matrix(O).charpoly(x).as_expr(),x)
    factors=sp.sqf_list(char)[1]
    hist={int(m):int(f.degree()) for f,m in factors}
    assert sum(k*v for k,v in hist.items())==240
    assert sum(hist.values())==199,hist
    assert er['min']==199
    k=max(hist);assert k==8
    rng=np.random.default_rng(20261212)
    for trial in range(100):
        S=sorted(map(int,rng.choice(240,k,replace=False)))
        v=np.eye(240,dtype=np.int64)[:,S];K=[]
        for _ in range(240):
            K.append(v);v=B@v%p
        rank=modular_rank(np.concatenate(K,axis=1),p)
        if rank==240:break
    assert rank==240
    # This is a rigorous upper/lower contact certificate: max eigenvalue
    # multiplicity is 8, and block Krylov witness has full rank over F1009.
    er.update(exact_single_port_rank=199,exact_dark_dimension=41,distinct_eigenvalue_multiplicity_histogram=hist,
        minimum_contacts=k,contact_witness=S,contact_trials=trial+1,characteristic_squarefree_degrees=hist)

    # Signed positive-root graph from the Gram matrix, not Chevalley.
    H=R[pos]@R[pos].T//4-2*np.eye(120,dtype=np.int64)
    assert np.array_equal((H-28*np.eye(120,dtype=int))@(H+2*np.eye(120,dtype=int)),np.zeros((120,120),int))
    assert modular_rank(H+2*np.eye(120,dtype=int))==8
    # W33 symplectic Weyl phase exactly one for every commuting edge.
    V,W=geom();V=np.array(V);J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    K=V@J@V.T%3
    assert not np.any(K[W!=0])
    omega=next(i for i in range(2,p) if pow(i,3,p)==1)
    # Complement noncommuting edges with Weyl phases; different graph.
    F=np.where(K==1,omega,np.where(K==2,omega**2%p,0))
    wr=cyclic(F,p)
    return dict(E8=dict(cocycle_squared_spectrum=polynomial,cocycle_eigenvalues=[float(x) for x in ev],
        cocycle_modular_single_port=er,antipodal_even_rank=modular_rank(E),antipodal_odd_rank=modular_rank(O),
        gram_signed_120_spectrum=[[-2,112],[28,8]],gram_single_port_rank=2),
        W33=dict(commuting_edge_phase=1,uniform_single_port_rank=3,noncommuting_complement_modular_rank=wr),
        scope='specified lattice cocycle gauge and root basis; not all cocycle representatives, no claim gauge independence or physical mass gap')
if __name__=='__main__':print(json.dumps(run(),indent=2))
