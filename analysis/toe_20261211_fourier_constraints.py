"""Three-dimensional Fourier transport regularization and scalar lapse constraint audit.
Also audit the parallel trinification baryon-number selection rule."""
import numpy as np
from itertools import product
from fractions import Fraction as F
from scipy.sparse import coo_matrix,csr_matrix
import sympy as sp
import json

def transport():
    # Plane wave vector-field operators without common factor i.
    # Compression to Fourier cube. Exact continuum brackets on interior.
    rng=np.random.default_rng(123);rows=[]
    for K in (3,5,8):
        pts=list(product(range(-K,K+1),repeat=3));ix={a:i for i,a in enumerate(pts)};D=len(pts)
        def op(a,fn):
            rr=[];cc=[];vv=[]
            for j,k in enumerate(pts):
                l=tuple(x+y for x,y in zip(k,a));v=int(fn(k))
                if l in ix and v:rr.append(ix[l]);cc.append(j);vv.append(v)
            return coo_matrix((np.array(vv,dtype=np.int64),(rr,cc)),shape=(D,D)).tocsr()
        def M(a):return op(a,lambda k:1)
        def V(a,u):return op(a,lambda k:np.dot(u,k))
        def lap(a):return op(a,lambda k:np.dot(k,np.array(k)+a)+1)
        br=lambda A,B:A@B-B@A
        low=np.array([i for i,k in enumerate(pts) if max(map(abs,k))<=K-2])
        maxdef=0;bulk=0;boundary=0;grav=0;jac=0;checks=0
        for _ in range(30):
            a,b,c=rng.integers(-1,2,(3,3));u,v,w=rng.integers(-2,3,(3,3))
            A,B,C=V(a,u),V(b,v),V(c,w)
            D0=br(A,B)-V(a+b,np.dot(u,b)*v-np.dot(v,a)*u)
            assert not D0[:,low].nnz
            boundary+=D0.nnz;maxdef=max(maxdef,int(max(abs(D0.data),default=0)))
            J=br(A,br(B,C))+br(B,br(C,A))+br(C,br(A,B));assert J.nnz==0
            # H_N = 1/2 (p^T M_N p + q^T K_N q).
            # Fourier coordinate bilinear is defined using opposite momentum pairing.
            # M_M K_N - M_N K_M agrees with shift (N grad M-M grad N) dot grad
            # on the interior even at finite cutoff.
            Q=M(b)@lap(a)-M(a)@lap(b)-V(a+b,a-b)
            assert not Q[:,low].nnz;grav+=Q.nnz;checks+=1
        # Explicit boundary shift commutator: [M(e_x),M(-e_x)] nonzero.
        a=np.array([1,0,0]);B=br(M(a),M(-a));assert B.nnz==2*(2*K+1)**2
        rows.append(dict(K=K,dimension=len(pts),interior_dimension=len(low),vector_field_pairs=checks,
            jacobi_exact=True,interior_bracket_defect=0,vector_field_boundary_nnz=boundary,max_boundary_coefficient=maxdef,
            scalar_lapse_interior_defect=0,scalar_lapse_boundary_nnz=grav,shift_boundary_nnz=B.nnz,shift_boundary_norm=1))
    return rows

def baryon():
    # Assume three complete Q,L,R trinification families; fundamental index=1/2.
    # (SU3_C,SU3_L,SU3_R); Q=(3,bar3,1), L=(1,3,bar3), R=(bar3,1,3).
    charges=[F(1,3),F(0),F(-1,3)];support=[[1,1,0],[0,1,1],[1,0,1]]
    A=[sum(3*F(1,2)*b*s[g] for b,s in zip(charges,support)) for g in range(3)]
    assert A==[0,F(1,2),F(-1,2)]
    assert sum(9*x for x in charges)==sum(9*x**3 for x in charges)==0
    # All six epsilon Yukawa terms. General family diagonal U1 assignments.
    from itertools import permutations
    Y=sp.zeros(6,9)
    for i,p in enumerate(permutations(range(3))):
        for b,k in enumerate(p):Y[i,3*b+k]=1
    # gauge mixed anomalies, ignoring common 3/2 factor
    G=sp.Matrix([[int(support[b][g]) for b in range(3) for _ in range(3)] for g in range(3)])
    assert len(Y.nullspace())==4 and len(Y.col_join(G).nullspace())==2
    return dict(per_family_mixed_anomalies=[str(x) for x in A],three_family_instanton_B=[str(6*x) for x in A],
        epsilon_diagonal_U1_dimension=4,mixed_gauge_anomaly_free_dimension=2,
        anomaly_free_basis=[list(map(str,v)) for v in Y.col_join(G).nullspace()],
        caveat='superpotential B conservation is not nonperturbative quantum U1 conservation; assumes full trinification multiplets, no compensating matter or anomaly inflow')
if __name__=='__main__':print(json.dumps(dict(transport=transport(),baryon=baryon()),indent=2))
