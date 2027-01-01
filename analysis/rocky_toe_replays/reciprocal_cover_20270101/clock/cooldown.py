"""Finite cooldown history q-Pascal, Fibonacci paths, Rogers-Ramanujan and TL controls."""
from pathlib import Path
import json,math
from fractions import Fraction
from functools import lru_cache
from collections import defaultdict
import numpy as np
P=Path(__file__).resolve().parent

@lru_cache(None)
def gaussian(n,k,q):
    if k<0 or k>n:return Fraction(0)
    if k==0 or k==n:return Fraction(1)
    return gaussian(n-1,k-1,q)+q**k*gaussian(n-1,k,q)

def legal(n):
    w=[()]
    for _ in range(n):
        w=[p+(b,) for p in w for b in (0,1) if not(p and p[-1] and b)]
    return w

def finite():
    checks=0;total=0;rows=[]
    a,b=1,2
    for M in range(1,19):
        words=legal(M)
        assert len(words)==b
        a,b=b,a+b
        total+=len(words)
        counts=defaultdict(int)
        for w in words:
            counts[sum(w),sum((i+1)*v for i,v in enumerate(w))]+=1
        for q in (Fraction(1,5),Fraction(1,3),Fraction(1,2),Fraction(2,3),Fraction(4,5),Fraction(1)):
            for k in range((M+1)//2+1):
                observed=sum(n*q**h for (kk,h),n in counts.items() if kk==k)
                expected=q**(k*k)*gaussian(M-k+1,k,q)
                assert observed==expected;checks+=1
        rows.append(dict(M=M,paths=len(words),last_ratio=len(words)/len(legal(M-1))))
    return dict(binary_paths_examined=total,rational_q_pascal_comparisons=checks,rows=rows)

def polynomial(maxW):
    # No consecutive selected stage is counted by a two-state propagation.
    a=[1]+[0]*maxW # last stage zero
    b=[0]*(maxW+1)
    for m in range(1,maxW+1):
        a,b=[x+y for x,y in zip(a,b)],[0]*m+a[:maxW+1-m]
    cooldown=[x+y for x,y in zip(a,b)]
    # Independent product from modes congruent 1,4 mod5.
    rr=[1]+[0]*maxW
    for m in range(1,maxW+1):
        if m%5 in (1,4):
            for k in range(m,maxW+1):rr[k]+=rr[k-m]
    assert rr==cooldown
    return dict(maxW=maxW,coefficient_comparisons=maxW+1,coefficients_through32=rr[:33],p_at_max=rr[-1])

def asympt():
    rows=[]
    for eps in (.5,.2,.1,.05,.02,.01,.005,.002):
        N=math.ceil(45/eps)
        ratio=1.;logz=0.;prod=0.;logbos=0.
        for m in range(1,N+1):
            ratio=1+math.exp(-eps*m)/ratio
            logz+=math.log(ratio)
            den=-math.expm1(-eps*m)
            logbos-=math.log(den)
            if m%5 in (1,4):prod-=math.log(den)
        assert abs(logz-prod)<3e-10
        rows.append(dict(epsilon=eps,last_stage=N,scaled_logZ=eps*logz,
                         rr_logZ_error=abs(logz-prod),
                         scaled_log_accept=eps*(logz-logbos)))
    assert abs(rows[-1]['scaled_logZ']-math.pi**2/15)<.002
    assert abs(rows[-1]['scaled_log_accept']+math.pi**2/10)<.01
    return dict(rows=rows,limit_scaled_logZ=math.pi**2/15,limit_scaled_log_accept=-math.pi**2/10)

def tl():
    phi=(1+math.sqrt(5))/2;v=np.array([phi,1]);u=np.exp(3j*math.pi/5)
    rows=[];tot=0
    for n in range(3,12):
        words=legal(n);D=len(words);lookup={p:i for i,p in enumerate(words)}
        E=[]
        for i in range(1,n-1):
            M=np.zeros((D,D))
            for a,p in enumerate(words):
                if p[i-1]!=p[i+1]:continue
                for x in (0,1):
                    if x and p[i-1]:continue
                    r=p[:i]+(x,)+p[i+1:]
                    M[lookup[r],a]=math.sqrt(v[x]*v[p[i]])/v[p[i-1]]
            E.append(M)
        I=np.eye(D)
        R=[I+(u-1)*x/phi for x in E]
        hermitian=max(np.max(np.abs(x-x.T)) for x in E)
        square=max(np.max(np.abs(x@x-phi*x)) for x in E)
        unitary=max(np.max(np.abs(r.conj().T@r-I)) for r in R)
        adj=0.;comm=0.;braid=0.
        for i in range(len(E)):
            for j in range(i+1,len(E)):
                if j==i+1:
                    adj=max(adj,np.max(np.abs(E[i]@E[j]@E[i]-E[i])),np.max(np.abs(E[j]@E[i]@E[j]-E[j])))
                    braid=max(braid,np.max(np.abs(R[i]@R[j]@R[i]-R[j]@R[i]@R[j])))
                else:comm=max(comm,np.max(np.abs(E[i]@E[j]-E[j]@E[i])))
                tot+=1
        weight=np.array([sum((i+1)*x for i,x in enumerate(w))for w in words])
        nonconservation=max(np.max(np.abs((weight[:,None]-weight[None,:])*e/phi))for e in E)
        # largest off-diagonal cost factor at site n-2 (weight n-1)
        assert math.isclose(nonconservation,(n-1)*phi**(-1.5),rel_tol=1e-12)
        assert max(hermitian,square,unitary,adj,comm,braid)<3e-13
        rows.append(dict(n=n,basis_paths=D,projectors=len(E),hermitian=hermitian,square=square,
                         adjacent=adj,distant=comm,braid=braid,unitary=unitary,
                         max_weighted_clock_commutator_entry=nonconservation))
    return dict(phi=phi,lambda_overlap=1/phi**2,phase_angle=3*math.pi/5,pair_checks=tot,rows=rows)

def main():
    out=dict(finite=finite(),coefficients=polynomial(120),asymptotic=asympt(),temperley_lieb=tl())
    (P/'cooldown.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(finite_checks=out['finite']['rational_q_pascal_comparisons'],
        coefficients=out['coefficients'],asymptotic=out['asymptotic']['rows'][-1],
        tl=out['temperley_lieb']['rows'][-1]),indent=2))
if __name__=='__main__':main()
