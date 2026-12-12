"""Optimal occupation erasure recovery: sparse primal/dual certificate."""
import numpy as np
from math import comb

def comps(n,q):
    if q==1:
        yield (n,); return
    for x in range(n+1):
        for k in comps(n-x,q-1): yield (x,)+k

def problem(q,m,s,t):
    N=q*m+s; vs={}; ks=[]; vi=[]; ki=[]; u=[]
    for k in comps(t,q):
        idx=len(ks); active=False
        for a in range(q):
            n=[m+s*(j==a) for j in range(q)]
            if any(x>y for x,y in zip(k,n)): continue
            p=np.prod([float(comb(y,x)) for x,y in zip(k,n)])/comb(N,t)
            v=tuple(y-x for x,y in zip(k,n))
            vi.append(vs.setdefault(v,len(vs))); ki.append(idx); u.append(np.sqrt(p)); active=True
        if active: ks.append(k)
    return np.array(vi),np.array(ki),np.array(u),len(vs),len(ks)

def solve(q,m,s,t,maxit=20000,tol=1e-10):
    v,k,u,nv,nk=problem(q,m,s,t)
    x=1/np.sqrt(np.bincount(v,minlength=nv)[v]); low=0.; upper=1.
    for i in range(maxit):
        S=np.bincount(k,u*x,minlength=nk)
        low0=np.dot(S,S)/q**2
        assert low0>=low-1e-12
        low=low0
        w=u*S[k]
        lam=np.sqrt(np.bincount(v,w*w,minlength=nv))
        ratios=np.bincount(k,u*u/lam[v],minlength=nk)
        upper0=np.sum(lam)*max(ratios)/q**2
        upper=min(upper,upper0)
        if upper-low<tol: break
        x=w/lam[v]
    a=np.bincount(k,u,minlength=nk)
    genie=np.dot(a,a)/q**2
    assert low<=upper+1e-12 and upper-low<tol+1e-12
    return dict(q=q,m=m,s=s,t=t,lower=float(low),upper=float(upper),genie=float(genie),iterations=i+1,survivors=nv,branches=nk,ambiguous=int(np.sum(np.bincount(v)>1)))

def main():
    rows=[]
    for q in (2,3,4):
        for m in (0,1,3):
            for s in (1,2,3):
                a=[solve(q,m,s,t,tol=1e-9) for t in range(q*m+s+1)]
                assert all(x['lower']>=y['lower']-1e-7 for x,y in zip(a,a[1:]))
                assert abs(a[0]['lower']-1)<1e-9 and abs(a[-1]['lower']-1/q**2)<1e-9
                rows+=a
    example=[solve(3,4,3,t) for t in range(16)]
    return dict(sweep_count=len(rows),max_gap=max(x['upper']-x['lower'] for x in rows),max_iterations=max(x['iterations'] for x in rows),example=example,all_cases=rows)

if __name__=='__main__':
    import json
    print(json.dumps(main(),indent=2))
