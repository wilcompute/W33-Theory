"""Exact pair-resolved block encoding of four-carrier E8 total-Casimir filter."""
from fractions import Fraction as F
from math import sqrt,acos,ceil,pi
from itertools import product
import numpy as np
import json

def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        if x:
            for j,y in enumerate(q):
                if y:r[i+j]+=x*y
    return r
def cosk(x,k):
    a,b=F(1),x
    for _ in range(k):a,b=b,2*x*b-a
    return a
def run():
    cs=[F(1),F(1,2),F(1,5),F(-1,30),F(0)]
    b=[(F(1,4)-c)/F(3,4) for c in cs]
    assert b==[F(-1),F(-1,3),F(1,15),F(17,45),F(1,3)]
    # Pair phase estimation: one normalized split Casimir with values c.
    k=[int(30*c) for c in cs]
    m=next(m for m in range(5,100) if len({x%m for x in k})==5)
    assert m==11
    for x,y in product(k,repeat=2):
        q=sum(np.exp(2j*pi*(x-y)*j/m) for j in range(m))/m
        assert abs(q-(x==y))<1e-12
    for x in b:
        a=float(x);U=np.array([[a,sqrt(max(0,1-a*a))],[sqrt(max(0,1-a*a)),-a]])
        assert np.linalg.norm(U@U-np.eye(2))<1e-14
    # A = average of six pair block encodings = (C_total-30)/270.
    shifts=[-30,18,30,32,42,50,60,63,66,68,70,75,82,84,90,94,96,98,102]
    A=sorted({F(abs(s),270) for s in shifts})
    # Signal W=reflection times Hermitian block encoding; z=-W².
    # Interior phase cos(phi)=1-2a². Positive exact annihilating factors
    # (z^(2m)+1-2 cos(m phi) z^m)/(2-2 cos(m phi)).
    factors=[];p=[F(1)]
    for a in A:
        x=1-2*a*a;j=next(j for j in range(1,100) if cosk(x,j)<=0)
        c=cosk(x,j);q=[F(0)]*(2*j+1);q[0]=q[-1]=1/(2-2*c);q[j]=-2*c/(2-2*c)
        assert min(q)>=0 and sum(q)==1
        factors.append((a,j,c,q));p=mul(p,q)
    assert min(p)>=0 and sum(p)==1
    def amp(a,j,c):
        return abs(cosk(1-2*a*a,j)-c)/(1-c)
    assert all(any(amp(a,j,c)==0 for _,j,c,_ in factors) for a in A)
    # Approximate filter: greedy maximize worst remaining suppression per degree.
    rem=factors.copy();selected=[];amps=[F(1)]*len(A);degree=0;history=[]
    while max(amps)>F(1,100000):
        def test(f):
            a,j,c,q=f;return [x*amp(v,j,c) for x,v in zip(amps,A)]
        f=min(rem,key=lambda f:float(max(test(f)))**(1/(2*f[1])))
        amps=test(f);rem.remove(f);selected.append(f);degree+=2*f[1]
        history.append(dict(root=str(f[0]),degree=degree,max_amplitude=float(max(amps))))
    # Direct joint reflection: two LCU tests, phase on both ancilla zero, reverse.
    # Each forward SELECT z^j uses 2*degree controlled W; total 8*degree.
    def costs(deg,outer):
        w=8*deg*outer
        return dict(degree=deg,outer_global_reflections=outer,controlled_pair_selects=w,
            controlled_pair_Casimir_calls_upper=8*w,controlled_pair_Casimir_absolute_time_over_pi=str(F(1800*w,11)),
            lcu_scratch_each=deg.bit_length(),pair_phase_scratch=4,pair_label_scratch=3,signal_scratch=1)
    # Optimize symmetric nonnegative LCU coefficients via LP. For half-degree
    # d, P(z)=z^d (w0+sum_{j>=1} wj (z^j+z^-j)/2).
    # Exact rational certification: round free coefficients and solve
    # the remaining 19x19 rational system; require all weights positive.
    from scipy.optimize import linprog
    from scipy.linalg import qr
    import sympy as sp
    def cosine_matrix(d):
        return [[F(1)]*(d+1)]+[[cosk(1-2*a*a,j) for j in range(d+1)] for a in A]
    d=56;C=cosine_matrix(d);Cf=np.array(C,float);rhs=np.r_[1.,np.zeros(len(A))]
    lp=linprog(np.r_[np.zeros(d+1),-1.],A_eq=np.c_[Cf,np.zeros(len(C))],b_eq=rhs,
        A_ub=np.c_[-np.eye(d+1),np.ones(d+1)],b_ub=np.zeros(d+1),bounds=(0,None),method='highs')
    assert lp.success and lp.x[-1]>1e-6
    _,_,pv=qr(Cf,pivoting=True);piv=list(map(int,pv[:len(C)]));free=sorted(set(range(d+1))-set(piv))
    w=[F(round(float(x)*10**12),10**12) for x in lp.x[:-1]]
    mat=sp.Matrix([[sp.Rational(row[i]) for i in piv] for row in C])
    y=sp.Matrix([sp.Rational(F(j==0)-sum(row[i]*w[i] for i in free)) for j,row in enumerate(C)])
    sol=mat.inv(method='DM')*y
    for i,v in zip(piv,sol):w[i]=F(int(v.p),int(v.q))
    assert min(w)>0 and all(sum(x*y for x,y in zip(row,w))==int(j==0) for j,row in enumerate(C))
    # Store compact exact recipe rather than enormous rational numerators.
    opt_exact=costs(2*d,176);opt_exact.update(min_weight=float(min(w)),pivot_columns=piv,free_weights={str(i):str(w[i]) for i in free})
    d=46;C=cosine_matrix(d);Cf=np.array(C[1:],float)
    lp=linprog(np.r_[np.zeros(d+1),1.],A_eq=[np.r_[np.ones(d+1),0.]],b_eq=[1.],
        A_ub=np.c_[np.vstack([Cf,-Cf]),-np.ones(2*len(A))],b_ub=np.zeros(2*len(A)),bounds=(0,None),method='highs')
    assert lp.success
    w=[F(round(float(x)*10**12),10**12) for x in lp.x[:-1]]
    assert min(w)>=0;w=[x/sum(w) for x in w]
    eta=max(abs(sum(x*y for x,y in zip(row,w))) for row in C[1:])
    assert eta<F(27,10**6)
    opt_approx=costs(2*d,80);opt_approx.update(weights=list(map(str,w)),max_amplitude=str(eta),max_amplitude_float=float(eta),
        full_CZ_error_bound=.004228008291+160*float(eta))
    assert opt_approx['full_CZ_error_bound']<.01
    return dict(optimized_exact=opt_exact,optimized_approximate=opt_approx,pair_casimir_values=list(map(str,cs)),pair_block_values=list(map(str,b)),pair_modulus=m,
        total_shift_scale=270,minimum_signal_gap='1/15',unique_interior_magnitudes=len(A),
        exact_factors=[dict(a=str(a),m=j,cos_mphi=str(c)) for a,j,c,q in factors],
        exact=costs(len(p)-1,176),approximate=costs(degree,80),greedy=history,
        approximate_reflection_error_bound=float(2*max(amps)),approximate_CZ_error_bound=.004228008291+80*2*float(max(amps)),
        scope='exact ideal pair Casimir evolutions, controlled permutations, state prep and rotations; no full 248^8 simulation, gate-level fault tolerance, or wall-clock speed claim')
if __name__=='__main__':print(json.dumps(run(),indent=2))
