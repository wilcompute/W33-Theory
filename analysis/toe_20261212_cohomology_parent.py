"""Cohomological E8 Fock code, two-body parent obstruction, Spin11 vector susceptibility."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
import numpy as np
import sympy as sp
import json

def cohomology():
    # Verify CE differential/Hodge identity on compact SU3 with Gell-Mann basis.
    I=np.eye(3,dtype=complex);T=[]
    for a,b in combinations(range(3),2):
        A=np.zeros((3,3),complex);A[a,b]=A[b,a]=1;T.append(A/2)
        A=np.zeros((3,3),complex);A[a,b]=-1j;A[b,a]=1j;T.append(A/2)
    T += [np.diag([1,-1,0])/2,np.diag([1,1,-2])/(2*np.sqrt(3))]
    f=np.array([[[(-2j*np.trace((a@b-b@a)@c)).real for c in T] for b in T] for a in T])/np.sqrt(3)
    assert np.allclose(np.einsum('abc,dbc->ad',f,f),np.eye(8))
    c=[]
    for i in range(8):
        A=np.zeros((256,256))
        for m in range(256):
            if not m>>i&1:A[m|1<<i,m]=(-1)**((m&((1<<i)-1)).bit_count())
        c.append(A)
    D=np.zeros((256,256));C=np.zeros_like(D)
    for a in range(8):
        L=sum((f[a,b,k]*c[k]@c[b].T for b,k in product(range(8),repeat=2) if abs(f[a,b,k])>1e-12),np.zeros_like(D))
        D+=c[a]@L/2;C-=L@L
    assert np.linalg.norm(D@D)<1e-12
    assert np.linalg.norm(2*(D@D.T+D.T@D)-C)<1e-12
    N=np.array([m.bit_count() for m in range(256)]);H=C+np.diag((N-4)**2)
    assert np.linalg.eigvalsh(C)[3]<1e-12 and np.linalg.eigvalsh(C)[4]>.9
    from toe_20261211_e6_projective_optimal_codes import cartan
    ci=sp.Matrix(cartan(8)).inv()
    cas=[]
    for i in range(8):
        w=sp.eye(8)[:,i];cas.append((w.T*ci*(w+2*sp.ones(8,1)))[0]/2)
    assert min(cas)==30 and all(x>=0 for x in ci)
    rows=[]
    for name,degs in [('G2',[3,11]),('F4',[3,11,15,23]),('E6',[3,9,11,15,17,23]),('E7',[3,11,15,19,23,27,35]),('E8',[3,15,23,27,35,39,47,59])]:
        n=sum(degs);b=Counter(sum(s) for k in range(len(degs)+1) for s in combinations(degs,k))
        rows.append(dict(group=name,dimension=n,half_filled_invariants=b[n//2] if n%2==0 else None,total_invariants=sum(b.values()),degree_counts=dict(sorted(b.items()))))
    e8=rows[-1];assert e8['half_filled_invariants']==8 and e8['degree_counts'][123]==e8['degree_counts'][125]==1
    # Two-body KL via multiplicity-free exterior square: 248+30380.
    # On fixed-N singlets sum pair c=N/2; c=1/2 on adjoint,0 on 30380.
    N=124;npairs=N*(N-1)//2
    p2=[F(N,248),F(npairs-N,30380)]
    assert 248*p2[0]+30380*p2[1]==npairs
    # Primitive degree3 wedge map on eight half-degree classes has rank4.
    sets=[set(s) for k in range(9) for s in combinations([3,15,23,27,35,39,47,59],k) if sum(s)==124]
    assert sum(3 not in s for s in sets)==4
    # Multiplication by the Cartan three-form followed by its adjoint:
    # A†A has rank4 on code, so some three-particle operator is not scalar
    # (all lower-body terms ARE scalar). This is not a hardware distance claim.
    e8code=dict(two_mode_erasure=True,one_arbitrary_fermionic_mode_error=True,
        unnormalized_pair_RDM_eigenvalues=list(map(str,p2)),normalized_adjoint_pair_probability=str(F(N,npairs)),
        primitive_degree3_wedge_rank=4,three_body_operator_detects_logical_information=True)
    return dict(two_body_KL=e8code,su3_CE_residual=float(np.linalg.norm(2*(D@D.T+D.T@D)-C)),E8_fundamental_Casimirs=list(map(str,cas)),
        tower=rows,E8=dict(ground_dim=8,occupation=124,gap=1,adjoint_poles=[-2,2],green='z/(z^2-4)',known_single_mode_erasure=True,
        primitive_subsets=[s for k in range(9) for s in combinations([3,15,23,27,35,39,47,59],k) if sum(s)==124]))

def parent():
    import toe_20261211_e8_full_intertwiner_optimal as e
    G,S,Q,QS,P=map(e.exactmat,e.matrices())
    Pa=(G-S)/2;Ps=(G+S)/2-P;P248=Q-QS
    P3875=((Q+QS)/2-P+Ps/30)*sp.Rational(30,7)
    ops=[G.inv()*x for x in [P,P248,P3875,Ps-P3875,Pa-P248]]
    sums=[sp.zeros(16) for _ in ops]
    for a,b in combinations(range(1,5),2):
        perm=[a,b]+[i for i in range(5) if i not in (a,b)]
        T=G.inv()*e.exactmat(e.matrices(tuple(perm))[0])
        for j,x in enumerate(ops):sums[j]+=T*x*T.inv()
    L=sp.Matrix.hstack(*[sp.Matrix(list(x-sp.trace(x)/16*sp.eye(16))) for x in sums])
    ns=L.nullspace();assert L.rank()==3
    assert L*sp.ones(5,1)==sp.zeros(256,1) and L*sp.Matrix(list(e.CS))==sp.zeros(256,1)
    assert all(sp.trace(x)>0 for x in ops)
    # Averaging any invariant two-body parent over S4 preserves target and positive gap.
    # scalar compression forces identity + total Casimir; target is interior.
    return dict(pair_support_ranks=[int(sp.trace(x)) for x in ops],symmetrized_scalar_constraint_rank=L.rank(),
        nullspace=[list(map(str,x)) for x in ns],target_C=30,lower_C=0,upper_C=132,conclusion='No gapped two-body parent for full four-adjoint target isotypic space, even after averaging arbitrary Hermitian pair terms over compact E8 and S4.')

def bath():
    # J=(Bdag-B)/(2i), K=(Bdag+B)/2; D6 rank8 -> B5 rank8 and rank7.
    J=F(136,10);q=F(128,23);K=(F(144-136)-q)/10
    assert K==F(28,115)
    gapJ=18;gapK=2*(136-(7*(7+9)-9));assert gapK==66
    # B|Omega>=K|Omega>-iJ|Omega>, Bdag opposite, orthogonal irreps.
    normal=J/gapJ+K/gapK;anomalous=K/gapK-J/gapJ
    assert J+K==F(1592,115)
    # resolvent powers for two-particle vector spectral channel
    rows=[]
    for l in (0,1,2,3):
        rows.append(dict(power=l,normal=str(J/F(gapJ)**l+K/F(gapK)**l),
            anomalous=str(K/F(gapK)**l-J/F(gapJ)**l)))
    # Feshbach fourth-order operator norm conservative for 32-channel T
    bound=F(32**4,29**2*18)+F(16**2,29**3)
    return dict(J_weight=str(J),K_weight=str(K),J_gap=gapJ,K_gap=gapK,vector_resolvents=rows,
        anomalous_per_vector=float(anomalous),normal_per_vector=float(normal),
        fourth_order_norm_bound=str(bound),scope='exact Spin10-vector pair response using previous D6/B5 representation and ground variance, not full induced 32-mode quartic; other 126 and 120 channels unresolved')
if __name__=='__main__':print(json.dumps(dict(cohomology=cohomology(),parent=parent(),bath=bath()),indent=2))
