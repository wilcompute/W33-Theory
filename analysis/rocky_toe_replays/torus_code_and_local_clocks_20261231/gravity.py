#!/usr/bin/env python3
"""Exact matrix-algebra gravity comparator; no external data. Emits JSON to stdout."""
import itertools
import json
import numpy as np
import sympy as sp

def e(n,i,j):
    return sp.eye(n)[:,i]*sp.eye(n)[j,:]

def verify_brackets():
    n=4; a,b,c,d=sp.symbols('a b c d', real=True)
    D=sp.diag(a,b,c,d)
    E=lambda i,j:e(n,i,j)
    X=E(0,1)+E(1,0)+E(2,3)+E(3,2)
    Y=E(0,1)+E(1,0)-E(2,3)-E(3,2)
    N=2*sp.eye(n)+E(0,2)+E(2,0)
    M=2*sp.eye(n)+sp.I*(E(1,3)-E(3,1))
    J=lambda A,B:(A*B+B*A)/2
    delta=lambda A:sp.I*(D*A-A*D)
    Q=lambda Z:sp.Matrix(n,n,lambda i,j: -sp.I*Z[i,j]/(D[i,i]-D[j,j]) if i!=j else 0)
    Qp,Qm=Q(X),Q(Y); Pp,Pm=X,-Y
    Fp,Fm=delta(Qp),delta(Qm)
    H=sp.simplify((Pp*Pp+Fp*Fp-Pm*Pm-Fm*Fm)/2)
    mom=sp.simplify(J(Pp,Fp)+J(Pm,Fm))
    G=sp.simplify(sp.I*(Qp*Pp-Pp*Qp+Qm*Pm-Pm*Qm))
    assert H==mom==G==sp.zeros(n)
    def contraction(A,B,Q,P,eta):
        # Gradients dH/dQ=-eta delta(J_A F), dH/dP=eta J_A P.
        F=delta(Q)
        gQA=-eta*delta(J(A,F));gPA=eta*J(A,P)
        gQB=-eta*delta(J(B,F));gPB=eta*J(B,P)
        return sp.expand(sp.trace(gQA*gPB-gPA*gQB))
    deriv=sp.simplify(contraction(N,M,Qp,Pp,1)+contraction(N,M,Qm,Pm,-1))
    # D is a dynamical Hermitian coordinate with P_D=0: H independent of P_D,
    # so the full cotangent Poisson bracket includes no D-sector term.
    assert sp.simplify(deriv-2*(c+d-a-b))==0
    subs={a:0,b:1,c:2,d:4}
    assert deriv.subs(subs)==10
    assert N.is_positive_definite and M.is_positive_definite
    # all independent Hermitian lapse pairs on the same witness
    bases=[E(i,i) for i in range(n)]+[E(i,j)+E(j,i) for i in range(n) for j in range(i+1,n)]+[sp.I*(E(i,j)-E(j,i)) for i in range(n) for j in range(i+1,n)]
    # numeric substitutions in exact integer matrices and formula
    D0=D.subs(subs); db=lambda A:sp.I*(D0*A-A*D0)
    def bfun(A,B,Z):
        return sp.expand(sp.trace(J(A,Z)*db(J(B,Z))-J(B,Z)*db(J(A,Z))))
    B=sp.Matrix(len(bases),len(bases),lambda i,j:bfun(bases[i],bases[j],X)-bfun(bases[i],bases[j],Y))
    assert B.T==-B and all(z.is_Integer for z in B)
    return {'lapse_eigenvalues':[[int(x) for x in sorted(N.eigenvals().keys())],[int(x) for x in sorted(M.eigenvals().keys())]],
            'all_H_M_G_zero':True,'bracket_formula':str(deriv),'example':int(deriv.subs(subs)),
            'bracket_matrix_rank':B.rank(),'unordered_lapse_pairs':len(bases)*(len(bases)-1)//2,
            'nonzero_unordered_pairs':sum(B[i,j]!=0 for i in range(len(bases)) for j in range(i+1,len(bases))),
            'bracket_matrix':[[int(y) for y in row] for row in B.tolist()]}

