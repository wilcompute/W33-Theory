"""Exact rational endpoint certificates using Sturm counts and tail Schur bounds."""
from fractions import Fraction as F
import json

def count(d,t,x):
    # Signs of consecutive principal determinants form the Sturm sequence.
    a,b=F(0),F(1)
    s=1
    n=0
    for v in d:
        a,b=b,(v-x)*b-t*t*a
        if b:
            sb=1 if b>0 else -1
            n+=s!=sb
            s=sb
    if not b: raise ZeroDivisionError("bisector at an eigenvalue")
    return n

def bisect(d,t,j):
    lo,hi=F(-4),F(5)
    assert count(d,t,lo)==0 and count(d,t,hi)>j
    for _ in range(54):
        x=(lo+hi)/2
        try:n=count(d,t,x)
        except ZeroDivisionError:
            x=(2*lo+hi)/3
            n=count(d,t,x)
        if n>j:hi=x
        else:lo=x
    return lo,hi

def eigbounds(eta,t,R,j):
    diagonal=[2/eta**2+(eta*k)**2/2 for k in range(-R,R+1)]
    floor=2/eta**2-2*t+(eta*(R+1))**2/2
    assert floor>5
    # For any z ≤ 5, tail inverse norm ≤ (floor-5)^-1.
    down=diagonal[:]
    down[0]-= t*t/(floor-5)
    down[-1]-= t*t/(floor-5)
    return bisect(down,t,j)[0],bisect(diagonal,t,j)[1]

def cert(eta):
    t=1/eta**2
    h=F(1,10**5)
    R=16
    alo,ahi=eigbounds(eta,t-h,R,0)
    blo,bhi=eigbounds(eta,t,R,0)
    clo,chi=eigbounds(eta,t+h,R,0)
    elo,ehi=eigbounds(eta,t,R,1)
    C0,C1=(alo-bhi)/(2*h),(bhi-clo)/(2*h)
    G0,G1=elo-bhi,ehi-blo
    assert 0<C0<C1<1 and 0<G0<G1
    D0,D1=2*C0/G1**2,2*C1/G0**2
    return C0,C1,G0,G1,D0,D1

if __name__=='__main__':
    a,b=F(27,25),F(11,10)
    lo,hi=cert(a),cert(b)
    assert lo[4]>1>hi[5]
    # C strictly decreases with eta, so every crossing in [a,b] is in this bracket.
    assert F(78,100)<hi[0]<lo[1]<F(8,10)
    print(json.dumps({str(e):{'electric_interval':[float(v) for v in r[:2]],
                             'neutral_interval':[float(v) for v in r[2:4]],
                             'product_interval':[float(v) for v in r[4:6]],
                             'strict_product_sign':1 if r[4]>1 else -1}
                      for e,r in [(a,lo),(b,hi)]},indent=2))
