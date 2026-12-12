"""Exact two-generator E8 echoes, E6 one-baryon hopping, and promised geometry degree."""
import numpy as np
from itertools import product,combinations
from math import pi
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from random import Random
import json

def echo():
    I=np.eye(4);ZZ=np.diag([1,-1,-1,1]);XA=np.kron([[0,1],[1,0]],np.eye(2));B=(I-1j*XA)/np.sqrt(2)
    out=[]
    for c,s in zip([30,15,6,-1,0],[1575,-900,603,428,-450]):
        C=lambda t:np.diag(np.exp(-1j*c*t*np.diag(ZZ)))
        S=lambda t:np.diag(np.exp(-1j*s*t*np.diag(ZZ)))
        def R(U):return U(pi/2)@B@U(-pi/2)@B.conj().T
        rc,rs=R(C),R(S);r=rc@rs
        assert np.allclose(r,I if c%2==s%2==0 else 1j*XA)
        def odd(U,R,t):return U(t)@R@U(-t)@R.conj().T
        t=-pi/3600;dark=S(t)@r@S(t)@r.conj().T
        V=odd(C,rc,-pi/8)@odd(S,rs,-pi/8)@dark
        goal=np.diag(np.exp(-1j*pi/4*np.diag(ZZ)));phase=np.trace(goal.conj().T@V)/4
        assert abs(abs(phase)-1)<1e-12
        out.append(float(np.linalg.norm(V-phase*goal)))
    return dict(errors=out,normalized_Ising_pulses=22,local_quarter_turns=16,prior_pulses=258,prior_local=204,
        scope='new rest-singlet/adjoint encoding; both projected swap and Casimir Ising controls, no leakage model')

def baryon():
    # Three distinguishable fundamental endpoints, unique cubic singlet.
    # Use x1 as translation anchor; relative a=x2-x1,b=x3-x1.
    # x1 hop carries center-of-mass translation phase, x2,x3 do not.
    R=12;pts=list(product(range(-R,R+1),repeat=2));ix={x:i for i,x in enumerate(pts)}
    diag=[max(0,a,b)-min(0,a,b) for a,b in pts];scan=[]
    for t in (.015,.03,.06,.12):
        vals=[]
        for k in np.linspace(0,pi,7):
            rr=list(range(len(pts)));cc=rr.copy();vv=list(map(complex,diag))
            for j,(a,b) in enumerate(pts):
                for da,db,z in [(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(-1,-1,np.exp(1j*k)),(1,1,np.exp(-1j*k))]:
                    if (a+da,b+db) in ix:rr.append(ix[a+da,b+db]);cc.append(j);vv.append(-t*z)
            H=coo_matrix((vv,(rr,cc)),shape=(len(pts),len(pts))).tocsr()
            assert np.linalg.norm((H-H.conj().T).data)<1e-12
            E=eigsh(H,k=1,which='SA',tol=1e-11,return_eigenvectors=False)[0]
            vals.append(float(E))
        bw=vals[-1]-vals[0];assert abs(bw-24*t**3)<500*t**4
        scan.append(dict(t=t,bandwidth=bw,leading=24*t**3,energies=vals))
    return dict(relative_cutoff=R,dimensions=len(pts),dispersion='-6t^2/sigma -12t^3 cos(k)/sigma^2 + O(t^4)',baryon_hopping='6t^3/sigma^2',meson_hopping='2t^2/sigma',scan=scan)

def geometry():
    P=[v for v in product(range(3),repeat=4) if next((i for i in v if i),0)==1];assert len(P)==40
    sym=lambda a,b:sum(a[i]*b[i+2]-a[i+2]*b[i] for i in range(2))%3
    L=set()
    for i,j in combinations(range(40),2):
        if sym(P[i],P[j]):continue
        line=[]
        for k,v in enumerate(P):
            if any(tuple((a*x+b*y)%3 for x,y in zip(P[i],P[j]))==v for a,b in product(range(3),repeat=2)):line.append(k)
        L.add(sum(1<<k for k in line))
    assert len(L)==40 and all(x.bit_count()==4 for x in L)
    for a in combinations(range(40),4):
        assert (sum(1<<i for i in a) in L)==all(sym(P[i],P[j])==0 for i,j in combinations(a,2))
    rng=Random(12)
    def witness(code,n,w):
        x=min(code);a=[i for i in range(n) if x>>i&1];other=[i for i in range(n) if not x>>i&1]
        for _ in range(10000):
            b=rng.sample(other,w);cnt=0
            for z in product((0,1),repeat=w):
                y=sum(1<<(b[j] if z[j] else a[j]) for j in range(w));cnt+=y in code
            if cnt%2:return dict(pairs=list(zip(a,b)),marked_count=cnt,cube_size=2**w,min_degree=w)
        raise AssertionError('no cube witness')
    g=sum(1<<i for i in (0,2,4,5,6,10,11));C={0}
    for j in range(12):
        v=g<<j;v|=(v.bit_count()%2)<<23;C|={x^v for x in C}
    O={x for x in C if x.bit_count()==8}
    return dict(W33=witness(L,40,4),Golay=witness(O,24,8),W33_points=P,W33_lines=sorted(L),W33_oracle_CNOT=40*26,
        Golay_oracle_CNOT=290,proof='sum over disjoint-pair cube annihilates all degree<w monomials; degree w upper bound sum of marked supports')
def exact_series():
    from collections import defaultdict
    from fractions import Fraction as F
    def perturb(m,sign,order=8):
        o=(0,)*(m-1)
        def T(v):
            w=defaultdict(F)
            for a,x in v.items():
                for s in (-1,1):
                    w[tuple(z-s for z in a)]-=sign*x
                    for j in range(m-1):
                        b=list(a);b[j]+=s;w[tuple(b)]-=x
            return {k:x for k,x in w.items() if x}
        ps=[{o:F(1)}];es=[F(0)]
        for j in range(1,order+1):
            v=T(ps[-1]);es.append(v.get(o,F(0)))
            rhs=defaultdict(F,{k:-x for k,x in v.items()})
            for k in range(1,j+1):
                for a,x in ps[j-k].items():rhs[a]+=es[k]*x
            assert not rhs[o]
            ps.append({a:x/(max((0,)+a)-min((0,)+a)) for a,x in rhs.items() if a!=o and x})
        return es
    out={}
    for m in (2,3):
        a,b=perturb(m,1),perturb(m,-1);bw=[y-x for x,y in zip(a,b)]
        assert bw==({2:[0,0,8,0,-48,0,F(1856,3),0,F(-90976,9)],3:[0,0,0,24,0,-192,0,-84,0]}[m])
        out[str(m)]=dict(E0=list(map(str,a)),Epi=list(map(str,b)),bandwidth=list(map(str,bw)))
    return out
if __name__=='__main__':print(json.dumps(dict(echo=echo(),baryon=baryon(),geometry=geometry(),exact_series=exact_series()),indent=2))
