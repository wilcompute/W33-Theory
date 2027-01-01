"""Exact restricted H^0(V(-1)) on the Fermat pair-line set. No instanton amplitude assumed."""
from pathlib import Path
import json,itertools as it,sys
from collections import Counter
import sympy as sp
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'causal_holonomy_20270101/matter'))
from exterior import FP,GP,BD
K=sp.QQ.cyclotomic_field(5)
z=K.unit
assert z**5==K.one
def rank(A):
    A=[list(row) for row in A]
    r=0
    for j in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][j]),None)
        if i is None:continue
        A[i],A[r]=A[r],A[i]
        for k in range(r+1,len(A)):
            if A[k][j]:
                q=A[k][j]/A[r][j]
                A[k]=[a-q*b for a,b in zip(A[k],A[r])]
        r+=1
    return r
def test(U,V):
    # z=U+t V. Each coordinate here has a single term.
    def evaluate(poly):
        a=[K.zero]*3
        for m,v in poly:
            val=K.convert(v); d=0
            for i,k in enumerate(m):
                if k:
                    if V[i]:d+=k
                    val*=(U[i]+V[i])**k
            a[d]+=val
        return a
    g=list(map(evaluate,GP))
    f=[[evaluate(y) for y in row] for row in FP]
    # bplus_j = g_j,1 + t g_j,2. Its complement is g_j,0/t.
    L=[];X=[]
    for row in f:
        b=[K.zero]*4
        c=[K.zero]*4
        for a,v in zip(row,g):
            for i,j in it.product(range(3),range(3)):
                if not a[i] or not v[j]:continue
                if j:b[i+j-1]+=a[i]*v[j]
                else:c[i]+=a[i]*v[j]
        assert b[2:]==[K.zero]*2 and not c[0] and all(b[i]+c[i+1]==K.zero for i in range(3))
        for k in (0,1):
            L.append([r[k] for r in row[:5]]+[b[k]])
            X.append([r[k] for r in row[:5]])
    return [5-rank(X),6-rank(L)]
def main():
    out=[]
    for missing in range(5):
        a,*rest=sorted(set(range(5))-{missing})
        for b in rest:
            c,d=sorted(set(rest)-{b})
            vals=[]
            for m in range(5):
                U=[K.zero]*5;V=U.copy()
                U[a]=K.one;U[b]=-K.one
                V[c]=K.one;V[d]=-z**m
                vals.append(test(U,V))
            out.append([missing,a,b,c,d,vals])
    print(Counter(tuple(v) for *_,vs in out for v in vs))
    print([(x[0],x[2],x[-1][0]) for x in out])
    (p/'lines.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
