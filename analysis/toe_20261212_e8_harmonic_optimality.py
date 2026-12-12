"""Exact necessity of E8 modular moment constraints and higher positive stencils."""
from fractions import Fraction as F
from math import comb,factorial,gcd,lcm
from functools import reduce
import json

def conv(a,b):return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(len(a))]
def forms_for(t,N):
    D=[0,1]+[0]*(N-1)
    for j in range(1,N):
        old=D[:];D=[sum((-1)**k*comb(24,k)*old[i-j*k] for k in range(min(24,i//j)+1)) for i in range(N+1)]
    E4=[1]+[240*sum(d**3 for d in range(1,i+1) if i%d==0) for i in range(1,N+1)]
    E6=[1]+[-504*sum(d**5 for d in range(1,i+1) if i%d==0) for i in range(1,N+1)]
    forms={}
    for h in range(8,t+1,2):
        for a in range(h//4+1):
            for b in range(h//6+1):
                if 4*a+6*b!=h-8:continue
                f=D
                for _ in range(a):f=conv(f,E4)
                for _ in range(b):f=conv(f,E6)
                forms[h,a,b]=f
    return forms

def rank(A):
    M=[list(map(F,r)) for r in A];p=0
    for j in range(len(M[0])):
        i=next((i for i in range(p,len(M)) if M[i][j]),None)
        if i is None:continue
        M[p],M[i]=M[i],M[p];v=M[p][j];M[p]=[x/v for x in M[p]]
        for i in range(p+1,len(M)):
            if M[i][j]:
                v=M[i][j];M[i]=[x-v*y for x,y in zip(M[i],M[p])]
        p+=1
        if p==len(M):break
    return p

def shell(m):
    # Doubled E8 coordinates, all even or all odd, coordinate sum divisible by 4.
    def rec(prefix,left,parity):
        if len(prefix)==8:
            if left==0 and sum(prefix)%4==0:yield tuple(prefix)
            return
        from math import isqrt
        for x in range(-isqrt(left),isqrt(left)+1):
            if x%2==parity:yield from rec(prefix+[x],left-x*x,parity)
    return list(rec([],8*m,0))+list(rec([],8*m,1))

def harmonic_shell_sum(h,center,V):
    A=sum(x*x for x in center); B=sum(x*x for x in V[0]); D={}
    for v in V:
        q=sum(x*y for x,y in zip(center,v));D[q]=D.get(q,0)+1
    co=[(-1)**j*factorial(h-j+2)//(2*factorial(j)*factorial(h-2*j)) for j in range(h//2+1)]
    return sum(c*sum(co[j]*(2*q)**(h-2*j)*(A*B)**j for j in range(h//2+1)) for q,c in D.items())

def echelon(A):
    n=len(A);M=[list(map(F,r)) for r in A]
    for j in range(n):
        p=next(i for i in range(j,n) if M[i][j]); M[j],M[p]=M[p],M[j]
        a=M[j][j];M[j]=[x/a for x in M[j]]
        for i in range(n):
            if i!=j:
                a=M[i][j];M[i]=[x-a*y for x,y in zip(M[i],M[j])]
    return [[-x for x in row[n:]] for row in M]

def primitive(v):
    v=list(map(F,v));L=lcm(*(x.denominator for x in v));w=[int(x*L) for x in v];g=reduce(gcd,w)
    return [x//g for x in w]

def solve(A):
    E=echelon(A);n=len(A)
    if len(A[0])==n+1:return primitive([r[0] for r in E]+[1])
    assert len(A[0])==n+2
    # Last free weight = 1; second-last x>0. Solve exact strict linear inequalities.
    lo=F(0);hi=None
    for a,b in E:
        if a>0:lo=max(lo,-b/a)
        elif a<0:hi=-b/a if hi is None else min(hi,-b/a)
        elif b<=0:return None
    if hi is not None and hi<=lo:return None
    x=lo+1 if hi is None else (lo+hi)/2
    return primitive([a*x+b for a,b in E]+[x,1])

def main():
    Fm=forms_for(26,55);S=[shell(1),shell(2)];assert [len(v) for v in S]==[240,2160]
    centers=[(1,0,0,0,0,0,0,0),(1,1,0,0,0,0,0,0),(1,1,1,0,0,0,0,0),(1,2,3,0,0,0,0,0)]
    harm={}
    for h in sorted({k[0] for k in Fm}):
        dim=sum(k[0]==h for k in Fm);A=[[harmonic_shell_sum(h,a,v) for v in S[:dim]] for a in centers]
        r=rank(A);assert r==dim,(h,r,dim)
        harm[h]={'rank':r,'cusp_dimension':dim,'first_shell_coefficients':A}
    result={}
    for t in range(8,27,2):
        pairs=[(h,a,b,j) for h,a,b in Fm if h<=t for j in range((t-h)//2+1)]
        n=len(pairs);A=[[i**j*Fm[h,a,b][i] for i in range(1,n+2)] for h,a,b,j in pairs]
        w=solve(A);assert all(sum(x*y for x,y in zip(row,w))==0 for row in A)
        m=n+1;negative=sum(x<=0 for x in w)
        if negative:
            A=[[i**j*Fm[h,a,b][i] for i in range(1,n+3)] for h,a,b,j in pairs];w2=solve(A)
            if w2 is None:
                result[t]={'rank':n,'minimum_nonzero_weight_shells':n+1,'nonpositive_at_minimum':negative,'next_shell_positive':False};continue
            w=w2;m+=1
        assert min(w)>0 and all(sum(x*y for x,y in zip(row,w))==0 for row in A)
        counts=[240*sum(d**3 for d in range(1,i+1) if i%d==0) for i in range(1,m+1)]
        quartic=-F(sum(c*i*i*a for i,(c,a) in enumerate(zip(counts,w),1)),20*sum(c*i*a for i,(c,a) in enumerate(zip(counts,w),1)))
        result[t]={'rank':n,'minimum_nonzero_weight_shells':n+1,'nonpositive_at_minimum':negative,'positive_shells':m,'weights':w,'neighbor_count':sum(counts),'normalized_quartic':str(quartic)}
    out={'harmonic_image':harm,'stencils':result};print(json.dumps(out,indent=2));return out
if __name__=='__main__':main()
