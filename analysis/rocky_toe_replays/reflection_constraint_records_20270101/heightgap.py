"""Exact reduced family spectrum and gap bound for Pass13179's bosonic law."""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache
import json
import sympy as sp

def shapes(n):
    for c in range(n//3+1):
        for b in range(c,(n-c)//2+1): yield n-b-c,b,c

def s_num(p): return sum(x*(x-2*i-1) for i,x in enumerate(p))
def adim(p):
    a,b,c=p; n=sum(p)
    return F((a+2)*(b+1)*c,n*(n-1)*(n-2)) if n>=3 else F(0)
def snorm(p):
    n=sum(p); return F(s_num(p),n*(n-1))
def fdim(p):
    a,b,c=p; return factorial(sum(p))*(a-b+1)*(a-c+2)*(b-c+1)//(factorial(a+2)*factorial(b+1)*factorial(c))
def dim3(p):
    a,b,c=p;return (a-b+1)*(a-c+2)*(b-c+1)//2
def bal(n):return ((n+1)//2,n//2,0)
@lru_cache(None)
def chi(p,cycles):
    if not cycles:return 1
    k=cycles[0];l=len(p); beta=[p[i]+l-1-i for i in range(l)];s=0
    for i,bi in enumerate(beta):
        x=bi-k
        if x<0 or x in beta:continue
        m=sum(x<y<bi for y in beta)
        nb=sorted([y for j,y in enumerate(beta) if j!=i]+[x],reverse=True)
        s+=(-1)**m*chi(tuple(nb[j]-(l-1-j) for j in range(l)),cycles[1:])
    return s
def threshold(n):
    p0=bal(n);s0=s_num(p0)
    vals=[(F((n-2)*(s0-s_num(p)),(p[0]+2)*(p[1]+1)*p[2]),p) for p in shapes(n) if p[2]]
    return max(vals,default=(F(0),p0))
def main():
    c,v,u=sp.symbols('c v u',nonnegative=True);a=c+v+u;b=c+v;n=a+b+c
    D=n*n/2-(a*a+b*b+c*c)-u+3*c+sp.Rational(3,2)
    # Worst parity upper bound; shifted third row c>=1.
    P=sp.Poly(sp.expand((9*(a+2)*(b+1)*c-2*(n-2)*D).subs(c,c+1)),c,v,u)
    assert all(x>0 for x in P.coeffs())
    checks=0
    for n in range(3,19):
        for p in shapes(n):
            den=chi(p,(1,)*n)
            assert den==fdim(p)
            ss=F(chi(p,(2,)+(1,)*(n-2)),den)
            aa=(1-3*ss+2*F(chi(p,(3,)+(1,)*(n-3)),den))/6
            assert ss==snorm(p) and aa==adim(p),p
            if p[2]:assert aa==F(fdim(tuple(x-1 for x in p)),den)
            checks+=1
    rows=[]
    for n in list(range(3,65))+[80,100,128,200,256,512,1000]:
        th,shape=threshold(n)
        assert th<F(9,2)
        p=bal(n);a,b,c=p
        # All family sectors attainable with a completely symmetric L.
        # gamma-alpha=1, kappa=9/2; exact minimum of reduced scalar law.
        r=sorted((snorm(q)+F(9,2)*adim(q),q) for q in shapes(n))
        assert r[0][1]==p
        exc=(a+1,b-1,0)
        gap=snorm(exc)-snorm(p)
        assert gap==F(2*(a-b+2),n*(n-1))
        rows.append(dict(N=n,critical_ratio=float(th),critical_fraction=str(th),max_shape=shape,
             reduced_gap=float(r[1][0]-r[0][0]),gap_upper=float(gap),
             extensive_gap_upper=float(n*gap),two_branch_ground_dim_lower=2*comb(n+2,2)*dim3(p)**2))
    # At n multiple 6 the perfectly balanced three-row competitor provides a sharp asymptotic lower bound.
    n=6000; q=(n//3,)*3
    lower=(snorm(bal(n))-snorm(q))/adim(q)
    assert F(449,100)<lower<F(9,2)
    # Explicit two distinct codewords: left all0/all1 and same normalized R,F state.
    # N=2 R,F both antisymmetric, overall swap symmetric.
    import numpy as np
    rf=np.zeros((3,3));rf[0,1]=1/np.sqrt(2);rf[1,0]=-1/np.sqrt(2)
    psi=[]
    for i in [0,1]:
        L=np.zeros((3,3));L[i,i]=1
        st=np.einsum('ab,cd,ef->acebdf',L,rf,rf).reshape(27,27)
        psi.append(st)
        assert np.linalg.norm(st-st.T)<1e-14
    reduced=[p@p.conj().T for p in psi]
    dist=np.linalg.norm(reduced[0]-reduced[1],ord='nuc')/2
    assert abs(dist-1)<1e-12
    return dict(character_checks=checks,positive_polynomial=str(P.as_expr()),positive_terms=len(P.coeffs()),rows=rows,asymptotic_ratio_lower_at_6000=float(lower),lost_carrier_trace_distance=float(dist))
if __name__=='__main__': print(json.dumps(main(),indent=2))
