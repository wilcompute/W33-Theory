import sympy as sp
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
import json,math

def leech():
    vals=list(range(-2,3))
    V=sp.Matrix([[sp.Rational(x,4)**i for x in vals] for i in range(5)]).inv()
    out={}
    for d in [0,1,2]:
        r=sp.Rational(d,4)
        @lru_cache(None)
        def moment(i,j):
            if min(i,j)<0 or (i+j)%2:return 0
            if i+j==0:return sp.Integer(196560)
            if i==0:return moment(j,0)
            return ((i-1)*moment(i-2,j)+j*r*moment(i-1,j-1))/(24+i+j-2)
        D=sp.Matrix(5,5,lambda i,j:moment(int(i),int(j))-(1+(-1)**(i+j))*(r**i+r**j))
        C=V*D*V.T
        assert sum(C)==196556 and all(t.is_integer and t>=0 for t in C)
        out[d]=[[int(x) for x in row] for row in C.tolist()]
    N=98280
    def entry(d,x,y):return out[d][x+2][y+2]
    n0,n1,n2=[sum(out[0][i+2])+(2 if i==0 else 0) for i in range(3)]
    n0//=2
    assert n0+n1+n2==N-1
    return dict(tables=out,neighbors=[n0,n1,n2],paths=N*n0*entry(0,2,2),
                trines=N*n1*entry(1,1,1)//6,negative=N*n2*entry(2,1,-1)//2)

def roots():
    R=[]
    for i,j in combinations(range(8),2):
        for s in [-1,1]:
            x=[0]*8
            x[i],x[j]=2,2*s
            R.append(x)
    R.extend(x for x in product([-1,1],repeat=8) if x[0]==1 and math.prod(x)==1)
    def dot(x,y):return sum(a*b for a,b in zip(x,y))
    out={}
    for n in [8,7,6]:
        B=[x for x in R if all(sum(x[i:i+2])==0 for i in range(6,6-(8-n),-1))]
        adj=[{j for j,y in enumerate(B) if abs(dot(x,y))==4} for x in B]
        out[n]=[len(B),sum(len(adj[i]&adj[j]) for i,j in combinations(range(len(B)),2) if j not in adj[i])]
    assert [x[0] for x in out.values()]==[120,63,36]
    return out

if __name__=='__main__':
    print(json.dumps(dict(roots=roots(),leech=leech()),indent=2))
