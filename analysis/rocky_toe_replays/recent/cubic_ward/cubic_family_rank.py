"""Exact rank certificate for independent weights on the eight inverse/determinant ΓΓ monomials."""
from cubic_ward import *
from math import prod

def pieces(C,D,A,B,G):
    x=y=0
    for ((m,n),u),((r,a),v),((s,b),w) in product(A.items(),B.items(),G.items()):
        if u*v*w:
            x+=u*v*w*C[a,m,s]*D[b,n,r]
            y+=u*v*w*C[a,m,n]*D[b,r,s]
    return x,y
def dotted(ps):
    ans=[F(0)]*8
    for a,b,c in permutations(range(3)):
        L=ps[a][0]; C=ps[b][1]; D=ps[c][1]
        raised={(i,j):sign[i]*sign[j]*v for (i,j),v in L.items() if v}
        tr=sum(L[i,i]*sign[i] for i in I)
        choices=[(eta,eta,eta),(raised,eta,eta),(eta,raised,eta),(eta,eta,raised)]
        for i,(A,B,G) in enumerate(choices):
            p=pieces(C,D,A,B,G)
            s=half*tr if i==0 else 1
            for j in range(2):ans[2*i+j]+=s*p[j]
    return ans
def gauged(modes,vs,order):
    out=[]
    for q,v in zip(modes,vs):
        co=[c*(1+s*s/2) if order==4 else c for c,s in q]
        qm=[2*s*(1+s*s/6) if order==4 else 2*s for c,s in q]
        out.append(prep(qm,co,pure(qm,v)))
    return dotted(out)
def rank(rows):
    A=[list(map(F,r)) for r in rows]; j=0; piv=[]
    for k in range(8):
        h=next((h for h in range(j,len(A)) if A[h][k]),None)
        if h is None:continue
        A[h],A[j]=A[j],A[h]; t=A[j][k]; A[j]=[x/t for x in A[j]]
        for i in range(len(A)):
            if i!=j and A[i][k]:
                s=A[i][k]; A[i]=[x-s*y for x,y in zip(A[i],A[j])]
        j+=1;piv.append(k)
    return j,A[:j],piv
def target_rows():
    rng=Random(321)
    for _ in range(5):
        p=[rng.randint(-2,2) for i in I];q=[rng.randint(-2,2) for i in I];r=[-x-y for x,y in zip(p,q)]
        HH=[]
        for i in range(3):
            h={}
            for j in I:
                for k in range(j,4): h[j,k]=h[k,j]=rng.randint(-2,2)
            HH.append(h)
        yield dotted([prep(x,[1]*4,h) for x,h in zip([p,q,r],HH)])
for order in (2,4):
    rng=Random(813)
    rows=[]
    for _ in range(18):
        a,b=[[F(rng.randint(-3,3),13) for i in I] for j in range(2)]
        v=[[rng.choice((-1,1)) for i in I] for j in range(3)]
        rows.append(gauged(modes_exact(a,b),v,order))
    rr,red,piv=rank(rows)
    weights=[1,-1,-1,1,-1,1,-1,1]
    goals=list(target_rows())
    print('order',order,'rank',rr,'pivots',piv,'rank with 5 continuum rows',rank(rows+goals)[0])
    print('RREF');print(*[list(map(str,x)) for x in red],sep='\n')
    print('Einstein target probe values',[sum(c*g for c,g in zip(weights,row)) for row in goals])
    assert rank(rows+goals)[0]==rr 
    assert any(sum(c*g for c,g in zip(weights,row)) for row in goals)
