"""Exact GF(3) module ranks on binary Freudenthal torus covers.
No numerical rank, no Fourier diagonalization in characteristic dividing volume."""
import sympy as sp
import math,json,sys,time
from collections import Counter,defaultdict
from itertools import product
p=sp.symbols('px py pz'); P=sum(x*x for x in p)
R=sp.Matrix([[0,-p[2],p[1]],[p[2],0,-p[0]],[-p[1],p[0],0]])
def basis(s): return [(a,b,s-a-b) for a in range(s+1) for b in range(s+1-a)] if s>=0 else []
def symbol(s):
    B=basis(s); d=len(B); idx={q:i for i,q in enumerate(B)}; A=sp.zeros(d)
    for j,b in enumerate(B):
        for k,i in product(range(3),repeat=2):
            if i==k or not b[k]:continue
            c=list(b);c[k]-=1;c[i]+=1;A[idx[tuple(c)],j]+=b[k]*R[i,k]
    C=A
    for m in range(1,s): C=(C*(A*A+m*m*P*sp.eye(d))).applyfunc(sp.expand)
    div=math.factorial(2*s-1)//2**(s-1)
    K=C.applyfunc(lambda v:sp.expand(v/div))
    assert all(co.is_Integer for v in K for co in sp.Poly(v,*p).coeffs())
    G=sp.zeros(d,len(basis(s-1))+len(basis(s-2)))
    for j,b in enumerate(basis(s-1)):
        for k in range(3):
            c=list(b);c[k]+=1;G[idx[tuple(c)],j]+=p[k]
    for j,b in enumerate(basis(s-2),len(basis(s-1))):
        for k in range(3):
            c=list(b);c[k]+=2;G[idx[tuple(c)],j]+=1
    assert (K*G).applyfunc(sp.expand)==sp.zeros(d,G.cols)
    return K,G
def conv(a,b,mods):
    c=defaultdict(int)
    for x,v in a.items():
        for y,w in b.items():
            z=tuple((i+j)%m for i,j,m in zip(x,y,mods))
            c[z]=(c[z]+v*w)%3
    return {x:v for x,v in c.items() if v}
def assemble(M,m,centered=True):
    mods=(15*m,m,m); h=tuple(pow(2,-1,q) if q>1 else 0 for q in mods)
    shifts=[(1,0,0),(2,1,0),(4,0,1)]
    if centered:shifts=[tuple(x*y%q for x,y,q in zip(e,h,mods)) for e in shifts]
    power=[]
    for e in shifts:
        d=defaultdict(int)
        d[tuple(x%q for x,q in zip(e,mods))]+=1
        d[tuple(-x%q for x,q in zip(e,mods))]-=1
        v=[{(0,0,0):1}]
        for j in range(7):v.append(conv(v[-1],d,mods))
        power.append(v)
    columns=[]
    for j in range(M.cols):
        c=[]
        for i in range(M.rows):
            acc=defaultdict(int)
            for ex,coef in sp.Poly(M[i,j],*p).terms():
                if not coef%3:continue
                a=conv(conv(power[0][ex[0]],power[1][ex[1]],mods),power[2][ex[2]],mods)
                for x,v in a.items():acc[x]=(acc[x]+int(coef)*v)%3
            c.extend((i,x,v) for x,v in acc.items() if v)
        columns.append(c)
    return mods,columns
def rank_matrix(M,m):
    mods,C=assemble(M,m); N=math.prod(mods)
    points=list(product(*(range(q) for q in mods)))
    piv={}
    for col in C:
        for t in points:
            a=b=0
            for i,(x,y,z),v in col:
                q=(((t[0]+x)%mods[0])*mods[1]+(t[1]+y)%mods[1])*mods[2]+(t[2]+z)%mods[2]+i*N
                if v==1:a|=1<<q
                else:b|=1<<q
            while a or b:
                h=(a|b).bit_length()-1
                if h not in piv:
                    if (b>>h)&1:a,b=b,a
                    piv[h]=(a,b);break
                c,d=piv[h]
                if (a>>h)&1:c,d=d,c
                u=a|b; v=c|d
                a,b=(a&~v)|(c&~u)|(b&d),(b&~v)|(d&~u)|(a&c)
    return len(piv)
def main():
    out=[]
    for s in (1,2,3,4):
        K,G=symbol(s)
        for m in map(int,sys.argv[1:] or [1,3]):
            N=15*m**3
            rk=rank_matrix(K,m); rg=rank_matrix(G,m)
            row=dict(spin=s,refinement=m,vertices=N,components=K.rows,rank_filter=rk,rank_gauge=rg,
                     middle_homology=K.rows*N-rk-rg,real_nonzero_momentum_rank=2*(N-1),expected_only_uniform_homology=2*s+1)
            out.append(row);print(json.dumps(row),file=sys.stderr,flush=True)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
