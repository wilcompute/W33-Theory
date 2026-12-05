from itertools import combinations
from collections import defaultdict, Counter
from random import Random

def bits(x):
    while x:
        i=x&-x;yield i.bit_length()-1;x^=i

def space(xs):
    s=[0]
    for x in xs:s.extend([y^x for y in s])
    return sum(1<<x for x in s)

def basis(u):
    a=[];s=1
    for x in bits(u):
        if not (s>>x)&1:
            a.append(x);s|=sum(1<<(x^y) for y in bits(s))
    return a

def hypers(u):
    a=[0]
    for b in basis(u):a.extend([x^b for x in a])
    return [sum(1<<x for j,x in enumerate(a) if (j&i).bit_count()%2==0) for i in range(1,len(a))]

def polar(m):
    n=1<<(2*m); mask=(1<<m)-1
    sing={x for x in range(n) if ((x>>m)&(x&mask)).bit_count()%2==0}
    permitted={x:sum(1<<y for y in sing if x^y in sing) for x in sing}
    cur={1:sum(1<<x for x in sing)}
    for _ in range(m):
        nxt={}
        for s,can in cur.items():
            for x in bits(can&~s):
                t=s|sum(1<<(x^y) for y in bits(s))
                nxt[t]=can&permitted[x]
        cur=nxt
    e=space([1<<j for j in range(m)])
    return {x:(-1)**((x&e).bit_count().bit_length()-1) for x in cur}

def verify_lower(w):
    h=defaultdict(int)
    for a,s in w.items():
        for b in hypers(a):h[b]+=s
    assert all(v%3==0 for v in h.values())

def verify_upper(w,m):
    def dual(u):
        a=basis(u);mask=(1<<m)-1
        return sum(1<<j for j in range(1<<(2*m))
                   if all((((j>>m)&(x&mask))^((x>>m)&(j&mask))).bit_count()%2==0 for x in a))
    verify_lower({dual(a):s for a,s in w.items()})

def trans(a,b,n):
    # I + a b^T with a dot b=0.
    assert (a&b).bit_count()%2==0
    return [x^a if (x&b).bit_count()%2 else x for x in range(n)]

def act(g,w):
    return {sum(1<<g[x] for x in bits(u)):v for u,v in w.items()}

def search(m):
    w=polar(m);verify_lower(w);verify_upper(w,m)
    n=1<<(2*m);r=Random(32)
    best={};s=Counter()
    for k in range(1,10):
        for _ in range(100):
            g=list(range(n)); factors=[]
            for j in range(k):
                a=r.randrange(1,n); b=r.randrange(1,n)
                while (a&b).bit_count()%2:b=r.randrange(1,n)
                h=trans(a,b,n);g=[h[x] for x in g];factors.append((a,b))
            z=act(g,w)
            c=sum(v*w[t] for t,v in z.items() if t in w)
            size=len(z.keys()&w.keys())
            s[(k,c%3)]+=1
            if c%3 and size>best.get('intersection',-1):
                verify_lower(z)
                best=dict(intersection=size,pairing=c,transvections=factors,k=k,union=len(w)+len(z)-size)
    return dict(m=m,weight=len(w),best=best,summary=dict((str(k),v) for k,v in s.items()))

def restricted_rank(w, checks):
    lookup={}
    piv={}
    for u in sorted(w):
        a=sum(1<<lookup.setdefault(v,len(lookup)) for v in checks(u)); b=0
        while a|b:
            k=(a|b).bit_length()
            if k not in piv:
                piv[k]=(a,b) if a.bit_length()==k else (b,a)
                break
            c,d=piv[k]
            if a.bit_length()==k:c,d=d,c
            a,b=(a&~(c|d))|(c&~(a|b))|(b&d),(b&~(c|d))|(d&~(a|b))|(a&c)
    return len(piv)

def exact_certificate():
    m=4
    x=polar(m); z=act(trans(144,7,256),act(trans(94,6,256),x))
    assert len(x)==len(z)==270
    overlap=x.keys()&z.keys()
    assert len(overlap)==14 and all(x[u]==z[u] for u in overlap)
    # Take TWO logical Pauli sectors on the same signed chain, rescaling Z by 2.
    w={u:x.get(u,0)-z.get(u,0) for u in x.keys()^z.keys()}
    verify_lower(w);verify_upper(w,m)
    assert len(w)==512 and sum(c*c for c in w.values())%3==2
    mask=(1<<m)-1
    def dual(u):
        a=basis(u)
        return sum(1<<j for j in range(1<<(2*m))
                   if all((((j>>m)&(t&mask))^((t>>m)&(j&mask))).bit_count()%2==0 for t in a))
    low=restricted_rank(w,hypers)
    up=restricted_rank(w,lambda u:hypers(dual(u)))
    assert low==up==511
    contact=defaultdict(list)
    for u in w:
        for v in hypers(u):contact[v].append(u)
    seen={next(iter(w))}
    todo=list(seen)
    for u in todo:
        for v in hypers(u):
            for t in contact[v]:
                if t not in seen:seen.add(t);todo.append(t)
    assert len(seen)==512
    print(dict(weight=len(w),X_rank=low,Z_rank=up,pairing=sum(2*c*c for c in w.values())%3,contact_connected=True))

if __name__=='__main__':
    import json,sys
    if len(sys.argv)>1:
        print(json.dumps(search(int(sys.argv[1])),indent=2))
    else:
        exact_certificate()
