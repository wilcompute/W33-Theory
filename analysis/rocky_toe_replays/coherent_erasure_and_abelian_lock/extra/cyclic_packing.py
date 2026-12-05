from itertools import combinations

def v(a,b,d):
    n=2**(d+1)-1; a=(b-a)%n
    s=1 if a<n/2 else -1
    return tuple(s*((min(a,n-a)>>k)&1) for k in range(d))
def wind(t,d):
    a,b,c=t
    return tuple(sum(x) for x in zip(v(a,b,d),v(b,c,d),v(c,a,d)))
def norm(a,n):
    a%=n
    return min(a,n-a)
def cover(d):
    n=2**(d+1)-1; M=n//2
    D=set(range(1,M+1))
    opts=[]
    if n%3==0:
        a=n//3
        opts=[(0,a,2*a)]
        assert any(wind(opts[0],d))
        D.remove(a)
    cand={}
    for a,b in combinations(range(1,n),2):
        t=(0,a,b)
        S=tuple(sorted((norm(a,n),norm(b-a,n),norm(b,n))))
        if len(set(S))==3 and set(S)<=D and any(wind(t,d)):
            cand[S]=t
    def rec(D,cs):
        if not D:return []
        opts={e:[] for e in D}
        for S in cs:
            for e in S:opts[e].append(S)
        for S in sorted(min(opts.values(),key=len)):
            T=set(S)
            a=rec(D-T,[x for x in cs if not T.intersection(x)])
            if a is not None:return [S]+a
        return None
    c=rec(D,list(cand))
    if c is None:return None
    return opts+[cand[S] for S in c]

def verify(d,opts):
    n=2**(d+1)-1
    ts={tuple(sorted((i+a)%n for a in t)) for t in opts for i in range(n)}
    es=[e for t in ts for e in combinations(t,2)]
    assert len(es)==len(set(es))==n*(n-1)//2
    for t in ts:
        z=wind(t,d)
        assert any(z)
        # Period coordinates in basis ((n,0,...), (-2,1,...), ...).
        k=sum(x*(1<<i) for i,x in enumerate(z))
        assert k%n==0 and any(x%3 for x in (k//n,*z[1:]))
    return len(ts)
if __name__=='__main__':
    for d in range(2,9):
        a=cover(d)
        if a is None: print(d,"no cyclic packing under searched difference form",flush=True)
        else:print(d,verify(d,a),a,flush=True)

def csaszar_controls():
    E=list(combinations(range(7),2))
    T=[t for t in combinations(range(7),3) if any(wind(t,2))]
    M=[sum(1<<E.index(e) for e in combinations(t,2)) for t in T]
    assert len(T)==21
    assert all(sum((m>>i)&1 for m in M)==3 for i in range(21))
    def packing(j,m):
        ans=[]
        for i in range(j,len(M)):
            if not (m&M[i]):
                a=packing(i+1,m|M[i])+[i]
                if len(a)>len(ans):ans=a
        return ans
    p=packing(0,0)
    assert len(p)==6
    for k in range(22):
        Snext=None
        for S in combinations(range(21),k):
            s=sum(1<<i for i in S)
            if all(m&s for m in M):
                Snext=S;break
        if Snext is not None:
            assert k==9
            print("d2 maximum packing",len(p),[T[i] for i in p])
            print("d2 min target-4 additions",k,[E[i] for i in Snext])
            break
if __name__=='__main__':csaszar_controls()

def integrality():
    from itertools import combinations_with_replacement,permutations
    import sympy as s
    E=list(combinations(range(7),2))
    T=[t for t in combinations(range(7),3) if any(wind(t,2))]
    A=s.Matrix([[int(set(e)<=set(t)) for e in E] for t in T])
    assert A.det()==-576
    B=A.inv()
    L=int(s.ilcm(*[x.q for x in B]))
    assert L==18
    num=[[int(L*B[j,i]) for i in range(21)] for j in range(21)]
    best={}
    for r in [1,2]:
        for extra in [0,1]:
            good=[]
            for I in combinations_with_replacement(range(21),3*extra):
                y=[r*(L//3)+sum(row[i] for i in I) for row in num]
                if all(k%L==0 for k in y):good.append([k//L for k in y])
            assert len(good)==(7 if (r,extra)==(2,1) else 0)
            print("d2 target mod3, excess above averaging bound, integer candidates",r,extra,len(good))
            if good:best[r]=good[0]
    x=best[2]
    assert set(x)=={0,1} and sum(x)==15
    assert min(A*s.Matrix([1+k for k in x]))==5
    lens=dict(zip(E,[1+k for k in x]))
    w=[]
    for t in permutations(range(7),4):
        f=list(zip(t,t[1:]+t[:1]))
        z=tuple(sum(a) for a in zip(*(v(a,b,2) for a,b in f)))
        if any(z):w.append(sum(lens[tuple(sorted(e))] for e in f))
    assert min(w)==6
    print("d2 certified target-5 lengths",[1+k for k in x])
if __name__=='__main__':integrality()
