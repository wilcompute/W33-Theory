from nodes import *
from collections import Counter
def universal(m):
    from sectors import C
    M=sum((C(np.eye(3,dtype=int)[i]).imag.astype(int)*(i+1) for i in range(3)))
    options={}
    for i,j in it.combinations(range(4*m),2):
        u,v=i//m,j//m
        t0=int(M[u,v])
        options[i,j]=[]
        if not t0:continue
        P=t[u]@t[v] if m==5 else R[u,v]
        if P[i%m,j%m]:options[i,j].append(t0)
        if i%m==j%m:options[i,j].append(-int(np.sign(t0))*(3+abs(t0)))
    @lru_cache(None)
    def rec(mask):
        if not mask:return {0:1}
        i=(mask&-mask).bit_length()-1
        a=mask^(1<<i)
        result=Counter()
        for j in range(i+1,4*m):
            if a>>j&1:
                for k in options[i,j]:
                 offset=16**(abs(k)-1)
                 sign=(1 if k>0 else -1)*(-1)**((a% (1<<j)).bit_count())
                 for idx,v in rec(a^(1<<j)).items():result[idx+offset]+=v*sign
        return {k:v for k,v in result.items() if v}
    vs=s.symbols('a b c d e f')
    P=rec((1<<(4*m))-1)
    print(len(P),rec.cache_info(),flush=True)
    F=s.Poly.from_dict({tuple(k//16**i%16 for i in range(6)):v for k,v in P.items()},*vs)
    G=s.exquo(F,s.Poly(sum((vs[i]-vs[i+3])**2 for i in range(3)),*vs))
    print(len(G.terms()),flush=True)
    return G
def mid(G):
    z=s.symbols("A B C x y z")
    H=Counter()
    from math import comb
    for k,v in G.terms():
        for j in it.product(*(range(i+1) for i in k)):
            u=tuple(j[i]+j[i+3] for i in range(3))
            w=tuple(k[i]+k[i+3]-u[i] for i in range(3))
            H[w+u]+=int(v)*(-1)**sum(j[3:])*int(s.prod(comb(a,b) for a,b in zip(k,j)))
    for l in sorted(set(sum(k[3:]) for k,v in H.items() if v)):
        f=s.Poly.from_dict({k:v for k,v in H.items() if sum(k[3:])==l},*z)
        yield l,f.as_expr()
if __name__=='__main__':
    A,B,C,x,y,z=s.symbols("A B C x y z")
    U=A*x+B*y+C*z
    L=x*x+y*y+z*z
    F=dict(mid(universal(5)))
    assert all(s.rem(g-(16*L**4 if l==8 else 0),U,z)==0 for l,g in F.items())
    G=dict(mid(universal(6)))
    Q=s.prod(A*A+B*B+C*C-i*A*B-j*A*C-i*j*B*C for i,j in it.product([-1,1],repeat=2))
    assert s.rem(G[2]-36*L*Q,U,z)==0
    out={}
    for l,g in G.items():
        # Exact midpoint drift on the plane orthogonal to x=(t,-t,0)
        b,t0=s.symbols("b t")
        out[l]=str(s.factor(g.subs({A:1,B:1,C:b,x:t0,y:-t0,z:0})))
    out["sum"]=str(s.factor(sum(s.sympify(v) for v in out.values())))
    print(out)
    (p/'midpoint.json').write_text(json.dumps(out,indent=2)+'\n')
