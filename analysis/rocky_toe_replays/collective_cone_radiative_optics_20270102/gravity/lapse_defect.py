"""Exact projected finite-range optical-free lapse negativity optimum."""
import json, math
from pathlib import Path
from fractions import Fraction as F
import sympy as s
import numpy as np
from scipy.optimize import linprog
def exact(R):
    n=2*R+1;M=s.zeros(n)
    for i in range(n):
        M[i,i]=5
        if i:M[i,i-1]=-1
        if i+1<n:M[i,i+1]=-1
    e=s.zeros(n,1);e[R]=1
    w=M.inv()*e;w=w/sum(w)
    assert all(a>0 for a in w)
    v=s.zeros(n+2,1)
    for i,a in enumerate(w):
        v[i]-=a/2;v[i+1]+=5*a/2;v[i+2]-=a/2
    assert all(v[j]==0 for j in range(1,n+1)if j!=R+1)
    neg=-v[0]-v[-1]
    # cosh((R+1) acosh(5/2)) exactly in Q, recurrence.
    c0=s.Rational(1);c1=s.Rational(5,2)
    for i in range(R):c0,c1=c1,5*c1-c0
    formula=s.Rational(3,2)/(c1-1)
    assert neg==formula
    # Exact positive harmonic test weight identity.
    u=[s.chebyshevt(abs(j),s.Rational(5,2))for j in range(-R-1,R+2)]
    assert sum(x*y for x,y in zip(v,u))==0
    return dict(R=R,optimum=str(neg),optimum_float=float(neg),body_sum=str(sum(v)),boundary_negativity=str(-v[0]),kernel=[str(x)for x in w])
def lp(R):
    n=2*R+1;C=np.zeros((n+2,n))
    for i in range(n):C[i:i+3,i]=[-.5,2.5,-.5]
    cost=np.r_[np.zeros(n),np.ones(n+2)]
    A=-np.column_stack((C,np.eye(n+2)))
    eq=np.r_[np.ones(n),np.zeros(n+2)][None,:]
    r=linprog(cost,A_ub=A,b_ub=np.zeros(n+2),A_eq=eq,b_eq=[1],bounds=(0,None),method='highs')
    assert r.success
    return float(r.fun)
def approximate(q,R):
    # normalized cube-truncated 3D kernel and actual signed body coefficients.
    from itertools import product
    W={x:q**sum(map(abs,x)) for x in product(range(-R,R+1),repeat=3)}
    z=sum(W.values());out={}
    for x,w in W.items():
        for c in product((0,1),repeat=3):
            a=1.5 if sum(c) in (0,3) else -.25
            y=tuple(i+j for i,j in zip(x,c));out[y]=out.get(y,0)+a*w/z
    n=-sum(v for v in out.values()if v<0)
    tail1=2*q**(R+1)/(1+q);tail=1-(1-tail1)**3
    assert n<=4.5*tail+1e-13
    return dict(q=q,R=R,negative_mass=n,positivity_clamp_renormalization_l1=2*n,upper=9*tail,
                projected_radius=2*R,projected_lower=float(exact(2*R)['optimum_float']))
def main():
    rows=[]
    for R in range(17):
        d=exact(R)
        if R<=7:
            d['linear_program']=lp(R)
            assert abs(d['linear_program']-d['optimum_float'])<2e-7
        rows.append(d)
    scans=[approximate(q,R)for q in (.51,.6,.8)for R in (1,2,4,8)]
    out=dict(projected_optima=rows,actual_truncated_3D=scans,scope='Sharp projected 1D optimum, not necessarily attainable by all 3D lapse constraints; clipping changes native scalar. No exact finite positive repair.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print([(x['R'],x['optimum'])for x in rows[:6]],scans[-1])
if __name__=='__main__':main()
