"""Charge-index transfer to the free Tian-Yau quotient and split response."""
from pathlib import Path
import json
import sympy as s
import numpy as np
from itertools import combinations

def run():
    G=s.Matrix([[-3,3,3],[3,-2,-1],[3,-1,-2]])
    H=s.Matrix([-1]*3)
    L=[s.Matrix(x) for x in [[-2,-3,-2,1,1,1],[1,0,1,-1,-1,-1],[1,3,1,0,0,0]]]
    def invariants(t):
        a,b=t[:3,:],t[3:,:]
        k,l=(a.T*G*H)[0]/3,(b.T*G*H)[0]/3
        cube=3*((a.T*G*a)[0]*l+(b.T*G*b)[0]*k)
        c2=12*(k+l)
        return list(map(int,[(2*cube+c2)/12,cube,c2]))
    rows=[invariants(x) for x in L]
    def c2pair(t):
        return invariants(t)[2]+sum((invariants(t+x)[1]+invariants(t-x)[1]-2*invariants(t)[1]) for x in L)//12
    print([c2pair(t) for t in s.eye(6).columnspace()])
    ds=[invariants(L[i]-L[(i+1)%3])[0] for i in range(3)]
    assert all(r[0]==-1 for r in rows)
    print(rows,ds)
    # Visible and hidden split wall. G, H invariant cubic-surface coordinates.
    def tri(x,y,z):
        return sum(((v[:3,:].T*G*w[:3,:])[0]*(u[3:,:].T*G*H)[0]+
                    (v[3:,:].T*G*w[3:,:])[0]*(u[:3,:].T*G*H)[0])/3
                   for u,v,w in [(x,y,z),(y,z,x),(z,x,y)])
    D=s.Matrix([0,0,1,0,0,-1])
    hidden=[D,D,-2*D]
    visible=[c2pair(t) for t in s.eye(6).columnspace()]
    assert visible==[-6,0,0,-6,0,0]
    for t in s.eye(6).columnspace():
        assert c2pair(t)+sum(tri(x,x,t) for x in hidden)/2==0
        assert invariants(t)[1]==tri(t,t,t)
    u=s.Symbol('u')
    r=s.Matrix([0,1,0])
    w=s.Matrix([0,0,1])
    t=(8*u-6)/(3-u*u/2)
    J=(H-u*r).col_join(t*(H-u*w/2))
    poly=2*u**4-207*u**2+240*u-54
    assert s.count_roots(poly,s.Rational(86,100),s.Rational(87,100))==1
    for x in L+hidden:
        assert s.rem(s.cancel(tri(J,J,x)).as_numer_denom()[0],poly,u)==0
    for i in range(3):
        assert ds[(i+1)%3]-ds[i]==6+rows[(i+1)%3][1]
    # Parametrize traceless unit probes as x=(1,t,-1-t)/sqrt(N).
    t=s.Symbol('t')
    N=2*(1+t+t*t)
    X=[1,t,-1-t]
    F=[(X[i],54) for i in range(3)]+[(X[i]-X[(i+1)%3],2*abs(ds[i])) for i in range(3)]
    eq=sum(n*s.diff(u,t)/u for u,n in F)-sum(n for u,n in F)*s.diff(N,t)/(2*N)
    num=s.factor(s.together(eq).as_numer_denom()[0])
    print(num)
    sols=[]
    for z in s.nroots(num):
        if not z.is_real:continue
        x=np.array([1.,float(z),-1-float(z)])
        x=x/np.linalg.norm(x)
        f=sum(54*np.log(abs(x)))+sum(2*abs(ds[i])*np.log(abs(x[i]-x[(i+1)%3])) for i in range(3))
        sols.append([float(f),list(map(float,x*x))])
    print(sorted(sols,reverse=True))
    assert len(sols)==6
    assert sorted(abs(i) for i in ds)==[2,8,8]
    assert all(invariants(n*D)[0]==0 for n in [1,2,3])
    return dict(visible=rows,cyclic_indices=ds,visible_residual=visible,
        residual=[0]*6,wall=str(poly),stationary=str(num),charged=162+2*sum(map(abs,ds)),
        log_response_and_squares=sorted(sols,reverse=True))
if __name__=='__main__':
    data=run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
