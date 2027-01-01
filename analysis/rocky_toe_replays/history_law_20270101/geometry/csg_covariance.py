"""Exact classical sequential growth, uniform-thinning and inherited-clock covariance."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import json,math
import sympy as s

def growth(N,t,normalize=True):
    dist={():Fraction(1) if normalize else s.Integer(1)}
    for n in range(N):
        Z=sum(comb(n,k)*t[k] for k in range(min(n,len(t)-1)+1))
        D=defaultdict(lambda:Fraction(0) if normalize else s.Integer(0))
        for P,q in dist.items():
            for k in range(min(n,len(t)-1)+1):
                if not t[k]:continue
                for A in combinations(range(n),k):
                    p=0
                    for i in A:p|=P[i]|1<<i
                    D[P+(p,)]+=q*t[k]/Z if normalize else q*t[k]
        dist=dict(D)
    return dist

def induce(P,A):
    return tuple(sum(1<<i for i,x in enumerate(A[:j]) if (P[y]>>x)&1) for j,y in enumerate(A))
def equivalents(P):
    n=len(P)
    for k in range(n-1):
        if (P[k+1]>>k)&1:continue
        A=list(range(n));A[k],A[k+1]=A[k+1],A[k];yield induce(P,A)
def check(D):
    diff=[];tests=0
    for P,p in D.items():
        for Q in equivalents(P):
            tests+=1
            if p!=D.get(Q,0):diff.append((P,Q,p,D.get(Q,0)))
    return tests,diff
def sample(D,N,m,normalize=True):
    O=defaultdict(lambda:Fraction(0) if normalize else s.Integer(0))
    for P,p in D.items():
        for A in combinations(range(N),m):O[induce(P,A)]+=p/comb(N,m) if normalize else p
    return dict(O)
def symm(O):
    T=dict(O);unseen=set(O)
    while unseen:
        Q=unseen.pop();group={Q};fr=[Q]
        while fr:
            P=fr.pop()
            for R in equivalents(P):
                if R not in group:group.add(R);fr.append(R)
        total=sum(O.get(P,Fraction(0)) for P in group)/len(group)
        for P in group:T[P]=total;unseen.discard(P)
    return T

def exact_controls():
    cases=[]
    for t in [(1,1),(1,2,1),(1,1,1,1),(1,0,1),(1,1,2)]:
      for N in (4,5,6):
        D=growth(N,t);tests,diff=check(D);assert not diff and sum(D.values())==1
        for m in range(3,N):
            O=sample(D,N,m);ct,d=check(O)
            assert d and sum(O.values())==1
            S=symm(O);c2,d2=check(S);assert not d2
            # Prefix consistency of relabeled observation m=3 vs uniform m=2.
            P2=sample(D,N,2)
            pref=sum(v for x,v in S.items() if x[1]==1)
            row=dict(t=t,N=N,observed=m,micro_natural_orders=len(D),mic_cov_checks=tests,obs_natural_orders=len(O),obs_cov_checks=ct,obs_cov_failures=len(d),
                     witness=[list(d[0][0]),list(d[0][1]),str(d[0][2]),str(d[0][3])],regauged_prefix_two_chain=str(pref),
                     uniform_two_chain=str(P2[(0,1)]),prefix_discrepancy=str(pref-P2[(0,1)]))
            cases.append(row)
    # Concrete minimal witness plus regauged prefix mismatch.
    w=next(r for r in cases if r['t']==(1,1) and r['N']==4 and r['observed']==3)
    assert w['witness'][2:]==['1/6','5/32'] and w['prefix_discrepancy']=='5/96'
    return cases

def symbolic():
    a,b,c=s.symbols('a b c', nonnegative=True);t=(1,a,b,c)
    O=sample(growth(4,t,False),4,3,False)
    x=s.factor(O[(0,0,1)]-O[(0,0,2)])
    y=s.factor(O[(0,0,2)]-O[(0,1,0)])
    assert s.expand(x-a*(a+b))==0 and s.expand(y-(b-a*a))==0
    rows=[]
    for r in range(2,16):
        # only first two nonempty birth stages; all earlier t_k=0
        aa=2;bb=3
        t=(1,)+(0,)*(r-1)+(aa,bb);N=r+2
        O=sample(growth(N,t),N,N-1)
        Z=(1+aa)*(1+(r+1)*aa+bb)
        A=(0,)*r+(((1<<r)-1)^1,) # final high; singleton first
        C=(0,)*(r-1)+((1<<(r-1))-1,0) # second-last high; singleton final
        assert O[A]==Fraction((r+1)*aa,N*Z)
        assert O[C]==Fraction(r*aa,N*Z)
        rows.append(dict(first_nonzero_arity=r,prob_A=str(O[A]),prob_C=str(O[C]),difference=str(O[A]-O[C])))
    return dict(binary_polynomial_witness=[str(x),str(y)],common_denominator="4*(1+a)*(1+2*a+b)*(1+3*a+3*b+c)",first_nonzero_controls=rows)

def streaming():
    # For a random recursive forest with t=(1,1), the retained event positions i<j<k
    # conditional relation probabilities are explicit. Check all triples in N=6.
    D=growth(6,(1,1));tests=0
    for i,j,k in combinations(range(6),3):
        A=B=C=Fraction(0)
        for P,q in D.items():
            I=induce(P,(i,j,k))
            if I==(0,0,1):A+=q
            if I==(0,0,2):B+=q
            if I==(0,1,0):C+=q
        assert A==Fraction(i+1,(i+2)*(i+3)) and B==Fraction(i+1,(i+2)*(j+2)) and C==A
        tests+=1
    rows=[]
    # Independent geometric waiting times for i and gap. Tail bound from
    # truncating each geometric at 1000; omitted probability <=2*(1-p)^1000.
    for p in (.05,.1,.25,.5,.75,.9,.99,1.):
        a=b=0.
        for i in range(1000):
            wei=p*(1-p)**i
            a+=wei*(i+1)/((i+2)*(i+3))
            for g in range(1,1001):
                b+=wei*p*(1-p)**(g-1)*(i+1)/((i+2)*(i+g+2))
        tail=2*(1-p)**1000
        assert a>=b-1e-12 and (p==1 or a>b)
        rows.append(dict(retention=p,prob_A=a,prob_B=b,difference=a-b,regauged_prefix_discrepancy=(b-a)/3,absolute_tail_bound_float=tail,log10_absolute_tail_bound=(math.log10(2)+1000*math.log10(1-p) if p<1 else None)))
    return dict(conditional_triple_checks=tests,actual_retained_stream=rows)

if __name__=='__main__':
    out=dict(exact=exact_controls(),symbolic=symbolic(),streaming=streaming())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(out['exact']),out['symbolic']['binary_polynomial_witness'],out['streaming']['conditional_triple_checks'])
