"""Actual U(1)-conserving Cayley vacuum: all-length minimal Wilson loop coefficients.
All combinatoric identities use exact rational arithmetic. Local projector and
G2 two-point/shell identities use Gaussian-integer numerators.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import math,itertools as it,json
import numpy as np
from cayley_u1 import matrices,kron,X,Y,Z,I2,I

def sgn(x):return (-1)**x
def qstr(x):return str(x)
def projector_numerator(T,e):
    num=I.copy();den=1
    for w in (-24,-12,-8,0,4):
        if e!=w:num=num@(T-w*I);den*=e-w
    return num,den

def local():
    _,T,num,Q16,C2=matrices()
    ground,den=projector_numerator(T,-24)
    cs=np.array([kron([Z]*i+[(X+1j*Y)/2]+[I2]*(7-i)) for i in range(8)])
    # d_i=8 c_i-perp. All Gaussian-integer matrix elements.
    ds=8*cs-np.sum(cs,axis=0)
    P8=8*np.eye(8,dtype=int)-np.ones((8,8),int)
    cases=[]
    for q,p,er,ea in ((3,F(3,7),16,12),(4,F(4,7),12,16)):
        mask=num==q
        gp=(ground*(mask[:,None]&mask[None,:]))@(16*I-Q16)
        gpden=den*16
        assert np.trace(gp)==gpden and np.array_equal(gp@gp,gpden*gp)
        # To avoid large integer products: gp entries <= gpden, here < 10^7.
        grams=[]
        for ops,gap,occ in ((ds,er,p),(ds.conj().transpose(0,2,1),ea,1-p)):
            # Exact shell: (T+24-gap) d_i |g>=0.
            for i in range(8):
                assert np.count_nonzero((T+(24-gap)*I)@ops[i]@gp)==0
            A=np.array([op@gp for op in ops])
            # <g| d_i^dag d_j |g> = tr(gp d_i^dag d_j)/gpden.
            # use tr(ops[i]^dag A[j]), avoid squaring gp.
            g=np.array([[np.vdot(ops[i],A[j]) for j in range(8)]for i in range(8)])
            assert np.array_equal(g*occ.denominator,8*occ.numerator*gpden*P8)
            grams.append([[str(F(int(v.real),gpden*64)) for v in row] for row in g])
        cases.append(dict(charge=q,p=str(p),removal_gap=er,addition_gap=ea,
                          density=grams[0],vacancy=grams[1],exact_projector_denominator=gpden))
    return cases

def sequential_count(n):
    # Dynamic program over proper edge subsets; every partial component has one
    # particle and one hole at its endpoints. Use dimensionless denominators.
    D=[None]*(1<<n);D[0]={0:F(1)}
    for mask in range(1,1<<n):
        cnt=Counter()
        components=sum(bool(mask>>i&1) and not bool(mask>>((i-1)%n)&1)for i in range(n))
        components=max(components,1) # no denominator after final hop
        for i in range(n):
            if mask>>i&1:
                prev=mask^(1<<i)
                first_out=int(not(prev>>((i-1)%n)&1))
                for r,w in D[prev].items():cnt[r+first_out]+=w/components
        D[mask]=dict(cnt)
    return D[-1]

def count(n,r):return math.comb(n,r)*math.comb(n-2,r-1)
def coeff(n,p):
    return 7*sum(sgn(r-1)*count(n,r)*p**r*(1-p)**(n-r) for r in range(1,n))

def canonical_sign(n,order):
    pos={e:i for i,e in enumerate(order)}
    # One mode per site, occupied iff its outgoing edge fires first.
    r=sum(pos[i]<pos[(i-1)%n] for i in range(n))
    bits=sum(1<<i for i in range(n) if pos[i]<pos[(i-1)%n]);initial=bits
    sign=1
    for i in order:
        j=(i+1)%n
        assert bits>>i&1 and not bits>>j&1
        sign*=sgn((bits&((1<<i)-1)).bit_count());bits^=1<<i
        sign*=sgn((bits&((1<<j)-1)).bit_count());bits^=1<<j
    assert bits==initial and sign==sgn(r-1)
    return r,sign

def permutation_controls(n):
    p=F(3,7);c=Counter();val=F(0)
    for order in it.permutations(range(n)):
        r,sign=canonical_sign(n,order)
        mask=0;den=1
        for e in order[:-1]:
            mask|=1<<e
            den*=sum(bool(mask>>i&1) and not bool(mask>>((i-1)%n)&1)for i in range(n))
        c[r]+=F(1,den)
        val+=7*sign*p**r*(1-p)**(n-r)/den
    assert val==coeff(n,p) and all(c[r]==count(n,r) for r in range(1,n))
    return math.factorial(n)

def main():
    local_cases=local();rows=[];p=F(3,7);checks=0
    for n in range(3,17):
        dp=sequential_count(n)
        assert dp=={r:count(n,r) for r in range(1,n)}
        assert sum(dp.values())==math.comb(2*n-2,n-1)
        if n<=8:checks+=permutation_controls(n)
    for n in range(3,33):
        c=coeff(n,p);other=coeff(n,1-p)
        assert other==sgn(n)*c
        # Wilson term is -t^n C_n/(gap pair)^(n-1)(W+W†).
        rows.append(dict(length=n,weighted_history_count=math.comb(2*n-2,n-1),
                    C_env3=str(c),C_env4=str(other),C_env3_float=float(c),
                    preferred_flux_env3='0' if c>0 else 'pi' if c<0 else 'flat',
                    leading_stiffness_in_t_units=str(2*abs(c)/28**(n-1))))
    assert coeff(3,p)==F(36,49)
    assert coeff(4,p)==F(-528,343)
    assert coeff(6,p)==F(2232,2401)
    # Triangle / square obstruction: both triangles flux zero forces perimeter
    # zero, despite isolated square preference pi.
    out=dict(local=local_cases,DP_lengths=list(range(3,17)),CAR_permutations_checked=checks,
        coefficient_formula='C_L=7 sum_r (-1)^(r-1) binom(L,r) binom(L-2,r-1) p^r (1-p)^(L-r)',
        pair_gap=28,oriented_term='-t^L C_L/28^(L-1) (W+W†)',
        analytic_coefficient_checks=rows,
        scope='shortest winding harmonic on isolated simple cycle; no higher order or volume-uniform gap claim')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('exact local projectors',len(local_cases),'CAR histories',checks,
        'triangle/square/hexagon',*[str(coeff(n,p)) for n in (3,4,6)])
if __name__=='__main__':main()
