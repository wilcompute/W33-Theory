"""Permutation contraction detects cyclic-vs-split perfect tensors.
Python3 + sympy; all modular calculations exact, no optimize guesses.
"""
import itertools, math, json
from collections import Counter
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def mat(perms):
    pa,pp,pm=perms;k=len(pa);M=[[0]*(2*k) for _ in range(2*k)]
    for i in range(k):
        for r,ps,sg in [(i,pp,1),(k+i,pm,-1)]:
            M[r][pa[i]]+=1;M[r][ps[i]]-=1
            M[r][k+i]+=sg;M[r][k+ps[i]]-=sg
    return M

def smith(m):
    D=smith_normal_form(Matrix(m),domain=ZZ)
    return [abs(int(D[i,i])) for i in range(min(D.shape))]
def count(d,n):return math.prod(math.gcd(x,n) for x in d)
def direct(n,perms):
    pa,pp,pm=perms;k=len(pa);z=0
    for a in itertools.product(range(n),repeat=k):
        for j in itertools.product(range(n),repeat=k):
            if all((a[pa[i]]+j[i]-a[pp[i]]-j[pp[i]])%n==0 and
                   (a[pa[i]]-j[i]-a[pm[i]]+j[pm[i]])%n==0 for i in range(k)):
                z+=1
    return z

def run():
    out=[]
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
        if p==3:perms=[[2,3,1,0],[3,2,0,1],[1,0,3,2]]
        else:
            a=4*pow(3,-1,p)%p
            perms=[[(i+s)%p for i in range(p)] for s in (a,1,2)]
        ds=smith(mat(perms));k=len(perms[0])
        assert Counter(ds)==Counter({0:2,1:2*k-4,p:2}),ds
        checks=[]
        for lev in range(2,6):
            n=p**lev;m=n//p
            cyclic=count(ds,n);split=count(ds,m)*count(ds,p)
            assert cyclic==n*n*p*p and split==cyclic*p*p
            checks.append(dict(n=n,cyclic_numerator=cyclic,split_numerator=split,denominator=n**(2*k),ratio=f'1/{p*p}'))
        out.append(dict(prime=p,copies=k,permutations=perms,smith_counts=dict(Counter(ds)),witnesses=checks))
    # independent raw contraction, not the Smith count: 3^8 configurations
    assert direct(3,out[0]['permutations'])==81
    assert direct(5,out[0]['permutations'])==25
    deep=[]
    for k in (25,49,121,125):
        a=4*pow(3,-1,k)%k;P=[[(i+s)%k for i in range(k)] for s in (a,1,2)]
        ds=smith(mat(P));assert Counter(ds)==Counter({0:2,1:2*k-4,k:2})
        deep.append(dict(copies=k,shift=a,smith_counts=dict(Counter(ds))))
    print(json.dumps(dict(families=out,prime_power_witnesses=deep,brute_contraction_checks=[{'n':3,'count':81},{'n':5,'count':25}]),indent=2))
if __name__=='__main__':run()
