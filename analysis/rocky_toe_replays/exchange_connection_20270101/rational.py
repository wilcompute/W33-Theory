"""Characteristic-zero test of Pass 13197 in the slice ring."""
import itertools as it, json
from pathlib import Path
import sympy as s
from functools import lru_cache
x=s.symbols('x1:5')
@lru_cache(None)
def M(d,c):
    return [s.prod(x[i] for i in j) for j in it.combinations_with_replacement(range(4),d) if sum(i+1 for i in j)%5==c%5]
def coeff(f,T):
    z=s.Poly(f,*x)
    return [z.coeff_monomial(m) for m in T]
def run(seed):
    from random import Random
    rng=Random(seed)
    def rnd(d,c):return sum(rng.choice([-3,-2,-1,1,2,3])*v for v in M(d,c))
    A=s.zeros(4)
    for i,j in it.combinations(range(4),2):
        A[i,j]=rnd(2,-1-i-j)
        A[j,i]=-A[i,j]
    f=list(A*s.Matrix(x))+[rnd(3,1)]
    ch=[0,4,3,2,1]
    def block(d,c):
        T=M(d,c)
        rows=[coeff(m*b,T) for b,q in zip(f,ch) for m in M(d-3,c-q)]
        return T,s.Matrix(rows)
    K=[];Z={}
    for c in range(5):
        T,B=block(6,c)
        N=B.nullspace()
        if len(N)!=int(c>0):return
        if c:
            Z[c]=dict(zip(T,N[0]))
            K.append([Z[c][x[c-1]*v**5] for v in x])
    G=s.Matrix(K)
    W=G[[0,2],:]
    v=sum((rng.randint(1,6)*z for z in W.nullspace()),s.zeros(4,1))
    if not all(v) or [bool(q) for q in G*v]!=[False,True,False,True]:return
    v=v*s.ilcm(*[z.q for z in v])
    v=v/s.igcd(*v)
    Q=sum(a*b**5 for a,b in zip(v,x))
    B={}
    for c in range(5):
        T,L=block(3,c)
        B[c]=[m for j,m in enumerate(T) if j not in L.rref()[1]]
        assert len(B[c])==3
    tabs={}
    for name,i,j in [('up',0,3),('down',0,1),('lepton',4,2),('neutrino',4,4)]:
        Y=s.Matrix([[Z[(i+j)%5][a*b] for b in B[j]] for a in B[i]])
        if Y.rank()!=3:return
        tabs[name]=Y.tolist()
    print(seed,G.rank(),W.rank(),v,flush=True)
    return dict(seed=seed,cubics=list(map(str,f)),quintic=str(Q),basis=B,rank13=W.rank(),constraints=K,tables=tabs),f,Q,B,ch
if __name__=='__main__':
    for i in range(1,51):
        r=run(i)
        if r:
            Path(__file__).with_suffix('.json').write_text(json.dumps(r[0],default=str,indent=1)+'\n')
            break
    else:raise ValueError('no point')
