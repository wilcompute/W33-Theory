"""Schlaefli cancellation: finite frame twist produces curvature without a harmonic Regge mode."""
import itertools as it
import json,math
from pathlib import Path
from collections import defaultdict
import mpmath as mp
import sympy as s
mp.mp.dps=60

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return [x-y for x,y in zip(a,b)]
def regge(v,T,h):
    points=[list(map(mp.mpf,p))+[mp.mpf(z)] for p,z in zip(v,h)]
    incidence=defaultdict(list)
    for j,t in enumerate(T):
        for e in it.combinations(t,2):incidence[e].append(j)
    F={f for t in T for f in it.combinations(t,3)}
    boundary={e for f in F if sum(set(f)<=set(t) for t in T)==1 for e in it.combinations(f,2)}
    S=mp.mpf(0);D=[]
    for e,ts in sorted(incidence.items()):
        a,b=e;edge=sub(points[b],points[a]);l=mp.sqrt(dot(edge,edge));dihed=[]
        for j in ts:
            c,d=sorted(set(T[j])-set(e));u=sub(points[c],points[a]);w=sub(points[d],points[a])
            u=sub(u,[x*dot(u,edge)/l**2 for x in edge]);w=sub(w,[x*dot(w,edge)/l**2 for x in edge])
            dihed.append(mp.acos(dot(u,w)/mp.sqrt(dot(u,u)*dot(w,w))))
        theta=(mp.pi if e in boundary else 2*mp.pi)-sum(dihed)
        S+=l*theta
        if e not in boundary:D.append((e,l,theta))
    return S,D

def check(v,T,phi,tag):
    S0,_=regge(v,T,[0]*len(v));rows=[]
    for z in ('0.1','0.03','0.01','0.003','0.001'):
        lam=mp.mpf(z);S,D=regge(v,T,[lam*x for x in phi])
        # Exact Schlaefli prediction for derivative w.r.t. λ (boundary length fixed).
        pred=sum(th*lam*(phi[b]-phi[a])**2/l for (a,b),l,th in D)
        num=mp.diff(lambda x:regge(v,T,[x*y for y in phi])[0],lam)
        assert abs(num-pred)<mp.mpf('1e-47')
        rows.append(dict(height=float(lam),action_change=float(S-S0),curvature_per_height_squared=float(max(abs(row[2]) for row in D)/lam**2),action_per_height_fourth=float((S-S0)/lam**4),derivative_check_error=float(abs(num-pred))))
    # Compute quartic coefficient from leading curvature at very small λ.
    lam=mp.mpf('1e-10');_,D=regge(v,T,[lam*x for x in phi])
    coeff=sum(th/lam**2*(phi[b]-phi[a])**2/(4*l) for (a,b),l,th in D)
    assert abs(rows[-1]['action_per_height_fourth']-float(coeff))<max(0.03,abs(float(coeff))*0.0005)
    print(tag,rows[-1],float(coeff),flush=True);return dict(tag=tag,quartic_coefficient=float(coeff),rows=rows)

def main():
    u=s.symbols('u',positive=True)
    delta=2*s.pi-3*s.acos((u-1)/(2+2*u))
    psi=s.pi-2*s.acos(s.sqrt(s.Rational(2,3)/(1+u)))
    exact=4*s.sqrt(3+u)*delta+12*s.sqrt(2)*psi
    x=s.simplify(s.diff(exact,u)-2*delta/s.sqrt(3+u)); x=x.replace(lambda a:a.is_Pow and a.exp==s.Rational(1,2),lambda a:s.sqrt(s.factor(a.base))); assert s.simplify(x)==0
    assert s.simplify(s.limit(s.diff(exact,u)/u,u,0,dir='+'))==4
    reg=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1],[0,0,0]]
    T=[tuple(i for i in range(5)if i!=j)for j in range(4)]
    rows=[check(reg,T,[mp.mpf(0)]*4+[mp.mpf(1)],'regular')]
    assert abs(rows[0]['quartic_coefficient']-2)<1e-12
    R=lambda p,q=1:mp.mpf(p)/q
    v=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[R(1,10),R(1,5),R(3,10)]]
    for depth in range(1,5):
        if depth>1:
            t=T[0];w=[R(a,11)for a in (1,2,3,5)]
            v.append([sum(a*v[j][i]for a,j in zip(w,t))for i in range(3)])
            T=T[1:]+[tuple(sorted(tuple(a for a in t if a!=b)+(len(v)-1,)))for b in t]
        phi=[R(0)]*4+[R((-1)**i,i+5)for i in range(depth)]
        rows.append(check(v,T,phi,f'nested-{depth}'))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows,regular_exact_action=str(exact),regular_derivative='2 delta/sqrt(3+u)',regular_quartic_coefficient=2),indent=2)+'\n')
if __name__=='__main__':main()
