#!/usr/bin/env python3
"""Positive permutation-exchange shell penalty selects capacity d+1 with zero linear cost."""
import math,json,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
def parts(n,d,top=None):
    if n==0:yield ();return
    if d==0:return
    if top is None:top=n
    for a in range(min(n,top),max(0,(n+d-1)//d-1),-1):
        for p in parts(n-a,d-1,a):yield (a,)+p
def dimS(p):
    den=1
    for i,l in enumerate(p):
        for j in range(l):den*=l-j+sum(q>j for q in p[i+1:])
    return math.factorial(sum(p))//den
def dimGL(p,d):
    p=p+(0,)*(d-len(p));num=den=1
    for i in range(d):
        for j in range(i+1,d):num*=p[i]-p[j]+j-i;den*=j-i
    return num//den
def contents(p):return sum(l*(l-1)//2-i*l for i,l in enumerate(p))
def spectrum(m,d):
    o=[]
    for p in parts(m-1,d):
        for i in range(len(p)+1):
            if i and i<len(p) and p[i]==p[i-1]:continue
            mu=list(p)+([0] if i==len(p) else [])
            k=mu[i]-i;mu[i]+=1;mu=tuple(mu)
            # penalty sum (I+Pij)/2
            s=(m*(m-1)//2+contents(mu))/2
            o.append((k,s,dimS(mu)*dimGL(p,d),mu))
    assert sum(r[2] for r in o)==m*d**(m-1)
    return o
def direct(m,d):
    words=[]
    for h in range(m):
        for a in itertools.product(range(d),repeat=m-1):
            z=list(a);z.insert(h,d);words.append(tuple(z))
    idx={z:i for i,z in enumerate(words)};n=len(words);T=np.zeros((n,n));P=np.eye(n)*math.comb(m,2)/2
    for k,z in enumerate(words):
        h=z.index(d)
        for i,j in itertools.combinations(range(m),2):
            a=list(z);a[i],a[j]=a[j],a[i];p=idx[tuple(a)]
            P[p,k]+=.5
            if h in (i,j):T[p,k]+=1
    assert np.max(abs(T@P-P@T))<1e-11
    J=.17;H=T/d+J*P
    pred=spectrum(m,d)
    e=np.array(sorted(k/d+J*s for k,s,c,p in pred for _ in range(c)))
    assert np.max(abs(eigh(H,eigvals_only=True)-e))<1e-9
    # explicit sign shell basis: antisymmetrize distinct colors and vacancy
    B=[]
    for colors in itertools.combinations(range(d),m-1):
        w=tuple(colors)+(d,);v=np.zeros(n)
        for p in itertools.permutations(range(m)):
            parity=sum(p[i]>p[j] for i in range(m) for j in range(i+1,m))%2
            v[idx[tuple(w[i] for i in p)]]=(-1)**parity/math.sqrt(math.factorial(m))
        B.append(v)
        assert np.linalg.norm(T@v+(m-1)*v)<1e-10 and np.linalg.norm(P@v)<1e-10
    assert len(B)==(math.comb(d,m-1) if m-1<=d else 0)
    return n
rows=[];refs=[];tests=[]
for d in range(2,6):
    for m in range(1,21):
        spec=spectrum(m,d)
        smin=min(s for k,s,c,p in spec)
        zero=sum(c for k,s,c,p in spec if s==0)
        assert zero==(math.comb(d,m-1) if m-1<=d else 0)
        if m>d+1:assert smin>=(d+2)/2
        if m==d+2:assert smin==(d+2)/2
        for J in [.001,.05,.5]:
            ground=min(k/d+J*s for k,s,c,p in spec)
            if m<=d+1:assert abs(ground+(m-1)/d)<1e-12
            else:assert ground>=-1+J*(d+2)/2-1e-12
            rows.append(dict(d=d,m=m,J=J,ground=ground,minimum_penalty=smin,zero_penalty_dimension=zero))
        if m>=d+1:
            mindeg=min(dimS(mu) for k,s,c,mu in spec if k==-d)
            refs.append(dict(d=d,m=m,minimum_ground_reference=mindeg))
        if m*d**(m-1)<=500:tests.append(dict(d=d,m=m,dimension=direct(m,d)))
out=dict(exact_parameters=len(rows),direct=tests,reference=refs,energies=rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
