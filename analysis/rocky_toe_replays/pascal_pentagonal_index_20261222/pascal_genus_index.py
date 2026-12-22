"""Exact genus support from q-Pascal, distinct partitions and local constrained bits."""
from math import comb, isqrt
import json
def permitted(n): return n>=4 and n%12 in (0,3,4,7)
def genus(n): return (n-3)*(n-4)//12
def pent(k): return k*(3*k-1)//2
def n_of(k): return (abs(6*k-1)+7)//2
def flip(p):
    if not p:return None
    s=p[0]; t=1
    while t<len(p) and p[-t]-p[-t-1]==1:t+=1
    if s<=t:
        if s==len(p):return None
        return p[1:len(p)-s]+tuple(x+1 for x in p[len(p)-s:])
    if t==len(p) and s==t+1:return None
    return tuple(sorted(p[:-t]+tuple(x-1 for x in p[-t:])+(t,)))
def distinct(total,start=1):
    if total==0: yield ()
    for x in range(start,total+1):
        for tail in distinct(total-x,x+1): yield (x,)+tail
N=4000
c=[1]+[0]*N
for j in range(1,N+1):
    for a in range(N,j-1,-1):c[a]-=c[a-j]
d=[0]*(N+1)
for k in range(-N,N+1):
    p=pent(k)
    if p<=N:d[p]=(-1)**(k%2)
assert c==d
ns=[n for n in range(4,2*isqrt(12*N)+10) if permitted(n) and 2*genus(n)<=N]
assert {2*genus(n) for n in ns}=={i for i in range(0,N+1,2) if c[i]}
assert all(c[2*genus(n)]==(1 if n%12 in (3,4) else -1) for n in ns)
checks=0;exceptions=[]
for e in range(101):
    for p in distinct(e):
        r=flip(p);checks+=1
        if r is None:exceptions.append((e,list(p)));continue
        assert sum(r)==e and len(r)%2!=len(p)%2 and len(set(r))==len(r) and all(x>0 for x in r) and flip(r)==p
assert {e for e,p in exceptions}=={i for i in range(101) if c[i]}
# weighted subset recurrence, compare finite Gaussian polynomial counts with shifted
# nondecreasing words from k selected slots (partitions fitting k by L-k rectangle).
def gauss(L,k):
    a=[1]+[0]*(L*L)
    for i in range(1,k+1):
        for j in range(i,len(a)):a[j]+=a[j-i]
        shift=L-k+i
        for j in range(len(a)-1,shift-1,-1):a[j]-=a[j-shift]
    return a
from itertools import combinations
qchecks=0
for L in range(1,13):
    for k in range(L+1):
        g=gauss(L,k);actual=[0]*len(g)
        for subset in combinations(range(1,L+1),k):
            actual[sum(subset)-k*(k+1)//2]+=1;qchecks+=1
        assert actual==g
# Fibonacci tiling counts from bounded-degree local commuting constraints on n-2 bits.
f=[0,1]
for i in range(2,81):f.append(f[-1]+f[-2])
fibchecks=0
for n in range(2,19):
    hist=[0]*(n-1)
    for b in range(1<<(n-2)):
        if b&(b>>1)==0:hist[b.bit_count()]+=1;fibchecks+=1
    assert sum(hist)==f[n]
    assert hist==[comb(n-1-k,k) if n-1-k>=k else 0 for k in range(n-1)]
# local mass gap exactly one for bit constraint H=sum neighboring occupations if n>=4.
print(json.dumps({"signed_product_coefficients":N+1,"even_genus_support":len(ns),"first_rungs":[{"n":n,"g":genus(n),"E":comb(n,2),"index":c[2*genus(n)],"F_n":f[n] if n<len(f) else None} for n in ns[:16]],"Franklin_involution_states":checks,"exceptions":exceptions,"finite_q_pascal_subsets":qchecks,"Fibonacci_legal_configurations":fibchecks},indent=2))
