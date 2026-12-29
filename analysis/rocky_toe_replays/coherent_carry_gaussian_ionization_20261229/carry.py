"""Exact carry-cocycle obstruction and coherent correction for the entire cyclic code."""
from itertools import product
from collections import Counter
import numpy as np,json

def root(n):
    return next(r for r in range(1,n,3) if (r*r+2)%n==0)
def word(u,v,a,j,n):return tuple((a*x+j*y)%n for x,y in zip(u,v))

def lift_census(n):
    # g_1(0)=g_2(0)=0 wlog (subtract constants and absorb into g_3).
    # Optimize each of the three independent g_3 labels exactly.
    vals=[(0,a,b) for a,b in product(range(1,n,3),range(2,n,3))]
    hist=Counter();best=(-1,None)
    for a,b in product(vals,repeat=2):
        choices=[]
        for c in range(3):
            h=Counter((-a[i]-b[(-c-i)%3])%n for i in range(3))
            choices.append(h.most_common(1)[0])
        score=sum(v for _,v in choices)
        hist[score]+=1
        if score>best[0]:best=(score,[a,b,[v for v,_ in choices]])
    assert best[0]==7
    return dict(n=n,normalized_first_two_profile_pairs=len(vals)**2,optimized_success_histogram=dict(sorted(hist.items())),best=best)

def check_full(n):
    m=n//3;r=root(n);u=(1,1,r);v=(1,-1,0);inv2=pow(2,-1,n)
    assert sum(x*x for x in u)%n==0
    # Local Fourier digits followed by a controlled low-ring Z.
    # Compute h=t1-t2 into one clean qutrit; t inferred locally.
    records=list(product(range(3),repeat=3))
    corrections={}
    for ts in records:
        h=(ts[0]-ts[1])%3
        common=ts[2]
        if sum(ts)%3!=0:continue
        target=[common*u[i]+h*inv2*v[i] for i in range(3)]
        d=[target[i]-ts[i]*u[i] for i in range(3)]
        assert all(x%3==0 for x in d)
        assert sum(x*y for x,y in zip(target,u))%n==0
        assert (sum(x*y for x,y in zip(target,v))-h)%n==0
        for i in range(3):
            # No second message needed: each site knows h and its own label.
            tc=(ts[i]-h*2*v[i])%3
            assert tc==common
            assert (tc*u[i]+h*inv2*v[i]-ts[i]*u[i])//3==d[i]//3
        corrections[ts]=[x//3 for x in d]
    phase=np.exp(2j*np.pi*np.arange(n)/n)
    res=0;checks=0;phasechecks=0
    for j,h in product(range(m),range(3)):
        # Actual amplitudes, before/after local Fourier digits, retaining every carry outcome.
        # Dictionary maps (low coordinates, high labels) to complex amplitude.
        out={}
        for a,B in product(range(n),range(3)):
            jj=j+m*B;x=word(u,v,a,jj,n);low=tuple(y%m for y in x)
            for ts in records:
                exponent=(-h*jj+sum(t*ui*xx for t,ui,xx in zip(ts,u,x)))%n
                key=(low,ts)
                out[key]=out.get(key,0)+phase[exponent]/(3*np.sqrt(3)*np.sqrt(3*n))
        target={}
        for a,t in product(range(m),range(3)):
            low=word(u,v,a,j,m);ts=((t+2*h)%3,(t-2*h)%3,t)
            target[(low,ts)]=1/np.sqrt(3*m)
        for key,val in out.items():
            low,ts=key
            if ts in corrections:
                delta=corrections[ts]
                val*=phase[(3*sum(x*y for x,y in zip(delta,low)))%n]
            err=abs(val-target.get(key,0));res=max(res,float(err));checks+=1
        assert set(target)<=set(out)
        for a,ts in product(range(m),corrections):
            hh=(ts[0]-ts[1])%3
            if hh!=h:continue
            low=word(u,v,a,j,m)
            lift=[ts[i]*u[i]+3*corrections[ts][i] for i in range(3)]
            assert (sum(x*y for x,y in zip(lift,word(u,v,a,j,n)))-h*j)%n==0
            phasechecks+=1
    assert res<1e-12
    return dict(n=n,m=m,HenselRoot=r,logicalBasis=n,lowHighAmplitudeChecks=checks,phaseChecks=phasechecks,maxAmplitudeError=res)

if __name__=='__main__':
    print(json.dumps(dict(census=[lift_census(n) for n in (9,27,81)],full=[check_full(n) for n in (9,27,81)]),indent=2))
