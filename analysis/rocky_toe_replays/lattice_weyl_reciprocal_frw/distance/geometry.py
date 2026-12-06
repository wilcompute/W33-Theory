"""Emit an exact binary parity check and gauge rows for C++ distance search."""
from itertools import product, combinations
def basis(rows):
    d={}
    for v in rows:
        while v:
            j=v.bit_length()-1
            if j not in d:
                d[j]=v; break
            v^=d[j]
    return d
def pg3():
    pts=sorted({tuple((v*pow(next(w for w in x if w),-1,3))%3 for v in x)
                for x in product(range(3),repeat=4) if any(x)})
    idx={x:j for j,x in enumerate(pts)}
    X=[0]*40; Z=[0]*40; n=0; lines=[]
    for j,k in combinations(range(4),2):
        free=[(a,i) for a,p in enumerate((j,k)) for i in range(p+1,4) if i not in (j,k)]
        for f in product(range(3),repeat=len(free)):
            r=[[0]*4 for _ in range(2)]
            r[0][j]=r[1][k]=1
            for (a,i),v in zip(free,f):r[a][i]=v
            a,b=r
            L=[tuple(b)]+[tuple((x+t*y)%3 for x,y in zip(a,b)) for t in range(3)]
            lines.append(tuple(sorted(L)))
            for p in L:X[idx[p]]|=1<<n
            for i,p in enumerate(pts):
                if not any(sum(w*z for w,z in zip(p,u))%3 for u in r): Z[i]|=1<<n
            n+=1
    return n,X,Z,lines
n,X,Z,lines=pg3()
assert n==130
R=basis(x^X[0] for x in X)
U=basis(X+Z)
assert len(R)==38 and len(U)==40
S=sorted(R.keys())
def hx(x): return ' '.join(format((x>>i)&((1<<64)-1),'x') for i in (0,64,128))
if __name__=="__main__":
    print(n,len(R),len(U),len(S))
    for v in list(R.values())+list(U.values()):print(hx(v))
    print(*S)
