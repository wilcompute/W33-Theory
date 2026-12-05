"""Exact punctured kernels for binary Pascal-incidence ports; no ambient matrix."""
import functools, json

def compute(n):
    m=n//2; Q=1<<n; N=Q-1
    def vect(v):
        while v:
            t=v&-v; yield t.bit_length()-1; v^=t
    def frombasis(a):
        v=[0]
        for x in a:v.extend([u^x for u in v])
        return sum(1<<i for i in v)
    def basis(v):
        p=1; b=[]
        for x in vect(v):
            if not(p>>x&1): b.append(x);p|=sum(1<<(u^x) for u in vect(p))
        assert p==v
        return b
    def primitive():
        for c in range(1,Q,2):
            p=[1];h=1
            for i in range(1,N+1):
                h<<=1
                if h&Q:h^=Q+c
                if h==1:break
                p.append(h)
            if i==N:return c,p
        assert False
    poly,powers=primitive()
    log=[None]*Q
    for i,x in enumerate(powers):log[x]=i
    def mul(a,b):return powers[(log[a]+log[b])%N] if a and b else 0
    def shift(W,i):return sum(1<<(powers[(log[x]+i)%N] if x else 0) for x in vect(W))
    fprime=0
    for j in range(1,n+1,2):
        if poly>>j&1:fprime^=1<<(j-1)
    assert fprime
    def trace(x):
        z=0;y=x
        for _ in range(n):z^=y; y=mul(y,y)
        assert z in [0,1]
        return z
    pairing=[sum(1<<j for j in range(Q) if trace(mul(mul(i,j),powers[-log[fprime]%N]))) for i in range(Q)]
    one=frombasis([1<<j for j in range(m)])
    S=[shift(one,i) for i in range(N)]
    R=set(S);assert len(R)==N
    def dual(W):
        z=(1<<Q)-1
        for u in basis(W):z&=~pairing[u]
        return z
    assert all(dual(W)==S[-i%N] for i,W in enumerate(S))
    @functools.lru_cache(None)
    def sub(W):
        b=basis(W)
        return tuple(sorted(sum(1<<x for j,x in enumerate(vect_ordered(b)) if (j&t).bit_count()%2==0)
                            for t in range(1,1<<len(b))))
    def vect_ordered(b):
        v=[0]
        for x in b:v.extend([u^x for u in v])
        return v
    def ball(U):
        ans={U}
        for W in sub(U):
            rem=((1<<Q)-1)^U
            while rem:
                i=(rem&-rem).bit_length()-1
                v=sum(1<<(s^i) for s in vect(W))
                ans.add(W|v);rem^=v
        assert len(ans)==1+2*((1<<m)-1)**2
        return ans
    def add(a,b,c,d):
        return (a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c)
    def ker(cols):
        piv={};ks=[]
        for j,col in enumerate(cols):
            a,b,c,d=col,0,1<<j,0
            while a|b:
                h=(a|b).bit_length()
                if h not in piv:
                    piv[h]=(a,b,c,d) if a.bit_length()==h else (b,a,d,c)
                    break
                e,f,g,k=piv[h]
                if a.bit_length()==h:e,f,g,k=f,e,k,g
                a,b=add(a,b,e,f);c,d=add(c,d,g,k)
            else:ks.append((c,d))
        return ks
    def dot(x,y):
        a,b=x;c,d=y
        return ((a&c).bit_count()+(b&d).bit_count()-(a&d).bit_count()-(b&c).bit_count())%3
    def info(V,j,centers=None):
        L=sorted(V);lookup={u:i for i,u in enumerate(L)}
        checks={};cols=[]
        for U in L:
            col=sum(1<<checks.setdefault(W,len(checks)) for W in sub(U))
            cols.append(col)
        Z=ker(cols)
        if centers is not None:
            stars=set(W for U in centers for W in sub(U))
            a_cols=[sum(1<<i for i,U in enumerate(L) if W&U==W) for W in stars]
            expected=((1<<(n-m+1))-1)
            assert all(c.bit_count()==expected for c in a_cols)
            assert len(stars)-len(ker(a_cols))==len(Z)

        IX=[lookup[shift(dual(U),j)] for U in L]
        X=[tuple(sum(1<<IX[t] for t in vect(v)) for v in u) for u in Z]
        # Verify the lower-kernel basis on its Tanner rows; polarity maps it to the upper kernel.
        for p,q in Z:
            syn={}
            for A,sign in ((p,1),(q,2)):
                for i in vect(A):
                    for w in sub(L[i]):syn[w]=syn.get(w,0)+sign
            assert all(v%3==0 for v in syn.values())
        A=[]
        for x in X:
            digits=[dot(x,z) for z in Z]
            A.append([sum(1<<k for k,v in enumerate(digits) if v==c) for c in (1,2)])
        piv={}
        for a,b in A:
            while a|b:
                h=(a|b).bit_length()
                if h not in piv:piv[h]=(a,b) if a.bit_length()==h else (b,a);break
                c,d=piv[h]
                if a.bit_length()==h:c,d=d,c
                a,b=add(a,b,c,d)
        return [len(L),len(Z),len(X),len(piv)]
    B=ball(S[0])
    results=[]
    assert info(R,0)==[N,0,0,0]
    one_info=info(B|R,0,[S[0]] if n>=8 else None)
    for j in ([1,2,3,4,5,76,77] if n==10 else range(1,(N+1)//2)):
        T=B|{shift(U,j) for U in B}
        results.append([j,(S[0]&S[j]).bit_count()==(1<<(m-1)), info(R|T,j,[S[0],S[j]] if n>=8 else None)])
    pair=lambda V:[j for j,is_adj,w in V if w[-1]]
    adjacent=[j for j,is_adj,w in results if is_adj]
    special=[]
    for j in sorted(set(adjacent+pair(results))):
        T=B|{shift(U,j) for U in B}
        special.append([j,info(T,j),info(T-R,j)])
    wide=[]
    if n==8:
        V=R.copy()
        allCenters=[]
        for j in range(12):
            allCenters.append(S[j])
            V.update(shift(W,j) for W in B)
            current=info(V,j,allCenters)
            wide.append([j+1,*current])
    if n==6:
        assert pair(results)==adjacent==[1,5,6]
    if n==8:
        assert adjacent==[1,24,25] and not pair(results)
        assert all(row[2:]==[14*row[0]+1,14*row[0]+1,0] for row in wide)
    if n==10:
        assert [(S[0]&S[j]).bit_count() for j in range(1,6)]==[16,8,4,2,1]
        assert adjacent==[1,76,77] and not pair(results)
    return dict(n=n,primitive_polynomial_bits=poly|(1<<n),one_with_orbit=one_info,
                adjacency_offsets=adjacent,two_with_orbit=results,two_without_orbit=special,consecutive=wide)
if __name__=="__main__":
    import sys
    print(json.dumps(compute(int(sys.argv[1]) if len(sys.argv)>1 else 8),indent=2))
