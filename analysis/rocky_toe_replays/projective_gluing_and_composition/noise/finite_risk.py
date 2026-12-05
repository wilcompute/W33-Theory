"""Finite-p strict Bayes bracketing from exact weight <=2 and a binomial tail."""
from fractions import Fraction as F
from math import comb
from decimal import Decimal, localcontext

def bracket(m,c,p):
    assert 0<p<F(1,1+8*comb(m,2))
    low=c*p*p*(1-p)**(m-2)
    hi=low+comb(m,3)*p**3
    return low,hi

def show(I):
    with localcontext() as ctx:
        ctx.prec=32
        return ', '.join(f'{Decimal(t.numerator)/Decimal(t.denominator):.8e}' for t in I)

if __name__=='__main__':
    mpairs=[(84,F(1029,8)), (208,F(1885,8))]
    for label,mp in [('per location',lambda m:F(1,10**6)),('fixed budget',lambda m:F(1,10**4*m))]:
        cs,sq=[bracket(m,c,mp(m)) for m,c in mpairs]
        if label=='per location': assert cs[1]<sq[0]
        else: assert sq[1]<cs[0]
        print(label,'Cs:',show(cs),'square:',show(sq))
