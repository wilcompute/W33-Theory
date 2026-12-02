"""Finite Taylor-jet certificate for translation-invariant analytic source kernels."""
from itertools import product
from fractions import Fraction
pairs=[(i,j) for i in range(3) for j in range(i,3)]
def mons(d): return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def up(a,i): return tuple(v+(k==i) for k,v in enumerate(a))
def mat(d):
    m=mons(d); n=mons(d+1)
    col=[(ij,a) for ij in pairs for a in m]
    row=[('tr',a) for a in m]+[(i,a) for i in range(3) for a in n]
    A=[[0]*len(col) for _ in row]
    for k,((i,j),a) in enumerate(col):
        if i==j: A[row.index(('tr',a))][k]=1
        A[row.index((i,up(a,j)))][k]=1
        if i!=j: A[row.index((j,up(a,i)))][k]=1
    return A
def rank_mod(A,p):
    A=[r.copy() for r in A]; r=0
    for c in range(len(A[0])):
        h=next((h for h in range(r,len(A)) if A[h][c]%p),None)
        if h is None: continue
        A[r],A[h]=A[h],A[r]
        iv=pow(A[r][c]%p,-1,p)
        A[r]=[(a*iv)%p for a in A[r]]
        for i in range(r+1,len(A)):
            if A[i][c]:
                s=A[i][c]
                A[i]=[(a-s*b)%p for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r
def rank_q(A):
    A=[[Fraction(a) for a in r] for r in A];r=0
    for c in range(len(A[0])):
        h=next((h for h in range(r,len(A)) if A[h][c]),None)
        if h is None: continue
        A[r],A[h]=A[h],A[r]; f=A[r][c]
        A[r]=[a/f for a in A[r]]
        for i in range(r+1,len(A)):
            if A[i][c]:
                s=A[i][c]; A[i]=[a-s*b for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r
for d in range(5):
    A=mat(d); A_r=rank_q(A); Am=rank_mod(A,101)
    assert Am==A_r
    print(f"degree {d}: unknowns={len(A[0])}, equations={len(A)}, rank={A_r}, nullity={len(A[0])-A_r}")
    if d<=2: assert A_r==len(A[0])
    if d==3: assert len(A[0])-A_r==5
print("Static exchange of independently gauge-invariant analytic local currents is O(|q|^2), not O(|q|^-2).")
