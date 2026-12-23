from plucker_repair import *
from bit_errors import columns,transpose,echelon,reduce
def hxweight(x):return (x[0]|x[1]).bit_count()
def syndadd(a,b):
    u=a[0]|a[1];v=b[0]|b[1]
    return ((a[0]&~v)|(b[0]&~u)|(a[1]&b[1]),(a[1]&~v)|(b[1]&~u)|(a[0]&b[0]))
def norm(x):
    a,b=x
    if not a|b:return x,1
    return ((b,a),2) if (b>>((a|b).bit_length()-1))&1 else ((a,b),1)
def pattern(idxcoeff):
    a=b=0
    for i,c in idxcoeff:
        if c%3==1:a|=1<<i
        elif c%3==2:b|=1<<i
    return a,b
def short_search(C,S,maxweight=4):
    # canonical one/two support syndromes modulo nonzero scalar, then meet pairs.
    piv=echelon(S);single={};pairs={};n=len(C);three=None
    def logical(pat):return reduce(pattern(pat),piv)!=(0,0)
    for i,c in enumerate(C):
        if not c[0]|c[1]:
            if logical([(i,1)]):return 1,[(i,1)]
        else:
            key,scale=norm(c);single.setdefault(key,[]).append([(i,scale)])
    for i in range(n):
        for j in range(i+1,n):
            for c in (1,2):
                s=syndadd(C[i],C[j] if c==1 else C[j][::-1])
                if not s[0]|s[1]:
                    if logical([(i,1),(j,c)]):return 2,[(i,1),(j,c)]
                    continue
                key,scale=norm(s);p=[(i,scale),(j,c*scale%3)]
                for other in single.get(key,[]):
                    m={k:v for k,v in p}
                    for k,v in other:m[k]=(m.get(k,0)-v)%3
                    w=[(k,v) for k,v in m.items() if v]
                    if len(w)<=3 and logical(w):
                        if len(w)<3:return len(w),w
                        three=w
                pairs.setdefault(key,[]).append(p)
    if three is not None:return 3,three
    for group in pairs.values():
        for i,p in enumerate(group):
            for other in group[:i]:
                m={k:v for k,v in p}
                for k,v in other:m[k]=(m.get(k,0)-v)%3
                w=[(k,v) for k,v in m.items() if v]
                if len(w)<=4 and logical(w):return len(w),w
    return 5,None
out=[]
for s in [1,2,3,4]:
    G,H,K,r=analyze(s);m=1;gc,gr=columns(G,m);hc,hr=columns(H,m);gt=transpose(gc,gr);ht=transpose(hc,hr)
    x=short_search(gt,ht);z=short_search(hc,gc)
    out.append(dict(spin=s,m=m,n=gr,dX_or_bound=x,dZ_or_bound=z))
    print(out[-1],file=sys.stderr,flush=True)
s=3;G,H,K,r=analyze(s)
for m in [1,3]:
    kc,kr=columns(K,m);kt=transpose(kc,kr);hc,hr=columns(H,m);ht=transpose(hc,hr)
    p=echelon(kt);N=15*m**3
    rows=[]
    for i in range(H.rows):
        v=ht[i*N];rows.append(dict(row=i,weight=hxweight(v),logical=reduce(v,p)!=(0,0)))
    out.append(dict(original_spin3=m,local_check_rows=rows));print(out[-1],file=sys.stderr,flush=True)
print(json.dumps(out,indent=2))
