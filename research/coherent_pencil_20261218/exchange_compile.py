"""Pure Hurwitz words for a selected symplectic embedding of the tomotope."""
import json
import numpy as np
from pathlib import Path
from itertools import product
from math import prod
root=Path(__file__).parent

def inv(A):
    n=len(A)
    a=np.column_stack([A,np.eye(n,dtype=int)])%3
    for i in range(n):
        j=i+np.flatnonzero(a[i:,i])[0]
        a[[i,j]]=a[[j,i]]
        a[i]=a[i]*a[i,i]%3
        u=a[:,i].copy()
        u[i]=0
        a=(a-u[:,None]*a[i])%3
    return a[:,n:]

n=12
I=np.eye(n,dtype=int)
P=np.triu(np.ones_like(I),1)
P=(P-P.T)%3
J=inv(P)
def trans(v):return (I+np.outer(v,v@J))%3

def generators():
    # Time-ordered symbols 1,...,12. The first crosses the cap FOUR times.
    H=[]
    for i in range(n):
        h=I.copy()
        if i==0:h[1:,0]=-1
        else:h[i-1:i+1,i-1:i+1]=[[2,-1],[1,0]]
        H.append(h@h%3)
    assert all(np.array_equal(a.T@J@a%3,J) for a in H)
    assert all(np.array_equal(a@a@a%3,I) for a in H)
    return H

def dar():
    xs=[];ys=[]
    todo=list(I)
    while todo:
        x=todo.pop(0)
        j=next(i for i,y in enumerate(todo) if x@J@y%3)
        y=todo.pop(j)
        y=y*(x@J@y%3)%3
        todo=[(z-(z@J@y)*x+(z@J@x)*y)%3 for z in todo]
        xs.append(x);ys.append(y)
    return np.array(xs+ys).T

def reverse(w):return [-x for x in reversed(w)]
def main():
    H=generators()
    D=dar()
    std=D.T@J@D%3
    assert np.array_equal(std[:6,6:],I[:6,:6]) and not std[:6,:6].any() and not std[6:,6:].any()
    moves={i+1:a for i,a in enumerate(H)}
    moves.update({-i:inv(m) for i,m in list(moves.items())})
    def evaluate(w):
        m=I
        for k in w:m=moves[k]@m%3
        return m
    # Store a shortest signed generator path to each direction, vectorized by frontier.
    tag=3**np.arange(n)
    v=(I[0]+I[1])%3
    start=int(v@tag)
    parent=np.full(3**n,-1,int)
    how=np.zeros_like(parent)
    parent[start]=start
    ids=np.array([start])
    depth=0
    while len(ids):
        a=(ids[:,None]//tag)%3
        new=[]
        for k,g in moves.items():
            z=(a@g.T%3)@tag
            keep=parent[z]<0
            parent[z[keep]]=ids[keep]
            how[z[keep]]=k
            new.append(z[keep])
        ids=np.concatenate(new)
        depth+=1
    assert (parent[1:]>=0).all()
    base=next(k for k in (2,-2) if np.array_equal(moves[k],trans(v)))
    def pulse(x,power):
        j=int(x@tag)
        back=[]
        while j!=start:
            back.append(int(how[j]));j=parent[j]
        return [-i for i in back]+[base if power%3==1 else -base]+back[::-1]
    def compile_matrix(target):
        # Reduce in a Darboux basis, fixing each previous vector.
        m=target.copy()
        w=[]
        for j in [k for i in range(6) for k in [i,i+6]]:
            y=D[:,j]
            a=m@y%3
            if np.array_equal(a,y):continue
            path=[y]
            if not a@J@y%3:
                for r in range(j%6,6):
                    for u in product(range(3),repeat=2):
                        z=(a+u[0]*D[:,r]+D[:,j%6+6]+u[1]*D[:,r+6])%3
                        if j>=6:
                            z=(a+u[0]*D[:,j%6])%3
                        if a@J@z%3 and z@J@y%3:
                            path=[z,y];break
                    if len(path)==2:break
            for b in path:
                dx=(b-a)%3
                power=int(dx@J@a%3)
                assert power
                block=pulse(dx,power)
                m=evaluate(block)@m%3
                w+=block
                assert np.array_equal(m@y%3,b)
                a=b
        assert np.array_equal(m,I)
        out=reverse(w)
        assert np.array_equal(evaluate(out),target)
        return out
    split=json.loads((root/'lift_split.json').read_text())
    flags=json.loads((root/'flag_register.json').read_text())
    mats=[np.array(g['matrix'])*s%3 for g,s in zip(split['generators'],flags['section'])]+[2*I[:6,:6]]
    compiled=[]
    for M in mats:
        T=np.zeros_like(I)
        T[:6,:6]=M.T
        T[6:,6:]=inv(M)
        w=compile_matrix(D@T@inv(D)%3)
        compiled.append(dict(row=M.tolist(),word=w,crossings=sum(4 if abs(k)==1 else 2 for k in w)))
    print(json.dumps(dict(order=3**36*prod(3**(2*i)-1 for i in range(1,7)),
        orbit=int((parent>=0).sum()),signed_radius=depth-1,darboux=D.tolist(),compiled=compiled)))
if __name__=='__main__':main()
