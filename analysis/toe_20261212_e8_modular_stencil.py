"""Harmonic-theta construction of positive E8 radial exchange stencils.
Degree <=16 only: weighted theta cusp spaces at weights 12,16,18,20
are one-dimensional; at weights 6,8,10,14 they vanish.
"""
from math import comb, gcd, lcm
from functools import reduce
from fractions import Fraction as F
import json

def conv(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(len(a))]
def coefficients(N):
    D=[0,1]+[0]*(N-1)
    for j in range(1,N):
        a=D[:]; D=[sum((-1)**k*comb(24,k)*a[i-j*k] for k in range(min(24,i//j)+1)) for i in range(N+1)]
    E4=[1]+[240*sum(d**3 for d in range(1,i+1) if i%d==0) for i in range(1,N+1)]
    E6=[1]+[-504*sum(d**5 for d in range(1,i+1) if i%d==0) for i in range(1,N+1)]
    return {8:D,12:conv(D,E4),14:conv(D,E6),16:conv(conv(D,E4),E4)}
def solve(A):
    n=len(A); M=[list(map(F,row)) for row in A]
    assert all(len(row)==n+1 for row in M)
    for j in range(n):
        p=next(i for i in range(j,n) if M[i][j]); M[j],M[p]=M[p],M[j]
        a=M[j][j];M[j]=[x/a for x in M[j]]
        for i in range(n):
            if i!=j:
                a=M[i][j];M[i]=[x-a*y for x,y in zip(M[i],M[j])]
    v=[-row[-1] for row in M]+[F(1)]
    v=[int(x*lcm(*(z.denominator for z in v))) for x in v]
    g=reduce(gcd,v);v=[x//g for x in v]
    assert min(v)>0 and all(sum(x*y for x,y in zip(row,v))==0 for row in A)
    return v

def main():
    forms=coefficients(12); results={}
    for t in [8,10,12,14,16]:
        pairs=[(d,k) for d in forms if d<=t for k in range((t-d)//2+1)]
        n=len(pairs)+1
        A=[[i**k*forms[d][i] for i in range(1,n+1)] for d,k in pairs]
        w=solve(A)
        counts=[240*sum(d**3 for d in range(1,i+1) if i%d==0) for i in range(1,n+1)]
        quartic=-F(sum(c*i*i*a for i,(c,a) in enumerate(zip(counts,w),1)),20*sum(c*i*a for i,(c,a) in enumerate(zip(counts,w),1)))
        results[str(t)]={'shells':n,'weights':w,'constraints':pairs,'first_n_minus_one_rank':n-1,'neighbor_count':sum(counts),'normalized_quartic':str(quartic)}
    print(json.dumps(results,indent=2));return results
if __name__=='__main__':main()
