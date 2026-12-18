"""Compact Laurent witnesses of minimal axial scalar charge hops."""
import numpy as np,json
from pathlib import Path
from itertools import combinations_with_replacement,product
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
e=np.vstack([np.zeros(3,int),np.eye(3,dtype=int)])
def symbols():
    for i,j in combinations_with_replacement(range(3),2):
        P={}
        for a,b,c in product(range(4),repeat=3):
            k=tuple(e[a]+e[b]-e[c])
            P[k]=P.get(k,0)+T[a,i]*(T[b,j]-T[a,j])
        for a in range(4):
            k=tuple(e[a])
            P[k]=P.get(k,0)+16*T[a,i]*T[a,j]
        yield {k:v*(1+int(i!=j)) for k,v in P.items() if v}
def run(p):
    basis={}
    ops=[]
    def add(t,u,c):
        for k,v in u.items():
            x=(t.get(k,0)+v*c)%p
            if x:t[k]=x
            else:t.pop(k,None)
    def reduce(t,co):
        while t:
            i=min(t)
            if i not in basis:break
            u,a=basis[i]
            m=-t[i]
            add(t,u,m)
            add(co,a,m)
    def key(x):return tuple(int(i) for i in x)
    for r in range(4):
        for x in product(range(-r,p+r),range(-r,r+1),range(-r,r+1)):
            for j,P in enumerate(symbols()):
                t={key(x+np.array(k)):v%p for k,v in P.items() if v%p}
                co={(x,j):1}
                reduce(t,co)
                if t:
                    i=min(t)
                    m=pow(int(t[i]),-1,p)
                    basis[i]=({k:v*m%p for k,v in t.items()},{k:v*m%p for k,v in co.items()})
        t={(0,0,0):1,(p,0,0):-1}
        co={}
        reduce(t,co)
        if not t:
            q={}
            for (x,j),m in co.items():
                add(q,{key(x+np.array(k)):v for k,v in list(symbols())[j].items()},m)
            assert q=={(0,0,0):p-1,(p,0,0):1}
            print(p,r,len(co),flush=True)
            return dict(p=p,radius=r,steps=[[list(x),j,int(m)] for (x,j),m in co.items()])
    raise ValueError(p)
Path(__file__).with_suffix('.json').write_text(json.dumps([run(p) for p in [3,5,7]],indent=2)+'\n')
