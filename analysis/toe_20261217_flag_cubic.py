"""Filtered Yukawa cubic with two extension arrows."""
from pathlib import Path
import json
import sympy as s
from itertools import combinations_with_replacement
from math import sqrt
import numpy as np

def run():
    x,y,z,d,e,f,g,a,b=s.symbols('x y z d e f g a b')
    weights={}
    for mon in combinations_with_replacement('123',3):
        i,j=1-mon.count('1'),mon.count('3')-1
        if min(i,j)>=0:weights[''.join(mon)]=[i,j]
    assert len(weights)==5
    P=x*y*z+(d*x*z*z+e*y*y*z+f*y*z*z)/2+g*z**3/6
    gamma=g-3*d*f/2+3*e*d*d/4
    Y=y+d*z/2
    X=x+e*Y/2+(f-e*d)*z/2
    assert s.expand(P-X*Y*z-gamma*z**3/6)==0
    assert s.expand(gamma.subs({d:b*d,e:a*e,f:a*b*f,g:a*b**2*g})-a*b**2*gamma)==0
    assert s.factor(s.det(s.hessian(s.cancel(P/z),(x,y,z)))+gamma/3)==0
    m,n,r=s.symbols('m n r',positive=True)
    c=r-n+m
    A2=m*n*r/c
    B2=m*n+n*r-m*r-A2
    assert s.cancel(B2-(n-m)*(r-n)*(r+m)/c)==0
    M=s.hessian(x*y*z+g*z**3/6,(x,y,z)).subs(y,0)
    h=s.Symbol('h')
    assert s.cancel(M.charpoly(h).as_expr().subs(g,c/z).subs({z**2:A2,x**2:B2})-(h-m)*(h+n)*(h-r))==0
    examples=[]
    for u,v,w in [(1,10,100),(1,2,3),(1,2,1000)]:
        C=w-v+u
        A=sqrt(u*v*w/C)
        B=sqrt((v-u)*(w-v)*(w+u)/C)
        mat=np.array([[0,A,0],[A,0,B],[0,B,C]])
        assert np.allclose(np.linalg.eigvalsh(mat),[-v,u,w])
        examples.append(dict(target=[u,v,w],higgs=[B,0,A],gamma=C/A))
    return dict(weights=weights,normal_coefficient=str(gamma),examples=examples)
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
