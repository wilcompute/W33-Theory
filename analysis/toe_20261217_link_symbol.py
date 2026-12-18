"""Small child link on a frozen parent background. Scalar principal symbol."""
import sympy as s
from pathlib import Path
import json

def run():
    c,K=s.symbols('c K',positive=True)
    E,D,v=s.symbols('E D v')
    h=s.Rational(3,2)*(1-1/c)
    F=s.Rational(3,2)-h
    L=F*(4*E*D+6*D**2)-3*v*D-3*(3-h)*E*D-9*(3-h)*D**2/2-h*K*D**2
    L+=(v+3*(E+3*D)/2+K*D)**2/(3+2*(1+c)*K/(3*c))
    effective=s.cancel(L-L.diff(D)**2/(2*L.diff(D,2)))
    kinetic=s.factor(effective.diff(v,2)/2)
    mixed=s.factor(effective.diff(v,E)/2)
    potential=s.factor(effective.diff(E,2)/2-(3-h)*mixed-(2*h-2)*K*mixed.diff(K))
    speed=s.factor(s.limit(-potential/kinetic/K,K,s.oo))
    assert s.simplify(speed+(2*c-5)/(3*c**2))==0
    p=s.symbols("p",positive=True)
    anchor=s.factor(speed.subs(c,(3*p+2)/p)*(3*p+2)**2)
    assert s.factor(anchor+p*(p+4)/3)==0
    rows=[dict(parent=P,child=3*P+2,anchor=str(anchor.subs(p,P))) for P in (1,5,17,53)]
    print(kinetic,speed)
    return dict(radiation=rows,anchor=str(anchor),kinetic=str(kinetic),speed=str(speed))
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
