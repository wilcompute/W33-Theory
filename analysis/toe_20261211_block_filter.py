"""Exact exceptional block-Casimir filters and fusion-independent phase tests."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from math import prod,gcd,lcm,pi
import sympy as sp
from toe_20261211_e6_projective_optimal_codes import cartan,orbit,tensor

def analyze(n):
    C=cartan(n);Ci=sp.Matrix(C).inv();roots=orbit(tuple(C[0]),C)
    xs=[sp.Matrix(1,n,w)*Ci for w in roots]
    positive=[tuple(map(int,x)) for x in xs if all(a>=0 for a in x)]
    def dim(w):return prod(F(sum(a*(b+1) for a,b in zip(x,w)),sum(x)) for x in positive)
    def cas(w):return F((sp.Matrix(1,n,w)*Ci*sp.Matrix([a+2 for a in w]))[0])/2
    adj=next(x for x in roots if min(x)>=0);w=(1,0,0,0,0,0) if n==6 else adj
    W=Counter({a:1 for a in (orbit(w,C) if n==6 else roots)})
    if n==8:W[(0,)*n]=n
    R={w:1};R2=tensor(R,W,C);R4=tensor(tensor(R2,W,C),W,C)
    d=int(dim(w));c=cas(w);assert sum(int(dim(v))*m for v,m in R4.items())==d**4
    by={}
    for v,m in R4.items():by.setdefault(cas(v),[]).append([int(dim(v)),m])
    assert by[c]==[[d,{6:6,8:16}[n]]]
    diffs=[v-c for v in by if v!=c];den=lcm(*(x.denominator for x in diffs));g=reduce(gcd,[abs(int(x*den)) for x in diffs]);unit=F(g,den)
    ks=sorted(int(x/unit) for x in diffs);single=all(x%2 for x in ks)
    M=next(2**k for k in range(1,16) if all(x%(2**k) for x in ks));assert all(x%M for x in ks)
    # More compact exact cyclic phase filter: smallest modulus (not necessarily power of 2)
    m=next(i for i in range(2,M+1) if all(x%i for x in ks))
    # Exact polynomial spectral projector and bounded penalty.
    z=sp.symbols('z');p=sp.prod((z-sp.Rational(v))/(sp.Rational(c-v)) for v in by if v!=c)
    assert all(p.subs(z,sp.Rational(v))==int(v==c) for v in by)
    # Fusion-independent one-pulse controlled phase possible iff all nonzero
    # normalized pair coefficients are odd integer multiples of a common unit.
    cs=sorted((int(dim(v)),1-cas(v)/(2*c)) for v in R2)
    cc=[a for _,a in cs];de=lcm(*(x.denominator for x in cc));gg=reduce(gcd,[abs(int(x*de)) for x in cc]);fu=F(gg,de)
    odd=[int(x/fu) for x in cc]
    return dict(group='E'+str(n),carrier=d,logical_casimir=str(c),distinct_irreps=len(R4),distinct_casimirs=len(by),
        sectors=[dict(C=str(v),irreps=by[v]) for v in sorted(by)],target_multiplicity=by[c][0][1],
        casimir_unit=str(unit),shifted_integer_spectrum=ks,minimum_penalty_gap=str(min(abs(x) for x in diffs)**2),
        polynomial_degree=sp.degree(p,z),single_casimir_reflection=single,minimum_cyclic_filter_modulus=m,
        binary_QPE_ancillas=M.bit_length()-1,QPE_modulus=M,
        pair_fusion_coefficients=[[d,str(x)] for d,x in cs],fusion_common_unit=str(fu),fusion_integer_coefficients=odd,
        fusion_independent_single_CZ=all(x%2 for x in odd))
def ensemble(coeff):
    import numpy as np
    from itertools import product
    p=1009;labels=list(product(range(4),repeat=2))[1:];ix={a:i for i,a in enumerate(labels)}
    def mul(a,b):
        if a==0:return b,1
        if b==0:return a,1
        if a==b:return 0,1
        return 6-a-b,1j if (a,b) in [(1,2),(2,3),(3,1)] else -1j
    def br(a,b):
        x,s=mul(a[0],b[0]);y,t=mul(a[1],b[1]);return (x,y),int((s*t).imag)
    N=len(coeff);gens=[]
    for a in [(1,0),(2,0),(0,1),(0,2),(3,3)]:
        v=np.zeros((N,15),dtype=np.int64);v[:,ix[a]]=coeff if a==(3,3) else 1;gens.append(v)
    B={};queue=[]
    def add(v):
        v=v.ravel().copy()%p
        for i,w in B.items():v=(v-v[i]*w)%p
        ids=np.flatnonzero(v)
        if len(ids):
            i=int(ids[0]);v=v*pow(int(v[i]),-1,p)%p;B[i]=v;queue.append(v.reshape(N,15))
    for v in gens:add(v)
    for a in queue:
        for b in gens:
            j=int(np.flatnonzero(b.sum(0))[0]);out=np.zeros_like(a)
            for i,l in enumerate(labels):
                lab,s=br(l,labels[j])
                if s:out[:,ix[lab]]+=s*a[:,i]*b[:,j]
            add(out)
    return len(B)
def composite(coeff,odd_time,even_time):
    import numpy as np
    I=np.eye(4);Z=np.diag([1,-1]);X=np.array([[0,1],[1,0]])
    XA=np.kron(X,np.eye(2));ZZ=np.kron(Z,Z)
    goal=(I-1j*ZZ)/np.sqrt(2);rows=[]
    for c in coeff:
        U=lambda t:np.cos(c*t)*I-1j*np.sin(c*t)*ZZ
        B=(I-1j*XA)/np.sqrt(2);F0=U(pi/2);R=F0@B@F0.conj().T@B.conj().T
        assert np.allclose(R,1j*XA if c%2 else I)
        t=odd_time/2;s=even_time/2
        A=U(t)@R@U(-t)@R.conj().T
        E=U(s)@R@U(s)@R.conj().T
        V=A@E;target=goal if c else I
        phase=np.trace(target.conj().T@V)/4
        assert abs(abs(phase)-1)<1e-12
        err=float(np.linalg.norm(V-phase*target))
        assert err<1e-12
        rows.append(dict(integer_coefficient=c,target='ZZ(pi/4)' if c else 'identity',spectator_phase=[float(phase.real),float(phase.imag)],residual=err))
    return dict(normalized_odd_total_time=odd_time,normalized_even_total_time=even_time,integer_generator_pulses=12,local_quarter_X_pulses=8,sectors=rows)
if __name__=='__main__':
    import json
    a=[analyze(6),analyze(8)]
    for x in a:x['ensemble_lie_dimension']=ensemble(x['fusion_integer_coefficients'])
    assert [x['ensemble_lie_dimension'] for x in a]==[45,66]
    a[0]['composite']=composite(a[0]['fusion_integer_coefficients'],pi/4,-pi/8)
    a[1]['composite']=composite(a[1]['fusion_integer_coefficients'],-pi/4,-pi/8)
    print(json.dumps(a,indent=2,default=int))
