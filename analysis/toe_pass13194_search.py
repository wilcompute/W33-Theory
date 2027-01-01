import itertools,collections
# spaces: (name, d tensor fn, c2.J)
def run(name,d,c2,mx,rank,idx,nmax,lo=0):
    h=len(c2); L=[v for v in itertools.product(range(lo,mx+1),repeat=h) if any(v)]
    cub=lambda v:sum(d[i][j][k]*v[i]*v[j]*v[k] for i in range(h) for j in range(h) for k in range(h))
    sq=lambda v:tuple(sum(d[i][j][k]*v[j]*v[k] for j in range(h) for k in range(h)) for i in range(h))
    data={v:(v,sq(v),cub(v)) for v in L}
    def sums(n):
        for t in itertools.combinations_with_replacement(L,n):
            yield t,tuple(sum(data[v][0][i] for v in t) for i in range(h)),tuple(sum(data[v][1][i] for v in t) for i in range(h)),sum(data[v][2] for v in t)
    out=[]
    for n in range(1,nmax+1):
        by=collections.defaultdict(list)
        for t,a,b,c in sums(n): by[a].append((t,b,c))
        for t,a,b,c in sums(n+rank):
            for u,bb,cc in by.get(a,()):
                if set(u)&set(t): continue
                if (c-cc)==-6*idx and all(0<(bb[i]-b[i])/2<=c2[i] for i in range(h)):
                    # map B->C : every b_i <= some c; generic surjective needs positivity
                    out.append((t,u,[(bb[i]-b[i])//2 for i in range(h)]))
    print(name,"rank",rank,"index",idx,"->",len(out)); 
    for o in out[:25]: print("  B",collections.Counter(o[0]).most_common(),"C",collections.Counter(o[1]).most_common(),"c2",o[2])
    return out
Q=[[[5]]]
for r in (3,4,5): run("quintic",Q,[50],6,r,15,5,1)
run("quintic 25",Q,[50],6,4,75,5,1)
B=[[[0]*2 for _ in range(2)] for _ in range(2)]
for i,j,k in itertools.product(range(2),repeat=3): B[i][j][k]={0:5,1:10,2:10,3:5}[i+j+k]
for r in (3,4): run("bi",B,[50,50],2,r,15,3)