def tangent_tests(n):
    # Work on real complex-matrix units: removing i from delta leaves
    # [D,X]. The nullspace classification over C follows from real coefficients.
    d=np.array([i*i+i for i in range(n)],dtype=np.int64)
    units=[]
    for i in range(n):
        for j in range(n):
            Z=np.zeros((n,n),dtype=np.int64);Z[i,j]=1;units.append((i,j,Z))
    # 2*T_V(Eij)=(d_i-d_j)(VEij+EijV).
    # A derivation that annihilates all Eii must send Eij to a multiple of Eij;
    # those multiples must be additive for all triples.
    cols=[]
    for i0,j0,V in units:
        residual=[]
        for i,j,Z in units:
            if i==j:continue
            R=(d[i]-d[j])*(V@Z+Z@V);R[i,j]=0
            residual.extend(R.ravel())
        diag=np.diag(V)
        for i,j,k in itertools.combinations(range(n),3):
            residual.append((d[i]-d[j])*(diag[i]+diag[j])+(d[j]-d[k])*(diag[j]+diag[k])-(d[i]-d[k])*(diag[i]+diag[k]))
        cols.append(residual)
    # exact integer row rank after dropping zeros and duplicate rows
    A=np.unique(np.asarray(cols,dtype=np.int64).T,axis=0)
    A=A[np.any(A!=0,axis=1)]
    mat=sp.Matrix(A.tolist())
    rank=mat.rank()
    assert rank==n*n-2
    for diag in [np.ones(n,dtype=np.int64),d]:
        assert np.all(A@np.diag(diag).ravel()==0)
    # Verify actual product rule for all basis pairs at two independent
    # affine lapses, and find a nonzero product-rule defect for a nonaffine lapse.
    tests=0;maxbad=0
    for alpha,beta in [(2,3),(-1,2),(0,0)]:
        V=np.diag(alpha+beta*d) if (alpha,beta)!=(0,0) else np.diag(d*d)
        def T(Z):
            R=(d[:,None]-d[None,:])*Z
            return V@R+R@V
        for _,_,X in units:
            for _,_,Y in units:
                err=T(X@Y)-T(X)@Y-X@T(Y)
                if (alpha,beta)!=(0,0):
                    assert not np.any(err);tests+=1
                else:maxbad=max(maxbad,int(abs(err).max()))
    if n>=3:assert maxbad>0
    return {'n':n,'constraints_rank':rank,'solution_dimension':n*n-rank,
            'distinct_nonzero_test_rows':len(A),'product_checks':tests,
            'nonaffine_doubled_defect_max':maxbad}

def derivative_tests(n):
    # D=diag(0,...,n-1). Exact open shift has δS=iS, but S is not unitary.
    # Complete it with a wrap edge, making U unitary at the cost of a boundary defect.
    D=np.arange(n,dtype=np.int64)
    ad=lambda Z:(D[:,None]-D[None,:])*Z
    S=np.zeros((n,n),dtype=np.int64)
    for i in range(n-1):S[i+1,i]=1
    U=S.copy();U[0,n-1]=1
    I=np.eye(n,dtype=np.int64)
    assert np.array_equal(ad(S),S)
    assert np.array_equal(U.T@U,I)
    err=ad(U)-U
    assert np.array_equal(U.T@err, np.diag([0]*(n-1)+[-n]))
    assert np.trace(U.T@err)==-n
    assert np.sum(err*err)==n*n
    # More general exact spectral cutoff: trace(U†[D,U])=0 for every U.
    # Check Weyl permutations and phases (integer permutation shift suffices).
    tests=0
    for k in range(n):
        W=np.linalg.matrix_power(U,k)
        assert np.trace(W.T@ad(W))==0
        tests+=1
    return {'n':n,'open_shift_product_defect_rank':int(np.linalg.matrix_rank(I-S.T@S)),
            'open_shift_product_defect_normalized_HS_squared':str(sp.Rational(1,n)),
            'cyclic_shift_derivative_defect_operator_norm':n,
            'cyclic_shift_derivative_defect_normalized_HS_squared':n,
            'unitary_trace_checks':tests}

