from orbit_activation import table,vectors,x2
import sys,json
V,O,A,B=table();U=V[3];idx={u:i for i,u in enumerate(U)}
w=dict(tuple(map(int,s.split(':'))) for s in open(sys.argv[1]).readline().split(';')[1].split())
def g(i):return idx[sum(1<<x2(x) for x in vectors(U[i]))]
def step(d,a,b,k):
    v=(d.get(b,0)+k*d.get(a,0))%3
    if v:d[b]=v
    else:d.pop(b,None)
def run(x,z,c):
    x=x.copy();z=z.copy()
    for a,b,k in c:step(x,a,b,k);step(z,b,a,-k)
    return x,z
def compile_port(w,root):
    edges={a:sorted(b for b in w if (U[a]&U[b]).bit_count()==4) for a in w}
    assert set(map(len,edges.values()))=={17}
    q=[root];p={root:None}
    for a in q:
        for b in edges[a]:
            if b not in p:p[b]=a;q.append(b)
    assert len(q)==len(w)==64 and w[root]==1
    C=[];x=w.copy();z=w.copy();levels={root:0}
    def gate(a,b,k):
        k%=3
        if k:C.append((a,b,k));step(x,a,b,k);step(z,b,a,-k)
    for b in q[1:]:levels[b]=levels[p[b]]+1
    for b in reversed(q[1:]):gate(b,p[b],z[b]*z[p[b]])
    assert z=={root:1} and x[root]==1
    n=len(C)
    for b in q[1:]:gate(p[b],b,1-x.get(b,0))
    prep=len(C)-n
    for b in reversed(q[1:]):gate(p[b],b,2)
    assert x==z=={root:1}
    return C,[n,prep,63,max(levels.values())]
s=54;t=g(s);w1={g(i):a for i,a in w.items()};c,counts=compile_port(w,s);c1=[(g(a),g(b),k) for a,b,k in c]
assert t==533 and (U[s]&U[t]).bit_count()==4
assert sum(a*w1.get(i,0) for i,a in w.items())%3==0 and len(w.keys()&w1.keys())==8
assert run(w1,w1,c1)==({t:1},{t:1})
m=len(U)
def inverse(c):return [(a,b,-k) for a,b,k in reversed(c)]
def action(x,z):
    for C,p in [(c,s),(c1,t)]:
        x,z=run(x,z,C)
        for d in (x,z):
            a,b=d.pop(p,0),d.pop(m,0)
            if a:d[m]=a
            if b:d[p]=b
        x,z=run(x,z,inverse(C))
    return x,z
for v,u in [(w,w1),(w1,{m:1}),({m:1},w)]:
    assert action(v,{})==(u,{}) and action({},v)==({},u)
checks=[]
for rows,ztype in [(A,False),(B,True)]:
    M=N=0
    for r in rows:
        d={a:1 for a in vectors(r)};q=({},d) if ztype else (d,{})
        assert action(*q)==q
        x=d.copy()
        for a,b,k in c:
            if ztype:step(x,b,a,-k)
            else:step(x,a,b,k)
            M=max(M,len(x))
        assert s not in x
        N=max(N,len(x))
    checks.append([M,N])
assert checks==[[48,46],[42,41]] and counts==[63,35,63,3]
print(json.dumps(dict(roots=[s,t],overlap=8,mutual_pairing=0,SUMs_per_extraction=len(c),total_SUMs=4*len(c),SWAPs=2,transport_hops=1,extraction_counts=counts,check_weights_during_and_final=checks,checks_fixed=len(A)+len(B),interim_distance=1),indent=2))