def toeplitz_controls():
    # Integer Laurent coefficients, including conjugate negative frequencies.
    # Quarter-integer arithmetic is exactly representable here; all values
    # have very small magnitude. Verify integrality after multiplying by 4.
    rng=np.random.default_rng(12); K=2; cases=[]
    for trial in range(12):
        def sample():
            c={0:int(rng.integers(-2,3))}
            for k in range(1,K+1):
                z=complex(rng.integers(-2,3),rng.integers(-2,3))
                c[k]=z;c[-k]=z.conjugate()
            return c
        coeffs=[sample() for _ in range(4)]
        vals=[]
        for n in [24,48,96]:
            def mat(c):
                return sum(np.diag(np.full(n-abs(k),z),-k) for k,z in c.items())
            P,Q,N,M=[mat(c) for c in coeffs]
            d=np.arange(n)
            delta=lambda X:1j*(d[:,None]-d[None,:])*X
            J=lambda X,Y:(X@Y+Y@X)/2
            F=delta(Q);V=J(N,delta(M))-J(M,delta(N))
            R=J(N,P)@delta(J(M,F))-J(M,P)@delta(J(N,F))-V@J(P,F)
            assert not np.any(R[4*K:n-4*K,:])
            t=4*np.trace(R)
            assert t.imag==0 and t.real==int(t.real)
            vals.append({'n':n,'unnormalized_defect_times4':int(t.real),
                         'normalized_defect':str(sp.Rational(int(t.real),4*n)),
                         'nonzero_rows':int(np.count_nonzero(np.any(R!=0,axis=1)))})
        assert len(set(x['unnormalized_defect_times4'] for x in vals))==1
        cases.append(vals)
    assert any(x[0]['unnormalized_defect_times4']!=0 for x in cases)
    return {'bandwidth':K,'cases':cases,
            'first_case':cases[0],
            'finite_bracket_nonzero_cases':sum(v[0]['unnormalized_defect_times4']!=0 for v in cases)}

def winding_bundle_tests(n):
    # Matrix-valued Laurent polynomials in z=e^{i theta}.
    # Each coefficient is an exact small Gaussian-integer matrix.
    d=np.arange(n)
    def add(A,B,sign=1):
        R={k:v.copy() for k,v in A.items()}
        for k,v in B.items():R[k]=R.get(k,np.zeros((n,n),complex))+sign*v
        return {k:v for k,v in R.items() if np.any(v)}
    def mul(A,B):
        R={}
        for k,v in A.items():
            for l,w in B.items():
                R[k+l]=R.get(k+l,np.zeros((n,n),complex))+v@w
        return {k:v for k,v in R.items() if np.any(v)}
    def scale(a,A):
        return {k:a*v for k,v in A.items() if np.any(a*v)}
    def same(A,B):
        return not add(A,B,-1)
    def delta(A):
        return {k:R for k,v in A.items()
                if np.any(R:=1j*(d[:,None]-d[None,:]+n*k)*v)}
    def monomial(k):
        R={}
        for j in range(n):
            exponent,i=divmod(j+k,n)
            if exponent not in R:R[exponent]=np.zeros((n,n),complex)
            R[exponent][i,j]=1
        return R
    def from_symbol(c):
        R={}
        for k,a in c.items():R=add(R,scale(a,monomial(k)))
        return R
    I=monomial(0);U=monomial(1);Uh=monomial(-1)
    assert same(mul(U,Uh),I) and same(mul(Uh,U),I)
    assert same(monomial(n),{1:np.eye(n)})
    ks=range(-n-2,n+3);mon={k:monomial(k) for k in ks}
    for k in ks:assert same(delta(mon[k]),scale(1j*k,mon[k]))
    for k in ks:
        for l in ks:
            assert same(mul(mon[k],mon[l]),monomial(k+l))
    # Exact classical normal bracket identity before trace/integration,
    # and one general tangent product rule for arbitrary real Laurent symbols.
    rng=np.random.default_rng(17);ntests=0
    for _ in range(12):
        def sample():
            c={0:int(rng.integers(-2,3))}
            for k in range(1,3):
                z=complex(rng.integers(-2,3),rng.integers(-2,3))
                c[k]=z;c[-k]=z.conjugate()
            return from_symbol(c)
        N,M,P,Q=[sample() for _ in range(4)]
        F=delta(Q)
        V=add(mul(N,delta(M)),mul(M,delta(N)),-1)
        lhs=add(mul(mul(N,P),delta(mul(M,F))),mul(mul(M,P),delta(mul(N,F))),-1)
        rhs=mul(V,mul(P,F))
        assert same(lhs,rhs)
        T=lambda A:mul(V,delta(A))
        assert same(T(mul(P,Q)),add(mul(T(P),Q),mul(P,T(Q))))
        ntests+=1
    return {'n':n,'unitarity':True,'monomial_derivative_tests':len(ks),
            'monomial_product_tests':len(ks)**2,'normal_bracket_and_tangent_tests':ntests,
            'winding_central_identity':True}

def main():
    result={'matrix_normal_bracket':verify_brackets(),
            'tangent_derivation_classification':[tangent_tests(n) for n in [2,3,4,5,6,7]],
            'finite_translation_obstruction':[derivative_tests(n) for n in [3,4,8,16,32,64,128]],
            'toeplitz_boundary_controls':toeplitz_controls(),
            'retained_winding_bundle':[winding_bundle_tests(n) for n in [3,7,12]]}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
